from datetime import date, time

import pytest

from tracevault.core import add_case, add_event, list_events
from tracevault.timeutil import local_to_utc_iso, normalize_utc_iso
from tracevault.wifi import parse_nmcli_wifi, split_nmcli_terse


def test_split_nmcli_terse_honours_escaped_colons():
    fields = split_nmcli_terse(r"*:Cafe\:Guest:AA\:BB\:CC\:DD\:EE\:FF:6:2437 MHz:130 Mbit/s:87:WPA2")
    assert fields == [
        "*",
        "Cafe:Guest",
        "AA:BB:CC:DD:EE:FF",
        "6",
        "2437 MHz",
        "130 Mbit/s",
        "87",
        "WPA2",
    ]


def test_split_nmcli_terse_honours_escaped_backslash():
    assert split_nmcli_terse(r"a\\b:c") == [r"a\b", "c"]


def test_parse_nmcli_wifi_handles_hidden_and_missing_signal():
    stdout = "\n".join(
        [
            r"*:Cafe\:Guest:AA\:BB\:CC\:DD\:EE\:FF:6:2437 MHz:130 Mbit/s:87:WPA2",
            r"::11\:22\:33\:44\:55\:66:1:2412 MHz:54 Mbit/s::WPA1",
            "too:few:fields",
        ]
    )
    rows = parse_nmcli_wifi(stdout)
    assert len(rows) == 2
    assert rows[0]["connected"] is True
    assert rows[0]["ssid"] == "Cafe:Guest"
    assert rows[0]["signal"] == 87
    assert rows[1]["connected"] is False
    assert rows[1]["ssid"] == ""
    assert rows[1]["signal"] == 0


def test_parse_nmcli_wifi_skips_blank_lines():
    assert parse_nmcli_wifi("\n\n") == []


def test_normalize_utc_iso_accepts_z_and_naive_values():
    assert normalize_utc_iso("2026-01-01T12:00:00Z") == "2026-01-01T12:00:00+00:00"
    assert normalize_utc_iso("2026-01-01T12:00:00") == "2026-01-01T12:00:00+00:00"


def test_normalize_utc_iso_rejects_invalid_values():
    with pytest.raises(ValueError):
        normalize_utc_iso("not-a-date")
    with pytest.raises(ValueError):
        normalize_utc_iso("")


def test_local_to_utc_iso_uses_iana_timezone():
    assert (
        local_to_utc_iso(date(2026, 1, 15), time(12, 0), "Europe/Istanbul")
        == "2026-01-15T09:00:00+00:00"
    )
    assert local_to_utc_iso(date(2026, 1, 15), time(12, 0), "UTC") == "2026-01-15T12:00:00+00:00"


def test_add_event_normalizes_time_and_keeps_fields_separate(vault):
    case_id = add_case("Event case")
    add_event(case_id, "Login", "2026-01-01T12:00:00Z", "User logged in", "Europe/Istanbul")
    event = list_events(case_id)[0]
    assert event["event_time_utc"] == "2026-01-01T12:00:00+00:00"
    assert event["description"] == "User logged in"
    assert event["timezone_note"] == "Europe/Istanbul"


def test_add_event_rejects_invalid_time(vault):
    case_id = add_case("Bad event case")
    with pytest.raises(ValueError):
        add_event(case_id, "Broken", "yesterday")
