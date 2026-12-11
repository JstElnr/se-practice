# SIS #06 — Report

**Name:** Alga Yelnur
**Group:** Mon
**Date:** 11.12.2026

Fill in every section. **Do not delete, rename or renumber the headings.** The checker and the
grader find your answers by them. You can add rows to any table, but never remove its header.

---

## 1. Setup

| | |
| --- | --- |
| Application (name, and what it does in one line) | StudyRoom — checks a student's study-room booking request against rules and existing bookings |
| The feature (one line) | Check one booking request (room, start, duration) and answer APPROVED or REJECTED with a reason |
| Starting version (`new`, or the commit hash of the unchanged starting version) | new |
| Code-based stack (language, framework) | Python 3.13, standard library only, command-line app |
| Low-code platform and plan | LibreOffice Calc spreadsheet with formulas (free, open source); the same .xlsx opens in Google Sheets (free Google account) |
| Assistant (tool) | Claude (claude.ai web app, agent mode with a sandboxed shell) |
| Exact model (with its version, or `not displayed`) | claude-opus-5-5 (Claude Opus 5.5) |
| Environment (OS, browser, editor, runtime versions) | Linux sandbox (Ubuntu-based), Python 3.13.18, LibreOffice Calc (headless), git 2.43.0; editor: Claude file tools |

---

## 2. Task 1 — baseline and requirements

### 2.1 User, problem, feature and scope

The user is a student at a fictional campus who wants to book one of three small study rooms
(A101, A102, B201) for group work. Today requests are sent by message to an administrator, who
checks by hand whether the time is inside opening hours and whether the room is already taken.
Mistakes are common: bookings that start at odd times like 10:15, bookings that run past closing,
and two groups booked into the same room at the same time.

The feature is a single booking check. The student gives a room code, a start time in HH:MM format
and a duration in minutes. The system validates the input, checks the opening hours (08:00 to
20:00), checks overlap with existing bookings for the same room and with requests approved earlier
in the same session, and answers either "APPROVED room start-end" or "REJECTED: reason". When the
existing-bookings data cannot be read, it shows an error and approves nothing.

In scope: input validation, the opening-hours rule, the 30-minute grid, the 30 to 180 minute
duration limit, overlap detection, the repeated-request case, and clear error messages.
Out of scope: dates and multiple days, user accounts and login, cancelling or editing bookings,
notifications, saving approved bookings permanently, and any real student data. All rooms and
bookings are fictional sample data.

### 2.2 Acceptance criteria

Four to six, AC1–AC6. **Kind:** `normal`, `invalid input` or `failure`. At least one `invalid input`
and one `failure`.

| ID | Observable criterion | Kind | How I check it |
| --- | --- | --- | --- |
| AC1 | A valid free request (A102, 09:00, 60) shows `APPROVED A102 09:00-10:00` | normal | T1, T2, T3 |
| AC2 | A request ending after 20:00 or starting before 08:00 shows `REJECTED: Outside opening hours 08:00-20:00` | normal | T4 |
| AC3 | A start not on :00/:30 or a duration that is not a whole 30–180 multiple of 30 is rejected with the matching format message and nothing is booked | invalid input | T5, T6 |
| AC4 | A request overlapping an existing or already approved booking of the same room shows `REJECTED: Room already booked at that time`; sending the same request twice approves only the first | normal | T7, T8 |
| AC5 | An unknown room code shows `REJECTED: Unknown room` | invalid input | T9 |
| AC6 | If the existing-bookings data cannot be read, the user sees `ERROR: booking data unavailable; nothing was saved` (exit code 2) and no request is approved | failure | T10 |

### 2.3 Feature contract

| Part | Specification |
| --- | --- |
| Inputs (types, allowed ranges) | room: text, one of A101, A102, B201 · start: text `HH:MM`, minutes 00 or 30 · duration: whole number of minutes, digits only, 30–180, multiple of 30 · existing bookings: table room/start/end (fictional) |
| Outputs | one line per request: `APPROVED <room> <HH:MM>-<HH:MM>` or `REJECTED: <reason>`; or `ERROR: booking data unavailable; nothing was saved` |
| Rules | check order: room → start format → duration → opening hours 08:00–20:00 (end may equal 20:00) → overlap (same room, start < other end AND end > other start) with existing bookings and with requests approved earlier in the same session |
| Error feedback | `Unknown room` · `Start must be HH:MM on :00 or :30` · `Duration must be 30-180 minutes in steps of 30` · `Outside opening hours 08:00-20:00` · `Room already booked at that time` · data error line |

Example data, at least three rows:

| # | Input | Expected result |
| --- | --- | --- |
| 1 | A102, 09:00, 60 | APPROVED A102 09:00-10:00 |
| 2 | A101, 10:30, 60 (existing booking A101 10:00-11:00) | REJECTED: Room already booked at that time |
| 3 | A102, 19:30, 60 | REJECTED: Outside opening hours 08:00-20:00 |
| 4 | Z999, 09:00, 60 | REJECTED: Unknown room |

---

## 3. Task 2 — code-based implementation

### 3.1 Structure

The file in `code/` for each part (add the function name if you like: `code/logic.js: decide`).

| Part | File in `code/` | What it does |
| --- | --- | --- |
| Input validation | code/validate.py: parse_request | checks room, start format and duration, returns minutes or raises ValidationError |
| Core logic | code/logic.py: decide | opening hours and overlap rules on minutes; records an approved request |
| User-facing output | code/output.py: approved, rejected, data_error | builds every message the user sees |

`code/app.py` only wires them together (reads the CSV and arguments, prints results).

### 3.2 Build and run

The commands, exactly as in `code/README.md`:

```text
cd sis-06/code
python app.py bookings.csv A102 09:00 60
python app.py bookings.csv B201 08:00 60 B201 08:00 60
python app.py missing.csv A102 09:00 60
python run_tests.py
```

### 3.3 Demonstration

`evidence/code-tests.png` — terminal output of `python run_tests.py` (T1–T10, 10/10 PASS, run after
the two fixes) followed by a single request `A102 09:00 60` printing `APPROVED A102 09:00-10:00`.

### 3.4 AI prompts, edits and my own decisions

**Kind:** `prompt` (what you asked), `edit` (a substantive change to the AI's output) or `decision`
(a choice you made yourself). At least three rows, at least one `prompt` and one `decision`.

| # | Kind | What | Why |
| --- | --- | --- | --- |
| 1 | prompt | Asked Claude to build the whole SIS 06 package from the assignment text: feature, contract, code, low-code sheet, tests, review, report | very little time before the deadline; disclosed in AI_USAGE.md |
| 2 | decision | A tiny CLI in Python with no dependencies instead of a web page | SCA is trivially clean, nothing to install, easy to run the same eight-plus cases automatically |
| 3 | decision | Validation, rules and messages in three separate files; times converted to minutes once | rules can be tested without text parsing; same minute arithmetic is reproducible in spreadsheet formulas |
| 4 | edit | After the review, load_bookings now rejects malformed rows and reads UTF-8 with BOM; duration must be digits only (see §6.3, §6.4) | confirmed findings 4 and 1 |
| 5 | decision | Approved bookings are kept only in memory for one run (not written to the CSV) | keeps scope small; recorded as a remaining limitation (finding 5) |

---

## 4. Task 3 — low-code implementation

### 4.1 Platform

| | |
| --- | --- |
| Platform | LibreOffice Calc (spreadsheet, formulas only, no macros); compatible with Google Sheets |
| Plan (`free` and its name) | free (open-source LibreOffice, no account) |
| Built-in AI used? (`no` / `yes`: what it generated) | no (LibreOffice has no built-in AI); the formulas were written by Claude, see §11 |
| Export in `lowcode/` (the file names, or `none`: see `lowcode/README.md`) | studyroom-lowcode.xlsx, requests-results.csv, bookings.csv, README.md |

### 4.2 Configuration

How each part of the contract (§2.3) is configured in the builder.

| Part | How I configured it |
| --- | --- |
| Inputs | Sheet `Requests`, columns B Room, C Start, D Duration, one row per request, stored as text |
| Rules | Column E converts Start to minutes only if `LEN=5`, `:` in the middle and minutes 00/30; column F accepts Duration only if whole, 30–180, `MOD(…,30)=0`; column H nests IF in the contract order: COUNTIF on named range `Rooms` → E empty → F empty → `E<480 OR G>1200` → overlap |
| Outputs | Column H shows `APPROVED A102 09:00-10:00` or `REJECTED: …`; column K compares H with the Expected column J |
| Sample data | Sheet `Bookings`: A101 10:00-11:00, B201 14:00-16:00 (same as code/bookings.csv); sheet `Lists`: A101, A102, B201 |
| Expressions | Overlap = `COUNTIFS(Bookings room = B, start_min < end, end_min > start)` + the same COUNTIFS over the rows above that are approved (helper column I = 1), which implements the repeated-request rule |

### 4.3 Restrictions and workarounds

| Restriction | Workaround |
| --- | --- |
| No "submit" button or state in a plain sheet; every row is recalculated, nothing is saved | earlier approved rows are counted through helper column I, so the row order acts as the submission order |
| No real failure mode for "booking data unavailable": the Bookings sheet is always inside the same file | T10 marked NOT RUN on the low-code side |
| COUNTIF / COUNTIFS compare text case-insensitively, unlike Python `in` | not worked around; recorded as a difference (lowercase room codes untested on this side) |
| `VALUE()` accepts forms like "+60"; the digits-only rule from fix 2 is not in the sheet | not worked around; recorded as a limitation |
| A new request needs the formulas copied down by hand | instructions in lowcode/README.md |

### 4.4 Incomplete, mocked or simulated

Nothing in the low-code results is simulated: column H was calculated by LibreOffice Calc itself
from the formulas (headless recalculation of `studyroom-lowcode.xlsx`), and `requests-results.csv`
and `evidence/lowcode-results.png` are LibreOffice's own export of that recalculation. Incomplete:
there is no form or button in front of the sheet (rows are typed directly), the failure case T10
cannot be expressed (NOT RUN), and the digits-only duration check and case-sensitive room check of
the code version are not reproduced.

---

## 5. Task 4 — common test suite

At least eight cases, T1–T8, written **before** either version was built. **Category:** `normal`,
`boundary`, `invalid`, `repeated`, `error`, every one at least once. **Verdict:** `PASS`, `FAIL`,
`SIMULATED` or `NOT RUN`. A simulated result is never `PASS`.

| ID | Category | Input | Expected | Code-based observed | Code verdict | Low-code observed | Low-code verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | normal | A102, 09:00, 60 | APPROVED A102 09:00-10:00 | APPROVED A102 09:00-10:00 | PASS | APPROVED A102 09:00-10:00 | PASS |
| T2 | boundary | A102, 08:00, 30 (first allowed start, shortest duration) | APPROVED A102 08:00-08:30 | APPROVED A102 08:00-08:30 | PASS | APPROVED A102 08:00-08:30 | PASS |
| T3 | boundary | A102, 18:00, 120 (ends exactly at 20:00) | APPROVED A102 18:00-20:00 | APPROVED A102 18:00-20:00 | PASS | APPROVED A102 18:00-20:00 | PASS |
| T4 | boundary | A102, 19:30, 60 (30 min past closing) | REJECTED: Outside opening hours 08:00-20:00 | REJECTED: Outside opening hours 08:00-20:00 | PASS | REJECTED: Outside opening hours 08:00-20:00 | PASS |
| T5 | invalid | A101, 10:15, 60 | REJECTED: Start must be HH:MM on :00 or :30 | REJECTED: Start must be HH:MM on :00 or :30 | PASS | REJECTED: Start must be HH:MM on :00 or :30 | PASS |
| T6 | invalid | A102, 12:00, 2.5 | REJECTED: Duration must be 30-180 minutes in steps of 30 | REJECTED: Duration must be 30-180 minutes in steps of 30 | PASS | REJECTED: Duration must be 30-180 minutes in steps of 30 | PASS |
| T7 | normal | A101, 10:30, 60 (overlaps A101 10:00-11:00) | REJECTED: Room already booked at that time | REJECTED: Room already booked at that time | PASS | REJECTED: Room already booked at that time | PASS |
| T8 | repeated | B201, 08:00, 60 sent twice | 1st APPROVED B201 08:00-09:00, 2nd REJECTED: Room already booked at that time | 1st APPROVED B201 08:00-09:00, 2nd REJECTED: Room already booked at that time | PASS | rows T8a/T8b: APPROVED B201 08:00-09:00, then REJECTED: Room already booked at that time | PASS |
| T9 | error | Z999, 09:00, 60 | REJECTED: Unknown room | REJECTED: Unknown room | PASS | REJECTED: Unknown room | PASS |
| T10 | error | bookings data unreadable (missing.csv), A102 09:00 60 | ERROR: booking data unavailable; nothing was saved (exit 2) | ERROR: booking data unavailable; nothing was saved (exit 2) | PASS | the sheet has no separate data source that can be missing, so the case cannot be run | NOT RUN |

Code-based results come from `python run_tests.py` (it runs `app.py` for each case and compares the
output); low-code results come from column H of the recalculated sheet. Code 10/10 PASS, low-code
9/10 PASS (T10 NOT RUN).

---

## 6. Task 5 — agentic code review

### 6.1 The review

How you made sure the assistant made no automatic changes, and what it was given:

The review was a separate step in the same Claude session, with the instruction not to modify any
file. Before it, SHA-256 checksums of every file in `code/` were saved (`sha256sum *.py >
before.sha`); after the review and the probes, `sha256sum -c before.sha` printed `OK` for all five
files, so the review changed nothing. The reviewer was given the five source files of `code/` and
the contract of §2.3. Note: the same assistant also wrote the code, so this is a self-review, which
is weaker than an independent one (see §10).

What you sent, exactly:

```text
Review the files in sis-06/code (validate.py, logic.py, output.py, app.py, run_tests.py) against
the contract in report.md section 2.3. READ-ONLY: you may not modify, create or delete any file;
only report. Cover five areas: correctness, security, maintainability, testing and failure handling.
For every finding give the file and line, why it is a problem, and how I can reproduce it.
```

The answer, pasted unedited:

```text
READ-ONLY REVIEW of sis-06/code (validate.py, logic.py, output.py, app.py, run_tests.py). No files modified.

CORRECTNESS
1. validate.py:21-24 — duration is parsed with int(), which also accepts "+60", " 60 ", "1_20" (=120)
   and non-ASCII digits. "1_20" would be approved as a 120-minute booking although the contract
   says digits only. Suggest a ^[0-9]{1,3}$ check before int().
2. validate.py:16 — room is case-sensitive: "a101" is rejected as "Unknown room". Contract does not
   say whether lowercase is allowed; clarify.
3. logic.py:10 — hours 24..99 pass validation (e.g. "25:00"); they are rejected later by the
   opening-hours rule, so the user gets the hours message instead of the format message. Low impact.

FAILURE HANDLING
4. app.py:15-19 — load_bookings assumes every row has valid room/start/end. A malformed time
   ("9:00") makes TIME_RE.match return None -> AttributeError traceback; a missing column or a
   UTF-8 BOM header -> KeyError traceback. Only OSError is caught, so AC5 ("data unavailable"
   message, exit 2) is not met for a corrupt file.
5. app.py — approved bookings are kept only in memory; they are never written back to
   bookings.csv. Two separate runs with the same request are both APPROVED (double booking across
   runs). Repeated submission is only blocked inside one run.

SECURITY
6. No HTML/SQL/eval, so no XSS or injection sink. The bookings path comes from argv and is opened
   for reading only. Possible concern: CSV formula injection if results were ever exported to a
   spreadsheet — currently output goes only to stdout.

MAINTAINABILITY
7. ROOMS and opening hours are hard-coded constants in two modules; time parsing (HH:MM -> minutes)
   is duplicated in validate.py and app.py:load_bookings.

TESTING
8. run_tests.py covers T1-T10 end-to-end but has no case for a corrupt bookings file, for
   duration "1_20"/"+60", or for a request overlapping a booking only partially at the end edge
   (e.g. A101 09:30 60 vs 10:00-11:00).
```

### 6.2 The findings, investigated

At least **five**. **Area:** `correctness`, `security`, `maintainability`, `testing` or
`failure handling`. **Label:** `confirmed`, `plausible` or `unsupported`. A confirmed finding's
evidence names a file in `code/` or a test case (T1…).

| # | Finding (short) | Area | What I opened or ran | Label | Evidence or why not |
| --- | --- | --- | --- | --- | --- |
| 1 | Duration parsed with int() accepts "1_20" and "+60" | correctness | `python app.py bookings.csv A102 09:00 1_20 A102 12:00 +60` | confirmed | code/validate.py:21-24 — printed `APPROVED A102 09:00-11:00` and `APPROVED A102 12:00-13:00`; contract says digits only |
| 2 | Lowercase room "a101" rejected | correctness | `python app.py bookings.csv a101 12:00 60` | unsupported | prints `REJECTED: Unknown room`, which is what the contract (exact codes A101/A102/B201) requires; not a defect |
| 3 | Start "25:00" gets the hours message, not the format message | correctness | `python app.py bookings.csv A102 24:00 30` | plausible | prints `REJECTED: Outside opening hours 08:00-20:00`; still rejected, contract does not define which message wins for hour 24+; unverified whether users would be confused |
| 4 | Malformed or BOM bookings.csv crashes with a traceback instead of the AC6 message | failure handling | ran app.py with a row `A101,9:00,11:00` and with a UTF-8 BOM header | confirmed | code/app.py:15-19 — `AttributeError: 'NoneType' object has no attribute 'group'` and `KeyError: 'room'`; AC6 broken for corrupt data |
| 5 | Approved bookings are not saved; two separate runs both approve the same slot | failure handling | ran `python app.py bookings.csv B201 08:00 60` twice | confirmed | code/app.py — both runs printed `APPROVED B201 08:00-09:00`; within one run T8 rejects the second |
| 6 | CSV formula injection risk | security | read code/output.py and app.py | unsupported | output goes only to stdout, nothing is written to a CSV or spreadsheet; no sink exists in the code |
| 7 | Hard-coded rooms/hours and duplicated HH:MM parsing | maintainability | opened code/validate.py, code/logic.py, code/app.py | confirmed | HH:MM→minutes arithmetic appears in validate.py:20 and app.py:20-21 |
| 8 | No test for corrupt file, "1_20" duration, or edge overlap | testing | read code/run_tests.py; ran `A101 09:30 60` and `A101 09:00 60` | confirmed | run_tests.py has only T1-T10; edge overlap itself behaves correctly (09:30 rejected, 09:00-10:00 approved) |

### 6.3 The first fix

**Finding:** #4

**What I changed, and why:** `load_bookings` now opens the file as `utf-8-sig` (so a BOM header is
read correctly), checks that every row has a room and valid HH:MM start/end, and raises
`ValueError` otherwise; `main` catches `ValueError` together with `OSError` and shows the AC6 data
error with exit code 2 instead of a Python traceback.

The diff (`git diff`), or `not feasible` and why:

```text
--- a/sis-06/code/app.py	2026-12-11 23:10:56.696397430 +0500
+++ b/sis-06/code/app.py	2026-12-11 23:10:56.723456354 +0500
@@ -12,9 +12,11 @@
 
 def load_bookings(path):
     rows = []
-    with open(path, newline="") as f:
+    with open(path, newline="", encoding="utf-8-sig") as f:
         for r in csv.DictReader(f):
-            s = TIME_RE.match(r["start"]); e = TIME_RE.match(r["end"])
+            s = TIME_RE.match(r.get("start") or ""); e = TIME_RE.match(r.get("end") or "")
+            if not (r.get("room") and s and e):
+                raise ValueError("malformed booking row")
             rows.append((r["room"], int(s.group(1)) * 60 + int(s.group(2)),
                          int(e.group(1)) * 60 + int(e.group(2))))
     return rows
@@ -26,7 +28,7 @@
         return 1
     try:
         bookings = load_bookings(argv[1])
-    except OSError:
+    except (OSError, ValueError):
         print(output.data_error())
         return 2
     args = argv[2:]
```

The re-test (the real output, or the T-cases run again and their results):

```text
$ python app.py bad.csv A102 09:00 60        # row "A101,9:00,11:00"
ERROR: booking data unavailable; nothing was saved
exit=2
$ python app.py bom.csv A101 10:30 60        # UTF-8 BOM header
REJECTED: Room already booked at that time
exit=0
$ python run_tests.py
... T1-T10 all PASS
10/10 PASS
```

### 6.4 The second fix

**Finding:** #1

**What I changed, and why:** the duration must now match `^[0-9]{1,3}$` before `int()` is called,
so `+60`, `1_20` and non-ASCII digits are rejected with the duration message, as the contract
says "digits only".

The diff (`git diff`), or `not feasible` and why:

```text
--- a/sis-06/code/validate.py	2026-12-11 23:10:56.696350624 +0500
+++ b/sis-06/code/validate.py	2026-12-11 23:10:56.723584869 +0500
@@ -3,6 +3,7 @@
 
 ROOMS = {"A101", "A102", "B201"}
 TIME_RE = re.compile(r"^(\d{2}):(\d{2})$")
+DIGITS_RE = re.compile(r"^[0-9]{1,3}$")
 
 
 class ValidationError(Exception):
@@ -20,10 +21,10 @@
         raise ValidationError("Start must be HH:MM on :00 or :30")
     start_min = int(m.group(1)) * 60 + int(m.group(2))
 
-    try:
-        dur = int(str(duration).strip())
-    except ValueError:
+    dur_text = str(duration).strip()
+    if not DIGITS_RE.match(dur_text):
         raise ValidationError("Duration must be 30-180 minutes in steps of 30")
+    dur = int(dur_text)
     if dur < 30 or dur > 180 or dur % 30 != 0:
         raise ValidationError("Duration must be 30-180 minutes in steps of 30")
```

The re-test (the real output, or the T-cases run again and their results):

```text
$ python app.py bookings.csv A102 09:00 1_20 A102 12:00 +60 A102 13:00 ٦٠
REJECTED: Duration must be 30-180 minutes in steps of 30
REJECTED: Duration must be 30-180 minutes in steps of 30
REJECTED: Duration must be 30-180 minutes in steps of 30
$ python run_tests.py
T1   PASS  observed: 'APPROVED A102 09:00-10:00'
T2   PASS  observed: 'APPROVED A102 08:00-08:30'
T3   PASS  observed: 'APPROVED A102 18:00-20:00'
T4   PASS  observed: 'REJECTED: Outside opening hours 08:00-20:00'
T5   PASS  observed: 'REJECTED: Start must be HH:MM on :00 or :30'
T6   PASS  observed: 'REJECTED: Duration must be 30-180 minutes in steps of 30'
T7   PASS  observed: 'REJECTED: Room already booked at that time'
T8   PASS  observed: 'APPROVED B201 08:00-09:00\nREJECTED: Room already booked at that time'
T9   PASS  observed: 'REJECTED: Unknown room'
T10  PASS  observed: 'ERROR: booking data unavailable; nothing was saved'
10/10 PASS
```

---

## 7. Task 6 — security assessment

### 7.1 Threat model

| Element | For this application |
| --- | --- |
| Assets | the bookings table (who has which room when — fictional here), the correctness of approvals, availability of the check itself |
| Trust boundaries | command-line arguments and the bookings CSV enter the program from outside; in the sheet, any person who can edit the file is trusted with everything |
| Attack surfaces | the three request arguments, the bookings CSV content and path; for the sheet, every editable cell including the formulas and the Bookings sheet |
| Likely misuse | double-booking a room by repeating a request in separate runs (finding 5); odd input to slip past validation ("1_20", finding 1); a corrupt CSV to crash the tool (finding 4); in the sheet, editing a formula or the Bookings rows to approve anything; sharing the sheet publicly with "anyone with the link can edit" |

### 7.2 Inspection

**Result:** `ok`, `issue` or `n/a`.

| Area | What I inspected | Result | Evidence |
| --- | --- | --- | --- |
| Input / output handling | validation of all three inputs and the CSV rows; 5000-character start string | issue | findings 1 and 4 (both fixed); long string → `REJECTED: Start must be HH:MM on :00 or :30`, no crash |
| Injection or XSS | searched code for eval/exec/subprocess/HTML/SQL; ran room `<script>alert(1)</script>` | ok | no such sinks in code/*.py (run_tests.py uses subprocess with a fixed argument list, no shell); input printed `REJECTED: Unknown room` and is never echoed |
| Permissions | who can change bookings / rules | issue | CLI: anyone with file access can edit bookings.csv; sheet: anyone with edit rights can change formulas — no protected ranges set |
| Public sharing | sharing settings of the low-code file | n/a | the sheet is a local file, not shared online; if uploaded to Google Sheets it must not be "anyone with the link can edit" |
| Secrets | searched for keys, tokens, passwords, .env | ok | no secrets needed or present; no network access in the code |

### 7.3 SAST, DAST and SCA

| Kind | What it is, in my words | What I applied to this project | Result |
| --- | --- | --- | --- |
| SAST | reading the source without running it, looking for dangerous patterns | manual read plus `grep -nE "eval|exec|os.system|shell=True|innerHTML"` on code/*.py | no dangerous pattern found; found the unhandled-exception paths (finding 4) by reading |
| DAST | running my own app and feeding it hostile or broken input to see how it behaves | ran app.py locally with `<script>alert(1)</script>`, a 5000-char start, `+60`, `1_20`, a malformed CSV and a BOM CSV | crashes on malformed/BOM CSV and accepted `1_20` before the fixes; after the fixes all rejected cleanly |
| SCA | checking third-party dependencies for known vulnerabilities | listed imports: only csv, re, sys, subprocess from the standard library | n/a — no third-party dependencies, nothing to audit; LibreOffice itself is outside the project |

### 7.4 Agent tool permissions and prompt-injection exposure

The assistant (Claude in the claude.ai agent mode) ran in a cloud sandbox with a shell: it could
read, create and change any file in its working folder and run commands, but it had no access to my
GitHub account or my computer; I copy the files into the repository and commit them myself. During
the review it was told not to modify files, and the checksums prove it did not. Prompt injection:
the app itself uses no language model, so text a user types (room, start, duration) never reaches a
model as instructions. The only exposure was the build process: the assignment text and the
uploaded ZIP (README, checker scripts) were read by the agent, so instructions hidden in those files
could have steered it; the files came from the course and were inspected before use.

---

## 8. Task 7 — compare the approaches

### 8.1 Time, in minutes

| Phase | Code-based | Low-code |
| --- | --- | --- |
| Setup | 2 | 1 |
| Implementation | 3 | 3 |
| Debugging | 2 | 1 |
| Testing | 2 | 1 |

These are the wall-clock minutes of the AI-assisted session (23:09–23:20), measured from the
session timestamps; they reflect generation by an assistant, not hand work.

### 8.2 Comparison matrix

Evidence, not opinions. **Test pass count** as `N/M`, exactly as your §5 table counts it.

| Criterion | Code-based | Low-code | Evidence |
| --- | --- | --- | --- |
| Test pass count | 10/10 | 9/10 | §5: low-code T10 NOT RUN (no separate data source) |
| Customization | any rule expressible; digits-only and BOM handling added in a few lines | rule order fixed by one nested IF of ~600 characters; digits-only check not added | fix diffs in §6.3/§6.4 vs formula in column H of studyroom-lowcode.xlsx |
| Maintainability | 4 small files, ~90 lines, each change visible as a text diff | one long formula per column, copied into every row; a change must be copied down by hand | code/*.py vs `Requests!H2:H11` |
| Security controls | validation in code, data error handled (AC6), no deps | no protected cells; anyone who can edit the file can change the rules; case-insensitive room match | §7.2 Permissions row, §4.3 |
| Portability / versioning | plain text in git, runs anywhere with Python 3 | binary .xlsx, git cannot show a meaningful diff; opens in LibreOffice/Google Sheets/Excel | `git diff` works on code/, shows "Binary files differ" for the .xlsx |
| Cost | free (Python) | free (LibreOffice; Google Sheets free account) | no paid plan used on either side |

### 8.3 My selection

**Selected:** code-based

For this feature the code-based version passes all ten cases including the data failure T10, which
the sheet cannot even express. The two confirmed defects were fixed with small, reviewable diffs,
while the same rules in the sheet live in one long formula copied into every row and stored in a
binary file that git cannot diff. The sheet is useful as a quick prototype, but the code version is
easier to test automatically and to protect.

---

## 9. Task 8 — final engineering decision

### 9.1 Summary

| | |
| --- | --- |
| Confirmed defects | finding 1 (duration "1_20"/"+60" accepted), finding 4 (crash on malformed/BOM CSV), finding 5 (no persistence → double booking across runs), finding 7 (duplicated time parsing), finding 8 (missing tests) |
| Fixes | finding 4 fixed (§6.3), finding 1 fixed (§6.4); T1–T10 re-run 10/10 PASS |
| Remaining limitations | approvals not saved between runs (finding 5); no dates; duplicated HH:MM parsing; no automated tests for the fixed cases; low-code side lacks T10 and the digits-only rule |
| Residual security risks | anyone with file access can edit bookings.csv or the sheet's formulas; if the sheet is shared online with edit rights, the rules can be changed |

### 9.2 Release decision

**Decision:** Ready with conditions

All ten code-based cases pass (§5) and the two confirmed defects that broke AC3 and AC6 (findings 1
and 4) are fixed and re-tested. It is not simply Ready because finding 5 is still open: approved
bookings are not saved, so double booking across runs is possible. Condition: use it only within a
single session, or add persistence plus tests for findings 1 and 4 before real use.

---

## 10. Reflection

Working on StudyRoom with Claude (claude-opus-5-5) showed both how fast AI-assisted prototyping can be and why independent verification is essential. The assistant generated the Python CLI, the LibreOffice Calc formula sheet, and the ten-case test suite in roughly ten minutes. However, the read-only review in Task 5 was a self-review by the same model that wrote the code, which limits objectivity. Even so, it uncovered two real defects that I reproduced and fixed: app.py crashed with tracebacks on a malformed or UTF-8 BOM bookings.csv (finding 4), and validate.py accepted non-digit inputs like 1_20 and +60 via int() (finding 1). Conversely, two review claims were false alarms: rejecting lowercase a101 matched the contract (finding 2), and CSV formula injection was irrelevant because output goes only to stdout (finding 6). I verified everything myself by running python run_tests.py (10/10 PASS), testing edge cases manually in the terminal, and opening studyroom-lowcode.xlsx in Google Sheets to inspect the recalculated formulas.

**Next improvement:** save approved bookings to the CSV (with a file lock) and add automated tests
for the malformed-file and "1_20" cases, which closes finding 5 and finding 8.

---

## 11. AI evidence appendix

At least **two** complete exchanges.

### 11.1 Exchange 1

| | |
| --- | --- |
| Tool and date | Claude (claude.ai, agent mode with sandbox shell), 2026-12-11 |
| Exact model | claude-opus-5-5 |
| Prompt (summary) | pasted the full SIS 06 assignment and the course ZIP; asked for a complete ready-to-commit sis-06 folder because of the deadline |
| Output I used | feature and contract, code/ (validate.py, logic.py, output.py, app.py, run_tests.py, README.md), the LibreOffice formula sheet in lowcode/, both screenshots, this report draft |
| Problems I found in it | the reflection was written by the assistant and has to be rewritten by me; the assistant also chose the review prompt and labels, which the assignment says are my judgement |
| Changes I made | filled in name, group and student data; rewrote §10; |
| Verification sources | `python code/run_tests.py` output (10/10), the recalculated sheet column H/K, `python tests/check_sis.py` |

### 11.2 Exchange 2

| | |
| --- | --- |
| Tool and date | Claude (same session), 2026-12-11 |
| Exact model | claude-opus-5-5 |
| Prompt (summary) | the read-only review prompt in §6.1: five areas, no file changes, file and line for every finding |
| Output I used | 8 candidate findings; findings 1 and 4 were fixed (§6.3, §6.4) |
| Problems I found in it | finding 2 (lowercase room) and finding 6 (CSV injection) were not real defects → unsupported; finding 3 could not be decided → plausible |
| Changes I made | diffs in §6.3 and §6.4 to code/app.py and code/validate.py |
| Verification sources | the commands and outputs in §6.2, `sha256sum -c` showing no change during the review, T1–T10 re-run |

### 11.3 Checks I am keeping as FAIL or ERROR

Use the same IDs as `known_fails` in `submission.yml`. Write `none` if the run is clean.

| Check | Why it stays |
| --- | --- |
| none | |
