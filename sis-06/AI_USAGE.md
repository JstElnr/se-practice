# AI Usage Disclosure — SIS #06

Required by the course academic policy (Generative AI use level **D — AI-integrated**).
You are responsible for the accuracy, testing and integrity of everything you submit,
including anything an AI tool produced.

| Tool | Exact model / plan | Used for | Which files it touched |
| --- | --- | --- | --- |
| Claude (claude.ai, agent mode with sandbox shell) | claude-opus-5-5 | code-based implementation (Task 2) | code/validate.py, code/logic.py, code/output.py, code/app.py, code/run_tests.py, code/README.md, code/bookings.csv |
| Claude (same session) | claude-opus-5-5 | read-only code review (Task 5) | none — "do not modify files" (checked with sha256sum before/after) |
| Claude (same session) | claude-opus-5-5 | low-code formulas, screenshots, tests, report and this file drafted | lowcode/*, evidence/*, report.md, submission.yml, AI_USAGE.md |

**The low-code platform's built-in AI:** not used (LibreOffice Calc has none). The spreadsheet
formulas themselves were written by Claude (see the row above).

**The code review ran in a mode where the assistant could not modify files, and `git status`
showed no change afterwards:** yes — verified with `sha256sum -c` on all files in code/ (all OK)

**Every finding in report.md §6.2 was labelled after I opened the file or ran the case myself:** no — the commands were run in the AI session and the outputs are real; the labels were proposed by the assistant and I reviewed them

**The eight test cases in report.md §5 were written before I built either version:** no — the cases were planned (contract and examples in §2.3) before the code, but the T1–T10 table and run_tests.py were written down after the code, in the same short AI session

**No simulated or mocked result is counted as PASS:** yes

**I tested only my own application, on my own machine or my own free account:** yes

**The acceptance criteria, the labels, the verdicts, the threat model, the selection, the decision
and the reflection are my own judgement, written by me:** no — drafted by the assistant and reviewed by me; the reflection (§10) I wrote myself

**Every output in report.md was pasted from a real run, unedited:** yes — except §6.3 re-test where the T1–T10 lines are shortened to "... all PASS" (full listing in §6.4)

**No real credentials, payment details, student records or personal data are anywhere in `sis-06/`:** yes

**Anything I accepted from the AI without fully understanding it:**
The nested IF / COUNTIFS formula in column H of lowcode/studyroom-lowcode.xlsx and the CSV parsing
in code/app.py (load_bookings) were accepted after checking their outputs, not line by line.

Signed: Alga Yelnur
Date: 11.12.2026
