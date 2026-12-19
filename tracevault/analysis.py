"""Negative-space analysis: find the evidence that is *not* there.

Most review tools summarise what exists. This module deliberately looks at
gaps: findings without sources, sources never used by a finding, evidence
without context, cases with no timeline, dangling wiki links, orphan notes,
duplicate digests, long timeline gaps, and cases that have stayed open too
long. The result is a transparent heuristic score, not a verdict.
"""

from collections import defaultdict
from datetime import datetime, timezone
import json
import re

from .db import get_conn
from .timeutil import parse_iso_datetime

WIKILINK_RE = re.compile(r"\[\[([^\]]+)\]\]")

CATEGORY_LABELS = {
    "unsourced_findings": "Kaynaksız bulgular",
    "unused_sources": "Bulguda kullanılmayan kaynaklar",
    "evidence_without_context": "Bağlamsız kanıtlar",
    "case_without_evidence": "Kanıtsız vakalar",
    "case_without_events": "Zaman çizelgesi boş vakalar",
    "case_without_sources": "Kaynaksız vakalar",
    "dangling_wikilinks": "Hedefi olmayan not bağlantıları",
    "orphan_notes": "Yalnız notlar",
    "duplicate_note_titles": "Tekrarlanan not başlıkları",
    "duplicate_evidence": "Aynı özetli kanıtlar",
    "timeline_gaps": "Zaman çizelgesi boşlukları",
    "stale_open_cases": "Uzun süredir açık vakalar",
}

# category: (penalty per finding, maximum penalty)
CATEGORY_WEIGHTS = {
    "unsourced_findings": (5, 25),
    "unused_sources": (2, 12),
    "evidence_without_context": (2, 12),
    "case_without_evidence": (6, 18),
    "case_without_events": (5, 15),
    "case_without_sources": (3, 9),
    "dangling_wikilinks": (3, 12),
    "orphan_notes": (1, 5),
    "duplicate_note_titles": (4, 12),
    "duplicate_evidence": (4, 12),
    "timeline_gaps": (3, 12),
    "stale_open_cases": (3, 9),
}

SEVERITY_BY_CATEGORY = {
    "unsourced_findings": "high",
    "unused_sources": "low",
    "evidence_without_context": "medium",
    "case_without_evidence": "high",
    "case_without_events": "medium",
    "case_without_sources": "low",
    "dangling_wikilinks": "medium",
    "orphan_notes": "low",
    "duplicate_note_titles": "medium",
    "duplicate_evidence": "medium",
    "timeline_gaps": "medium",
    "stale_open_cases": "low",
}

SEVERITY_ORDER = {"high": 0, "medium": 1, "low": 2}
SEVERITY_LABELS = {"high": "yüksek", "medium": "orta", "low": "düşük"}


def _now_utc():
    return datetime.now(timezone.utc)


def _band_for(score):
    if score >= 85:
        return "güçlü"
    if score >= 65:
        return "dengeli"
    if score >= 40:
        return "kırılgan"
    return "zayıf"


def _issue(category, title, detail, case_id=None, refs=None):
    return {
        "category": category,
        "category_label": CATEGORY_LABELS[category],
        "severity": SEVERITY_BY_CATEGORY[category],
        "severity_label": SEVERITY_LABELS[SEVERITY_BY_CATEGORY[category]],
        "title": title,
        "detail": detail,
        "case_id": case_id,
        "refs": refs or {},
    }


def _load_scope(case_id):
    with get_conn() as con:
        if case_id is None:
            cases = [dict(row) for row in con.execute("SELECT * FROM cases ORDER BY id")]
            evidence = [
                dict(row)
                for row in con.execute(
                    """SELECT e.*, c.name AS case_name FROM evidence e
                       JOIN cases c ON c.id = e.case_id ORDER BY e.id"""
                )
            ]
            sources = [
                dict(row)
                for row in con.execute(
                    """SELECT s.*, c.name AS case_name FROM sources s
                       JOIN cases c ON c.id = s.case_id ORDER BY s.id"""
                )
            ]
            findings = [
                dict(row)
                for row in con.execute(
                    """SELECT f.*, c.name AS case_name FROM findings f
                       JOIN cases c ON c.id = f.case_id ORDER BY f.id"""
                )
            ]
            events = [
                dict(row)
                for row in con.execute(
                    """SELECT e.*, c.name AS case_name FROM events e
                       JOIN cases c ON c.id = e.case_id ORDER BY e.id"""
                )
            ]
        else:
            case_row = con.execute("SELECT * FROM cases WHERE id=?", (case_id,)).fetchone()
            if not case_row:
                raise ValueError("Vaka bulunamadı.")
            cases = [dict(case_row)]
            case_name = cases[0]["name"]
            evidence = [
                dict(row)
                for row in con.execute(
                    """SELECT e.*, ? AS case_name FROM evidence e
                       WHERE e.case_id=? ORDER BY e.id""",
                    (case_name, case_id),
                )
            ]
            sources = [
                dict(row)
                for row in con.execute(
                    """SELECT s.*, ? AS case_name FROM sources s
                       WHERE s.case_id=? ORDER BY s.id""",
                    (case_name, case_id),
                )
            ]
            findings = [
                dict(row)
                for row in con.execute(
                    """SELECT f.*, ? AS case_name FROM findings f
                       WHERE f.case_id=? ORDER BY f.id""",
                    (case_name, case_id),
                )
            ]
            events = [
                dict(row)
                for row in con.execute(
                    """SELECT e.*, ? AS case_name FROM events e
                       WHERE e.case_id=? ORDER BY e.id""",
                    (case_name, case_id),
                )
            ]
        notes = [dict(row) for row in con.execute("SELECT * FROM notes ORDER BY id")]
    return cases, evidence, sources, findings, events, notes


def negative_space_report(case_id=None, gap_days=7, stale_days=30):
    """Analyse the absence of expected links, context and follow-up."""
    gap_days = max(1, int(gap_days))
    stale_days = max(1, int(stale_days))
    cases, evidence, sources, findings, events, notes = _load_scope(case_id)
    issues = []

    evidence_by_case = defaultdict(list)
    sources_by_case = defaultdict(list)
    findings_by_case = defaultdict(list)
    events_by_case = defaultdict(list)
    for item in evidence:
        evidence_by_case[item["case_id"]].append(item)
    for item in sources:
        sources_by_case[item["case_id"]].append(item)
    for item in findings:
        findings_by_case[item["case_id"]].append(item)
    for item in events:
        events_by_case[item["case_id"]].append(item)

    # 1. Findings that do not point at any source.
    for finding in findings:
        if finding.get("source_id") is None:
            issues.append(
                _issue(
                    "unsourced_findings",
                    f'Bulgu #{finding["id"]}: {finding["title"]}',
                    f'Vaka #{finding["case_id"]} · {finding["case_name"]} içindeki bulgu '
                    "hiçbir kaynağa bağlı değil. Kaynağın söylediği ile yorum ayrılmalı.",
                    finding["case_id"],
                    {"finding_id": finding["id"]},
                )
            )

    # 2. Sources that no finding references.
    used_source_ids = {
        finding["source_id"] for finding in findings if finding.get("source_id") is not None
    }
    for source in sources:
        if source["id"] not in used_source_ids:
            issues.append(
                _issue(
                    "unused_sources",
                    f'Kaynak #{source["id"]}: {source["title"]}',
                    f'Vaka #{source["case_id"]} · {source["case_name"]} kaynağı hiçbir bulguda '
                    "kullanılmıyor. Kaynak dekoratif kalıyorsa not veya bulgu ile ilişkilendir.",
                    source["case_id"],
                    {"source_id": source["id"]},
                )
            )

    # 3. Evidence without an origin/context note.
    for item in evidence:
        if not str(item.get("note") or "").strip():
            issues.append(
                _issue(
                    "evidence_without_context",
                    f'Kanıt #{item["id"]}: {item["filename"]}',
                    f'Vaka #{item["case_id"]} · {item["case_name"]} kanıtında kaynak/bağlam notu '
                    "boş. Dosyanın nereden geldiği ve neden önemli olduğu kayıtlı değil.",
                    item["case_id"],
                    {"evidence_id": item["id"]},
                )
            )

    # 4. Cases missing one of the three basic pillars.
    for case in cases:
        cid = case["id"]
        if not evidence_by_case.get(cid):
            issues.append(
                _issue(
                    "case_without_evidence",
                    f'Vaka #{cid}: {case["name"]}',
                    "Bu vakada hiç kanıt kaydı yok. Vaka yalnızca anlatıdan oluşuyor.",
                    cid,
                )
            )
        if not events_by_case.get(cid):
            issues.append(
                _issue(
                    "case_without_events",
                    f'Vaka #{cid}: {case["name"]}',
                    "Bu vakada hiç olay kaydı yok. Zaman çizelgesi kurulmamış.",
                    cid,
                )
            )
        if not sources_by_case.get(cid):
            issues.append(
                _issue(
                    "case_without_sources",
                    f'Vaka #{cid}: {case["name"]}',
                    "Bu vakada hiç kaynak kaydı yok. Bulguların dayanağı izlenemiyor.",
                    cid,
                )
            )

    # 5. Wiki links that point nowhere.
    titles = {note["title"].strip() for note in notes if note["title"].strip()}
    outgoing = defaultdict(set)
    for note in notes:
        seen_targets = set()
        for raw_target in WIKILINK_RE.findall(note.get("content") or ""):
            target = raw_target.strip()
            if not target or target in seen_targets:
                continue
            seen_targets.add(target)
            if target in titles:
                outgoing[note["title"].strip()].add(target)
            else:
                issues.append(
                    _issue(
                        "dangling_wikilinks",
                        f'Not: {note["title"]}',
                        f'[[{target}]] bağlantısının hedefi yok. Yazım hatası olabilir veya '
                        "hedef not henüz oluşturulmamış.",
                        None,
                        {"note_id": note["id"], "target": target},
                    )
                )

    # 6. Orphan notes: no valid outgoing link and no incoming link.
    incoming = defaultdict(int)
    for source_title, targets in outgoing.items():
        for target in targets:
            incoming[target] += 1
    for note in notes:
        title = note["title"].strip()
        if not title:
            continue
        if not outgoing.get(title) and incoming.get(title, 0) == 0:
            issues.append(
                _issue(
                    "orphan_notes",
                    f'Not: {note["title"]}',
                    "Bu notun ne dışa giden geçerli bir bağlantısı ne de kendisine gelen bir "
                    "bağlantı var. Kasadaki bilgi ağından kopuk duruyor.",
                    None,
                    {"note_id": note["id"]},
                )
            )

    # 7. Duplicate note titles make [[wikilinks]] ambiguous.
    title_groups = defaultdict(list)
    for note in notes:
        title = note["title"].strip()
        if title:
            title_groups[title].append(note)
    for title, group in title_groups.items():
        if len(group) > 1:
            issues.append(
                _issue(
                    "duplicate_note_titles",
                    f'Başlık: {title}',
                    f"{len(group)} not aynı başlığı taşıyor (ID: "
                    + ", ".join(str(note["id"]) for note in group)
                    + "). [[{0}]] bağlantısı hangi notu kastettiği belirsiz.".format(title),
                    None,
                    {"note_ids": [note["id"] for note in group]},
                )
            )

    # 8. The same digest recorded more than once.
    digest_groups = defaultdict(list)
    for item in evidence:
        digest = str(item.get("sha256") or "").strip().lower()
        if digest:
            digest_groups[digest].append(item)
    for digest, group in digest_groups.items():
        if len(group) > 1:
            refs = ", ".join(f'#{item["id"]} ({item["filename"]})' for item in group)
            issues.append(
                _issue(
                    "duplicate_evidence",
                    f"Aynı SHA-256: {digest[:16]}…",
                    f"{len(group)} kanıt kaydı aynı özete sahip: {refs}. Bu bilinçli bir kopya "
                    "olabilir; yine de kayıtların neden tekrarlandığı belgelenmeli.",
                    group[0]["case_id"],
                    {"evidence_ids": [item["id"] for item in group]},
                )
            )

    # 9. Long gaps in a case timeline.
    for cid, case_events in events_by_case.items():
        parsed = []
        for event in case_events:
            moment = parse_iso_datetime(event.get("event_time_utc"))
            if moment is None:
                continue
            if moment.tzinfo is None:
                moment = moment.replace(tzinfo=timezone.utc)
            parsed.append((moment.astimezone(timezone.utc), event))
        parsed.sort(key=lambda pair: pair[0])
        for (before_dt, before), (after_dt, after) in zip(parsed, parsed[1:]):
            gap = after_dt - before_dt
            if gap.days > gap_days:
                case_name = after.get("case_name") or before.get("case_name") or ""
                issues.append(
                    _issue(
                        "timeline_gaps",
                        f'Vaka #{cid} · {case_name}',
                        f'"{before["title"]}" ile "{after["title"]}" arasında {gap.days} günlük '
                        f"kayıt boşluğu var (eşik: {gap_days} gün). Bu dönemde ne olduğu "
                        "araştırılmamış olabilir.",
                        cid,
                        {"before_event_id": before["id"], "after_event_id": after["id"]},
                    )
                )

    # 10. Cases that have stayed open for a long time.
    now = _now_utc()
    for case in cases:
        status = str(case.get("status") or "").strip().lower()
        if status not in ("açık", "incelemede"):
            continue
        created = parse_iso_datetime(case.get("created_at"))
        if created is None:
            continue
        if created.tzinfo is None:
            created = created.replace(tzinfo=timezone.utc)
        age_days = (now - created.astimezone(timezone.utc)).days
        if age_days > stale_days:
            issues.append(
                _issue(
                    "stale_open_cases",
                    f'Vaka #{case["id"]}: {case["name"]}',
                    f"Vaka {age_days} gündür '{case['status']}' durumunda (eşik: {stale_days} gün). "
                    "Kapsamı daralt, kapat veya neden açık kaldığını belgele.",
                    case["id"],
                )
            )

    counts = {category: 0 for category in CATEGORY_LABELS}
    for item in issues:
        counts[item["category"]] += 1

    penalty = 0
    for category, (weight, cap) in CATEGORY_WEIGHTS.items():
        penalty += min(counts.get(category, 0) * weight, cap)
    score = max(0, min(100, 100 - penalty))

    issues.sort(key=lambda item: (SEVERITY_ORDER[item["severity"]], item["category"], item["title"]))

    return {
        "generated_at_utc": _now_utc().isoformat(),
        "scope": {
            "case_id": case_id,
            "gap_days": gap_days,
            "stale_days": stale_days,
        },
        "score": score,
        "score_band": _band_for(score),
        "counts": counts,
        "totals": {
            "cases": len(cases),
            "evidence": len(evidence),
            "sources": len(sources),
            "findings": len(findings),
            "events": len(events),
            "notes": len(notes),
        },
        "issues": issues,
        "limitations": [
            "Sessizlik Radarı sezgisel bir denetimdir; bir eksiklik kötü niyet kanıtı değildir.",
            "Notlar vaka kapsamından bağımsızdır; not bağlantıları her zaman tüm kasa üzerinden değerlendirilir.",
            "Skor yalnızca bu çalışma alanındaki kayıtların yapısal bütünlüğünü ölçer; araştırmanın doğruluğunu ölçmez.",
        ],
    }


def export_negative_space_json(result):
    return json.dumps(result, ensure_ascii=False, indent=2)


def export_negative_space_markdown(result):
    scope = result["scope"]
    scope_label = (
        f'Vaka #{scope["case_id"]}' if scope["case_id"] is not None else "Tüm vakalar"
    )
    totals = result["totals"]
    lines = [
        "# TRACEVAULT Sessizlik Raporu",
        "",
        f"- **Kapsam:** {scope_label}",
        f"- **Tarama (UTC):** {result['generated_at_utc']}",
        f"- **Tamamlanma skoru:** {result['score']}/100 ({result['score_band']})",
        f"- **Zaman çizelgesi eşiği:** {scope['gap_days']} gün",
        f"- **Bayat vaka eşiği:** {scope['stale_days']} gün",
        f"- **Kayıtlar:** {totals['cases']} vaka · {totals['evidence']} kanıt · "
        f"{totals['sources']} kaynak · {totals['findings']} bulgu · "
        f"{totals['events']} olay · {totals['notes']} not",
        "",
        "## Kategori Özeti",
        "",
        "| Kategori | Bulgu sayısı |",
        "|---|---|",
    ]
    for category, label in CATEGORY_LABELS.items():
        lines.append(f"| {label} | {result['counts'].get(category, 0)} |")

    lines += ["", "## Bulgular", ""]
    if result["issues"]:
        current_category = None
        for issue in result["issues"]:
            if issue["category"] != current_category:
                current_category = issue["category"]
                lines += ["", f"### {issue['category_label']}", ""]
            lines.append(
                f"- **[{issue['severity_label']}] {issue['title']}** — {issue['detail']}"
            )
    else:
        lines.append("Eksik bağ, bağlamsız kanıt veya kayıtsız bulgu saptanmadı.")

    lines += ["", "## Sınırlamalar", ""]
    lines += [f"- {item}" for item in result["limitations"]]
    lines += ["", "---", "TRACEVAULT tarafından oluşturuldu."]
    return "\n".join(lines)
