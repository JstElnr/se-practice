"""User-facing messages only."""


def hhmm(minutes):
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def approved(room, start_min, end_min):
    return f"APPROVED {room} {hhmm(start_min)}-{hhmm(end_min)}"


def rejected(reason):
    return f"REJECTED: {reason}"


def data_error():
    return "ERROR: booking data unavailable; nothing was saved"
