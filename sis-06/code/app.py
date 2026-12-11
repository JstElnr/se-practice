"""StudyRoom CLI: check one or more booking requests against existing bookings.

usage: python app.py BOOKINGS_CSV ROOM START DURATION [ROOM START DURATION ...]
"""
import csv
import sys

from validate import parse_request, ValidationError, TIME_RE
from logic import decide
import output


def load_bookings(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            s = TIME_RE.match(r.get("start") or ""); e = TIME_RE.match(r.get("end") or "")
            if not (r.get("room") and s and e):
                raise ValueError("malformed booking row")
            rows.append((r["room"], int(s.group(1)) * 60 + int(s.group(2)),
                         int(e.group(1)) * 60 + int(e.group(2))))
    return rows


def main(argv):
    if len(argv) < 5 or (len(argv) - 2) % 3 != 0:
        print(__doc__.strip().splitlines()[-1])
        return 1
    try:
        bookings = load_bookings(argv[1])
    except (OSError, ValueError):
        print(output.data_error())
        return 2
    args = argv[2:]
    for i in range(0, len(args), 3):
        try:
            room, start_min, dur = parse_request(*args[i:i + 3])
        except ValidationError as e:
            print(output.rejected(e))
            continue
        ok, reason, end_min = decide(room, start_min, dur, bookings)
        print(output.approved(room, start_min, end_min) if ok else output.rejected(reason))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
