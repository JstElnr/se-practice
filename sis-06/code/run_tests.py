"""Runs the T1-T10 cases of report.md section 5 against app.py and prints observed vs expected."""
import subprocess
import sys

CASES = [
    ("T1", ["bookings.csv", "A102", "09:00", "60"], "APPROVED A102 09:00-10:00"),
    ("T2", ["bookings.csv", "A102", "08:00", "30"], "APPROVED A102 08:00-08:30"),
    ("T3", ["bookings.csv", "A102", "18:00", "120"], "APPROVED A102 18:00-20:00"),
    ("T4", ["bookings.csv", "A102", "19:30", "60"], "REJECTED: Outside opening hours 08:00-20:00"),
    ("T5", ["bookings.csv", "A101", "10:15", "60"], "REJECTED: Start must be HH:MM on :00 or :30"),
    ("T6", ["bookings.csv", "A102", "12:00", "2.5"], "REJECTED: Duration must be 30-180 minutes in steps of 30"),
    ("T7", ["bookings.csv", "A101", "10:30", "60"], "REJECTED: Room already booked at that time"),
    ("T8", ["bookings.csv", "B201", "08:00", "60", "B201", "08:00", "60"],
     "APPROVED B201 08:00-09:00\nREJECTED: Room already booked at that time"),
    ("T9", ["bookings.csv", "Z999", "09:00", "60"], "REJECTED: Unknown room"),
    ("T10", ["missing.csv", "A102", "09:00", "60"], "ERROR: booking data unavailable; nothing was saved"),
]

passed = 0
for tid, args, expected in CASES:
    r = subprocess.run([sys.executable, "app.py", *args], capture_output=True, text=True)
    observed = (r.stdout + r.stderr).strip()
    ok = observed == expected
    passed += ok
    print(f"{tid:4} {'PASS' if ok else 'FAIL'}  observed: {observed!r}")
print(f"{passed}/{len(CASES)} PASS")
