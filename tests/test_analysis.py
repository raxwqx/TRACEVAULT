import json
from datetime import datetime, timedelta, timezone

import pytest

from tracevault.analysis import (
    CATEGORY_LABELS,
    export_negative_space_json,
    export_negative_space_markdown,
    negative_space_report,
)
from tracevault.core import (
    add_case,
    add_evidence,
    add_event,
    add_finding,
    add_source,
    now_utc,
    sha256_file,
)
from tracevault.db import get_conn


def add_note(title, content="", folder="Gelen Kutusu", tags=""):
    stamp = now_utc()
    with get_conn() as con:
        cursor = con.execute(
            """INSERT INTO notes(title,content,folder,tags,created_at,updated_at)
               VALUES(?,?,?,?,?,?)""",
            (title, content, folder, tags, stamp, stamp),
        )
        return cursor.lastrowid


def add_evidence_file(vault, case_id, name, payload, note=""):
    evidence_dir = vault / "data" / "evidence"
    evidence_dir.mkdir(parents=True, exist_ok=True)
    path = evidence_dir / name
    path.write_bytes(payload)
    return add_evidence(
        case_id,
        name,
        f"data/evidence/{name}",
        sha256_file(path),
        len(payload),
        note,
    )


def test_clean_case_scores_full_marks(vault):
    case_id = add_case("Clean case")
    source_id = add_source(case_id, "Used source", url="https://example.org")
    add_finding(case_id, "Supported finding", "Details", source_id=source_id)
    add_event(case_id, "Single event", "2026-01-01T00:00:00Z")
    add_evidence_file(vault, case_id, "clean.bin", b"clean", note="Collected from lab host.")

    report = negative_space_report(case_id)
    assert report["score"] == 100
    assert report["score_band"] == "güçlü"
    assert report["issues"] == []
    assert report["totals"] == {
        "cases": 1,
        "evidence": 1,
        "sources": 1,
        "findings": 1,
        "events": 1,
        "notes": 0,
    }


def test_negative_space_detects_structural_gaps(vault):
    case_id = add_case("Gap case")
    add_source(case_id, "Never used source")
    add_finding(case_id, "No source", "An unsupported claim")
    add_event(case_id, "Start", "2026-01-01T00:00:00Z")
    add_event(case_id, "End", "2026-02-15T00:00:00Z")
    add_evidence_file(vault, case_id, "one.bin", b"same", note="context")
    add_evidence_file(vault, case_id, "two.bin", b"same", note="context")

    old = (datetime.now(timezone.utc) - timedelta(days=90)).isoformat()
    with get_conn() as con:
        con.execute("UPDATE cases SET created_at=? WHERE id=?", (old, case_id))

    add_note("Hub", "[[Missing note]]")
    add_note("Target", "[[Hub]]")
    add_note("Dup", "")
    add_note("Dup", "")

    report = negative_space_report(case_id, gap_days=7, stale_days=30)
    counts = report["counts"]

    assert counts["unsourced_findings"] == 1
    assert counts["unused_sources"] == 1
    assert counts["duplicate_evidence"] == 1
    assert counts["timeline_gaps"] == 1
    assert counts["stale_open_cases"] == 1
    assert counts["dangling_wikilinks"] == 1
    assert counts["duplicate_note_titles"] == 1
    assert counts["orphan_notes"] == 2
    assert report["score"] < 100
    assert report["score_band"] in {"dengeli", "kırılgan", "zayıf"}

    categories = {issue["category"] for issue in report["issues"]}
    assert "duplicate_evidence" in categories
    assert "timeline_gaps" in categories
    assert all(issue["severity"] in {"high", "medium", "low"} for issue in report["issues"])


def test_negative_space_respects_case_scope(vault):
    case_a = add_case("Scope A")
    case_b = add_case("Scope B")
    add_finding(case_b, "Only in B", "Details")

    report = negative_space_report(case_a)
    assert report["scope"]["case_id"] == case_a
    assert report["totals"]["cases"] == 1
    assert report["counts"]["unsourced_findings"] == 0
    assert all(
        issue["case_id"] in (None, case_a) for issue in report["issues"]
    )


def test_negative_space_rejects_unknown_case(vault):
    with pytest.raises(ValueError):
        negative_space_report(999)


def test_negative_space_exports(vault):
    case_id = add_case("Export case")
    add_finding(case_id, "No source", "Details")
    report = negative_space_report(case_id)

    payload = json.loads(export_negative_space_json(report))
    assert payload["scope"]["case_id"] == case_id
    assert payload["counts"]["unsourced_findings"] == 1

    markdown = export_negative_space_markdown(report)
    assert "TRACEVAULT Sessizlik Raporu" in markdown
    assert CATEGORY_LABELS["unsourced_findings"] in markdown
    assert f"Vaka #{case_id}" in markdown
    assert "Sınırlamalar" in markdown
