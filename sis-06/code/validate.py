"""Input validation for the StudyRoom booking check. No business rules here."""
import re

ROOMS = {"A101", "A102", "B201"}
TIME_RE = re.compile(r"^(\d{2}):(\d{2})$")
DIGITS_RE = re.compile(r"^[0-9]{1,3}$")


class ValidationError(Exception):
    pass


def parse_request(room, start, duration):
    """Return (room, start_minutes, duration_minutes) or raise ValidationError."""
    room = (room or "").strip()
    if room not in ROOMS:
        raise ValidationError("Unknown room")

    m = TIME_RE.match((start or "").strip())
    if not m or int(m.group(2)) not in (0, 30):
        raise ValidationError("Start must be HH:MM on :00 or :30")
    start_min = int(m.group(1)) * 60 + int(m.group(2))

    dur_text = str(duration).strip()
    if not DIGITS_RE.match(dur_text):
        raise ValidationError("Duration must be 30-180 minutes in steps of 30")
    dur = int(dur_text)
    if dur < 30 or dur > 180 or dur % 30 != 0:
        raise ValidationError("Duration must be 30-180 minutes in steps of 30")

    return room, start_min, dur
