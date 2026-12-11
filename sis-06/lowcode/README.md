# StudyRoom — low-code / no-code version

Platform: **LibreOffice Calc** (free, open source), formulas only — no macros, no scripts.
The same `.xlsx` opens in Google Sheets (free Google account) and Excel; formulas are standard.

Files:
- `studyroom-lowcode.xlsx` — the implementation. Sheets: `Requests` (inputs + formulas + result),
  `Bookings` (fictional existing bookings), `Lists` (allowed rooms, named range `Rooms`).
- `requests-results.csv`, `bookings.csv` — CSV export of the recalculated sheets.

To use: type Room / Start (text `HH:MM`) / Duration into a new row of `Requests`, copy the formulas
of columns E–I and K down from the row above. Column H shows the result; column K compares it to
column J (Expected).
