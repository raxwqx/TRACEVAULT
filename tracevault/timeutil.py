"""Small, dependency-free time helpers used by the UI and core modules."""

from datetime import date, datetime, time, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def parse_iso_datetime(value):
    """Parse an ISO-8601 string, returning ``None`` when it is not valid.

    A trailing ``Z`` is accepted because it is common in exported JSON even
    though older ``datetime.fromisoformat`` implementations rejected it.
    """
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip()
    if text.endswith(("Z", "z")):
        text = text[:-1] + "+00:00"
    try:
        return datetime.fromisoformat(text)
    except ValueError:
        return None


def normalize_utc_iso(value, label="Zaman"):
    """Validate an ISO-8601 value and return it normalized to UTC.

    Naive values are interpreted as UTC so that stored event times are always
    comparable. Invalid values raise :class:`ValueError` with a readable
    Turkish message.
    """
    parsed = parse_iso_datetime(value)
    if parsed is None:
        raise ValueError(f"{label} geçerli bir ISO-8601 tarih/saat olmalıdır.")
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc).isoformat()


def local_to_utc_iso(day, clock, timezone_name=None):
    """Convert a local date/time pair to a UTC ISO-8601 timestamp.

    ``timezone_name`` may be an IANA name such as ``Europe/Istanbul``. When it
    is missing or unknown, the host system's local timezone is used instead of
    silently mislabelling the event.
    """
    if not isinstance(day, date) or not isinstance(clock, time):
        raise ValueError("Tarih ve saat gerekli.")

    tzinfo = None
    if isinstance(timezone_name, str) and timezone_name.strip():
        candidate = timezone_name.strip()
        try:
            tzinfo = ZoneInfo(candidate)
        except (ZoneInfoNotFoundError, ValueError):
            tzinfo = None

    naive = datetime.combine(day, clock)
    if tzinfo is None:
        aware = naive.astimezone()
    else:
        aware = naive.replace(tzinfo=tzinfo)
    return aware.astimezone(timezone.utc).isoformat()
