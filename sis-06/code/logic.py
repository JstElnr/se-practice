"""Core rules: opening hours and overlap. Works on minutes, knows nothing about input text or output."""
OPEN_MIN = 8 * 60     # 08:00
CLOSE_MIN = 20 * 60   # 20:00


def decide(room, start_min, dur, bookings):
    """bookings: list of (room, start_min, end_min). Returns (ok, reason, end_min).
    On approval the booking is appended to `bookings`."""
    end_min = start_min + dur
    if start_min < OPEN_MIN or end_min > CLOSE_MIN:
        return False, "Outside opening hours 08:00-20:00", end_min
    for b_room, b_start, b_end in bookings:
        if b_room == room and start_min < b_end and end_min > b_start:
            return False, "Room already booked at that time", end_min
    bookings.append((room, start_min, end_min))
    return True, "", end_min
