import json

import pytest

from tracevault.core import add_case, add_evidence, add_event, add_finding, add_source
from tracevault.db import get_conn
from tracevault.seal import (
    EMPTY_ROOT,
    collect_seal_leaves,
    create_seal,
    export_seal_json,
    export_seal_markdown,
    inclusion_proof,
    leaf_hash,
    merkle_proof,
    merkle_root,
    verify_merkle_proof,
    verify_seal,
)


def add_note(title, content="", folder="Gelen Kutusu", tags=""):
    from tracevault.core import now_utc

    stamp = now_utc()
    with get_conn() as con:
        cursor = con.execute(
            """INSERT INTO notes(title,content,folder,tags,created_at,updated_at)
               VALUES(?,?,?,?,?,?)""",
            (title, content, folder, tags, stamp, stamp),
        )
        return cursor.lastrowid


def test_empty_root_is_stable():
    assert merkle_root([]) == EMPTY_ROOT
    assert EMPTY_ROOT == merkle_root([])


def test_merkle_root_is_deterministic():
    leaves = [leaf_hash("note", index, {"title": f"n{index}"}) for index in range(5)]
    assert merkle_root(leaves) == merkle_root(list(leaves))
    assert merkle_root(leaves) != merkle_root(list(reversed(leaves)))


@pytest.mark.parametrize("size", [1, 2, 3, 4, 5, 8, 9])
def test_every_inclusion_proof_verifies(size):
    leaves = [leaf_hash("note", index, {"title": f"n{index}"}) for index in range(size)]
    root = merkle_root(leaves)
    for index, digest in enumerate(leaves):
        proof = merkle_proof(leaves, index)
        assert verify_merkle_proof(digest, proof, root) is True


def test_inclusion_proof_rejects_tampered_leaf():
    leaves = [leaf_hash("note", index, {"title": f"n{index}"}) for index in range(4)]
    root = merkle_root(leaves)
    proof = merkle_proof(leaves, 2)
    tampered = leaf_hash("note", 2, {"title": "changed"})
    assert verify_merkle_proof(tampered, proof, root) is False


def test_create_seal_verifies_intact(vault):
    case_id = add_case("Seal case")
    note_id = add_note("Seal note", "[[Seal note]]")
    seal = create_seal("first seal")

    assert seal["id"] == 1
    assert seal["leaf_count"] == len(collect_seal_leaves())
    assert seal["manifest"]["algorithm"] == "sha256-merkle-v1"
    assert any(leaf["id"] == note_id and leaf["kind"] == "note" for leaf in seal["manifest"]["leaves"])
    assert any(leaf["id"] == case_id and leaf["kind"] == "case" for leaf in seal["manifest"]["leaves"])

    result = verify_seal(seal["id"])
    assert result["status"] == "intact"
    assert result["added"] == []
    assert result["missing"] == []
    assert result["changed"] == []

    proof = inclusion_proof(seal["id"], "note", note_id)
    assert proof["valid"] is True
    assert proof["merkle_root"] == seal["merkle_root"]
    assert verify_merkle_proof(proof["leaf_hash"], proof["proof"], proof["merkle_root"])


def test_verify_seal_detects_added_and_changed_records(vault):
    case_id = add_case("Original")
    seal = create_seal("baseline")

    add_case("Added later")
    with get_conn() as con:
        con.execute("UPDATE cases SET status='Arşivlendi' WHERE id=?", (case_id,))

    result = verify_seal(seal["id"])
    assert result["status"] == "changed"
    assert result["current_root"] != result["merkle_root"]
    assert [item["label"] for item in result["added"]] == ["Added later"]
    assert len(result["changed"]) == 1
    assert result["changed"][0]["id"] == case_id
    assert result["missing"] == []


def test_verify_seal_detects_missing_records(vault):
    case_id = add_case("Will vanish")
    seal = create_seal()
    with get_conn() as con:
        con.execute("DELETE FROM cases WHERE id=?", (case_id,))

    result = verify_seal(seal["id"])
    assert result["status"] == "changed"
    assert [item["id"] for item in result["missing"]] == [case_id]


def test_inclusion_proof_rejects_unknown_record(vault):
    add_case("Only case")
    seal = create_seal()
    with pytest.raises(ValueError):
        inclusion_proof(seal["id"], "note", 999)


def test_seal_exports_include_root_and_manifest(vault):
    case_id = add_case("Export case")
    seal = create_seal("export me")

    payload = json.loads(export_seal_json(seal["id"]))
    assert payload["seal"]["merkle_root"] == seal["merkle_root"]
    assert payload["seal"]["leaf_count"] == seal["leaf_count"]
    assert payload["manifest"]["leaves"]

    markdown = export_seal_markdown(seal["id"])
    assert seal["merkle_root"] in markdown
    assert "Export case" in markdown
    assert "Merkle Kökü" in markdown
    assert str(case_id) in markdown


def test_seal_covers_case_scoped_records(vault):
    case_id = add_case("Full case")
    source_id = add_source(case_id, "Source", url="https://example.org")
    add_finding(case_id, "Finding", "Details", source_id=source_id)
    add_event(case_id, "Event", "2026-01-01T00:00:00Z")
    evidence_dir = vault / "data" / "evidence"
    evidence_dir.mkdir(parents=True)
    sample = evidence_dir / "sample.bin"
    sample.write_bytes(b"sample")
    add_evidence(case_id, "sample.bin", "data/evidence/sample.bin", "a" * 64, 6)

    seal = create_seal()
    kinds = {leaf["kind"] for leaf in seal["manifest"]["leaves"]}
    assert {"case", "source", "finding", "event", "evidence"} <= kinds
