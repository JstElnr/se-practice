# StudyRoom — booking request check (code-based version)

Python 3.10+ standard library only. No install step, no dependencies.
`bookings.csv` holds fictional existing bookings.

```text
cd sis-06/code
python app.py bookings.csv A102 09:00 60
python app.py bookings.csv B201 08:00 60 B201 08:00 60
python app.py missing.csv A102 09:00 60
python run_tests.py
```

Files: `validate.py` (input validation), `logic.py` (rules), `output.py` (messages),
`app.py` (CLI wiring), `run_tests.py` (the T1–T10 cases from report §5).
