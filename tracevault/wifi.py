"""Parsing helpers for NetworkManager's ``nmcli -t`` output.

The terse format escapes ``:`` and ``\\`` inside field values, so a naive
``line.split(":")`` breaks on BSSIDs, SSIDs containing a colon, and Windows
style SSIDs. This module implements the escaping rules in one testable place.
"""

NMCLI_WIFI_FIELDS = (
    "in_use",
    "ssid",
    "bssid",
    "channel",
    "frequency",
    "rate",
    "signal",
    "security",
)


def split_nmcli_terse(line):
    """Split one ``nmcli -t`` line, honouring backslash escapes."""
    fields = []
    buffer = []
    index = 0
    length = len(line)
    while index < length:
        char = line[index]
        if char == "\\" and index + 1 < length:
            buffer.append(line[index + 1])
            index += 2
            continue
        if char == ":":
            fields.append("".join(buffer))
            buffer = []
            index += 1
            continue
        buffer.append(char)
        index += 1
    fields.append("".join(buffer))
    return fields


def parse_nmcli_wifi(stdout):
    """Turn ``nmcli -t -f ... dev wifi list`` output into clean records.

    Rows with fewer than the expected fields are skipped rather than raising,
    because NetworkManager versions differ slightly in their field handling.
    """
    rows = []
    for line in (stdout or "").splitlines():
        if not line.strip():
            continue
        parts = split_nmcli_terse(line)
        if len(parts) < len(NMCLI_WIFI_FIELDS):
            continue
        parts = parts[: len(NMCLI_WIFI_FIELDS)]
        signal_text = parts[6].strip()
        rows.append(
            {
                "connected": parts[0].strip() == "*",
                "ssid": parts[1],
                "bssid": parts[2],
                "channel": parts[3],
                "frequency": parts[4],
                "rate": parts[5],
                "signal": int(signal_text) if signal_text.isdigit() else 0,
                "security": parts[7],
            }
        )
    return rows
