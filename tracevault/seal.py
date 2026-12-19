"""Tamper-evident vault seals built on a SHA-256 Merkle tree.

A seal is a snapshot of every research record in the local database. Each
record becomes a leaf hash, the leaf hashes are combined into a single Merkle
root, and the root plus the leaf manifest is stored locally. Publishing only
the root (for example in a git commit, an e-mail, or a timestamping service)
lets you later prove that the vault still matches that snapshot.

The manifest is stored locally. The root is the value worth publishing: an
inclusion proof is only as trustworthy as the root it is checked against.
"""

from datetime import datetime, timezone
import hashlib
import json

from .db import get_conn

SEAL_ALGORITHM = "sha256-merkle-v1"
LEAF_PREFIX = b"\x00"
NODE_PREFIX = b"\x01"
EMPTY_ROOT = hashlib.sha256(b"tracevault:empty-vault").hexdigest()

# Table name, public kind label, and the columns that are sealed. Keeping the
# column list explicit means a future schema change cannot silently change the
# meaning of an old seal.
SEALED_TABLES = (
    ("cases", "case", ("id", "name", "description", "status", "created_at")),
    ("evidence", "evidence", ("id", "case_id", "filename", "stored_path", "sha256",
                              "size_bytes", "note", "created_at")),
    ("sources", "source", ("id", "case_id", "title", "url", "source_type",
                           "accessed_at", "notes", "created_at")),
    ("findings", "finding", ("id", "case_id", "title", "details", "confidence",
                             "source_id", "created_at")),
    ("events", "event", ("id", "case_id", "title", "event_time_utc",
                         "timezone_note", "description", "created_at")),
    ("relationships", "relationship", ("id", "case_id", "left_node", "right_node",
                                       "label", "created_at")),
    ("notes", "note", ("id", "title", "content", "folder", "tags", "created_at",
                       "updated_at")),
)

KIND_LABELS = {
    "case": "Vaka",
    "evidence": "Kanıt",
    "source": "Kaynak",
    "finding": "Bulgu",
    "event": "Olay",
    "relationship": "İlişki",
    "note": "Not",
}


def _now_utc():
    return datetime.now(timezone.utc).isoformat()


def _canonical_json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def _as_bytes(digest):
    if not isinstance(digest, str) or len(digest) != 64:
        raise ValueError("Geçersiz SHA-256 özeti.")
    try:
        return bytes.fromhex(digest)
    except ValueError as exc:
        raise ValueError("Geçersiz SHA-256 özeti.") from exc


def leaf_hash(kind, record_id, payload):
    """Hash one canonical record into a domain-separated leaf."""
    material = {"kind": kind, "id": record_id, "data": payload}
    return _sha256_hex(LEAF_PREFIX + _canonical_json(material).encode("utf-8"))


def node_hash(left_hex, right_hex):
    return _sha256_hex(NODE_PREFIX + _as_bytes(left_hex) + _as_bytes(right_hex))


def merkle_root(hashes):
    """Return the Merkle root for an ordered list of hex leaf hashes.

    An odd node is paired with itself at each level, which keeps the proof
    format simple and deterministic. An empty vault has a fixed, documented
    root so that "sealed nothing" is still a stable value.
    """
    level = list(hashes)
    if not level:
        return EMPTY_ROOT
    while len(level) > 1:
        level = [
            node_hash(level[i], level[i + 1] if i + 1 < len(level) else level[i])
            for i in range(0, len(level), 2)
        ]
    return level[0]


def merkle_proof(hashes, index):
    """Build an inclusion proof for the leaf at ``index``."""
    if not hashes:
        raise ValueError("Boş bir ağaç için kanıt üretilemez.")
    if not isinstance(index, int) or index < 0 or index >= len(hashes):
        raise ValueError("Kanıt için geçersiz yaprak indeksi.")

    proof = []
    level = list(hashes)
    position = index
    while len(level) > 1:
        if position % 2 == 0:
            sibling_index = position + 1 if position + 1 < len(level) else position
            side = "right"
        else:
            sibling_index = position - 1
            side = "left"
        proof.append({"position": side, "hash": level[sibling_index]})
        level = [
            node_hash(level[i], level[i + 1] if i + 1 < len(level) else level[i])
            for i in range(0, len(level), 2)
        ]
        position //= 2
    return proof


def verify_merkle_proof(leaf_hex, proof, root_hex):
    """Recompute the root from one leaf and its proof."""
    current = leaf_hex
    if not isinstance(proof, list):
        return False
    try:
        for step in proof:
            if not isinstance(step, dict):
                return False
            sibling = step.get("hash")
            position = step.get("position")
            if position == "left":
                current = node_hash(sibling, current)
            elif position == "right":
                current = node_hash(current, sibling)
            else:
                return False
    except (TypeError, ValueError):
        return False
    return current == root_hex


def _label_for(kind, row):
    if kind == "case":
        return row.get("name", "")
    if kind in ("evidence", "note", "source", "finding", "event"):
        return row.get("title") or row.get("filename") or ""
    if kind == "relationship":
        return f'{row.get("left_node", "")} — {row.get("right_node", "")}'
    return ""


def collect_seal_leaves():
    """Read every sealed table and return deterministically ordered leaves."""
    leaves = []
    with get_conn() as con:
        for table, kind, columns in SEALED_TABLES:
            sql = f"SELECT {', '.join(columns)} FROM {table} ORDER BY id ASC"
            for row in con.execute(sql):
                record = dict(row)
                payload = {column: record.get(column) for column in columns}
                leaves.append(
                    {
                        "kind": kind,
                        "record_id": record["id"],
                        "hash": leaf_hash(kind, record["id"], payload),
                        "label": _label_for(kind, record),
                    }
                )
    leaves.sort(key=lambda item: (item["kind"], int(item["record_id"])))
    return leaves


def current_seal_preview():
    leaves = collect_seal_leaves()
    counts = {}
    for leaf in leaves:
        counts[leaf["kind"]] = counts.get(leaf["kind"], 0) + 1
    return {
        "algorithm": SEAL_ALGORITHM,
        "merkle_root": merkle_root([leaf["hash"] for leaf in leaves]),
        "leaf_count": len(leaves),
        "counts": counts,
    }


def create_seal(note=""):
    leaves = collect_seal_leaves()
    manifest = {
        "algorithm": SEAL_ALGORITHM,
        "leaves": [
            {
                "kind": leaf["kind"],
                "id": leaf["record_id"],
                "hash": leaf["hash"],
                "label": leaf["label"],
            }
            for leaf in leaves
        ],
    }
    root = merkle_root([leaf["hash"] for leaf in leaves])
    with get_conn() as con:
        cursor = con.execute(
            """INSERT INTO seals(created_at, merkle_root, leaf_count, note, manifest_json)
               VALUES(?,?,?,?,?)""",
            (_now_utc(), root, len(leaves), note or "", _canonical_json(manifest)),
        )
        seal_id = cursor.lastrowid
    return get_seal(seal_id)


def get_seal(seal_id):
    with get_conn() as con:
        row = con.execute("SELECT * FROM seals WHERE id=?", (seal_id,)).fetchone()
    if not row:
        return None
    seal = dict(row)
    seal["manifest"] = json.loads(seal.pop("manifest_json"))
    return seal


def list_seals(include_manifest=False):
    with get_conn() as con:
        rows = [dict(row) for row in con.execute("SELECT * FROM seals ORDER BY id DESC")]
    for seal in rows:
        manifest_json = seal.pop("manifest_json")
        if include_manifest:
            seal["manifest"] = json.loads(manifest_json)
        else:
            seal["manifest"] = None
    return rows


def verify_seal(seal_id):
    """Compare the live database against a stored seal.

    Added, removed and changed records are reported separately so that the
    result is useful during an investigation instead of a bare pass/fail.
    """
    seal = get_seal(seal_id)
    if seal is None:
        raise ValueError("Mühür bulunamadı.")

    stored = {
        (leaf["kind"], int(leaf["id"])): leaf for leaf in seal["manifest"]["leaves"]
    }
    current_leaves = collect_seal_leaves()
    current = {(leaf["kind"], int(leaf["record_id"])): leaf for leaf in current_leaves}

    missing = [
        stored[key] for key in sorted(stored) if key not in current
    ]
    added = [
        current[key] for key in sorted(current) if key not in stored
    ]
    changed = [
        {
            "kind": key[0],
            "id": key[1],
            "label": stored[key]["label"],
            "stored_hash": stored[key]["hash"],
            "current_hash": current[key]["hash"],
        }
        for key in sorted(stored)
        if key in current and stored[key]["hash"] != current[key]["hash"]
    ]

    current_root = merkle_root([leaf["hash"] for leaf in current_leaves])
    intact = (
        not missing
        and not added
        and not changed
        and current_root == seal["merkle_root"]
    )
    return {
        "seal_id": seal_id,
        "created_at": seal["created_at"],
        "note": seal["note"],
        "merkle_root": seal["merkle_root"],
        "current_root": current_root,
        "leaf_count": seal["leaf_count"],
        "current_leaf_count": len(current_leaves),
        "status": "intact" if intact else "changed",
        "added": added,
        "missing": missing,
        "changed": changed,
    }


def inclusion_proof(seal_id, kind, record_id):
    """Produce a proof that one record was inside a sealed snapshot."""
    seal = get_seal(seal_id)
    if seal is None:
        raise ValueError("Mühür bulunamadı.")

    leaves = seal["manifest"]["leaves"]
    index = next(
        (
            position
            for position, leaf in enumerate(leaves)
            if leaf["kind"] == kind and int(leaf["id"]) == int(record_id)
        ),
        None,
    )
    if index is None:
        raise ValueError("Bu kayıt seçilen mührün içinde bulunmuyor.")

    hashes = [leaf["hash"] for leaf in leaves]
    proof = merkle_proof(hashes, index)
    leaf = leaves[index]
    return {
        "seal_id": seal_id,
        "created_at": seal["created_at"],
        "algorithm": seal["manifest"].get("algorithm", SEAL_ALGORITHM),
        "kind": leaf["kind"],
        "record_id": leaf["id"],
        "label": leaf["label"],
        "leaf_hash": leaf["hash"],
        "merkle_root": seal["merkle_root"],
        "proof": proof,
        "valid": verify_merkle_proof(leaf["hash"], proof, seal["merkle_root"]),
    }


def export_seal_data(seal_id):
    seal = get_seal(seal_id)
    if seal is None:
        raise ValueError("Mühür bulunamadı.")
    counts = {}
    for leaf in seal["manifest"]["leaves"]:
        counts[leaf["kind"]] = counts.get(leaf["kind"], 0) + 1
    return {
        "schema_version": "1.0",
        "algorithm": seal["manifest"].get("algorithm", SEAL_ALGORITHM),
        "seal": {
            "id": seal["id"],
            "created_at": seal["created_at"],
            "note": seal["note"],
            "merkle_root": seal["merkle_root"],
            "leaf_count": seal["leaf_count"],
            "counts": counts,
        },
        "manifest": seal["manifest"],
        "limitations": [
            "Merkle kökü yalnızca kayıtların o anda aynı olduğunu gösterir; içeriğin doğruluğunu kanıtlamaz.",
            "Manifest yerel olarak saklanır. Kök değerini güvenilir bir yerde (commit, e-posta, zaman damgası) yayımlamadıysanız eski bir mührü sonradan üretmek mümkündür.",
            "Mühür, kanıt dosyalarının kendisini değil veritabanındaki kayıtları ve kayıtlı SHA-256 değerlerini mühürler.",
        ],
    }


def export_seal_json(seal_id):
    return json.dumps(export_seal_data(seal_id), ensure_ascii=False, indent=2)


def export_seal_markdown(seal_id):
    data = export_seal_data(seal_id)
    seal = data["seal"]
    counts = seal["counts"]
    lines = [
        "# TRACEVAULT Kasa Mührü",
        "",
        f"- **Mühür ID:** {seal['id']}",
        f"- **Oluşturulma (UTC):** {seal['created_at']}",
        f"- **Not:** {seal['note'] or '—'}",
        f"- **Algoritma:** `{data['algorithm']}`",
        f"- **Yaprak sayısı:** {seal['leaf_count']}",
        "",
        "## Merkle Kökü",
        "",
        "```text",
        seal["merkle_root"],
        "```",
        "",
        "## Kayıt Dağılımı",
        "",
    ]
    if counts:
        for kind in sorted(counts):
            lines.append(f"- **{KIND_LABELS.get(kind, kind)}:** {counts[kind]}")
    else:
        lines.append("- Mühürlenen kayıt yok.")
    lines += ["", "## Yapraklar", "", "| Tür | ID | Etiket | SHA-256 |", "|---|---|---|---|"]
    for leaf in data["manifest"]["leaves"]:
        label = (
            str(leaf["label"])
            .replace("|", "\\|")
            .replace("\r", " ")
            .replace("\n", " ")
        )
        lines.append(
            f"| {KIND_LABELS.get(leaf['kind'], leaf['kind'])} | {leaf['id']} | "
            f"{label} | `{leaf['hash']}` |"
        )
    if not data["manifest"]["leaves"]:
        lines.append("| — | — | Mühürlenen kayıt yok | — |")
    lines += ["", "## Sınırlamalar", ""]
    lines += [f"- {item}" for item in data["limitations"]]
    lines += ["", "---", "TRACEVAULT tarafından oluşturuldu."]
    return "\n".join(lines)
