---
description: Automate a manual test case end-to-end (discover -> write -> run -> report).
argument-hint: test_cases/<TEST_CASE_ID>.md
---

# /automate-test-case

Usage: `/automate-test-case test_cases/CADM-LPM-2825.md`

Orchestrates the full pipeline for the given test case file, running each
agent in strict sequence and validating its output before moving on. Do
not blindly proceed to the next agent if the previous one failed.

## Steps

1. **Validate the test case file exists.**
   - Confirm `$1` (the path argument) exists and is readable.
   - If missing, stop immediately and tell the user the exact path that
     wasn't found. Do not guess an alternate path.

2. **Read the test case ID.**
   - Parse the file's YAML frontmatter and read the `id` field.
   - Compute the normalized ID (see
     `scripts/test_case_utils.py::normalize_test_case_id`) that all
     artifact/test filenames will use.
   - If `id` is missing or the frontmatter is malformed, stop and report
     this as a test case format problem — do not invent an ID.

3. **Run `discover-agent`** on this test case file.
   - Wait for it to finish before continuing (this is a strict sequential
     pipeline, not a parallel fan-out).

4. **Validate discovery output.**
   - Confirm `artifacts/discovery/<TEST_CASE_ID>-discovery.json` and
     `test_data/<TEST_CASE_ID>.json` both exist and are valid JSON.
   - If discovery reported non-empty `blocking_issues`, **stop the chain
     here**. Do not run `test-writer-agent` or `test-runner-agent`. Go
     directly to step 8 (report) so a BLOCKED report gets produced from
     what discovery found.
   - If either file is missing or invalid JSON, stop and report exactly
     what's wrong — do not proceed to test-writer-agent with partial
     input.

5. **Run `test-writer-agent`** on this test case file.
   - Wait for it to finish before continuing.

6. **Validate the generated test.**
   - Confirm `tests/test_<normalized_test_case_id>.py` exists.
   - Run a Python syntax/import check on it (e.g.
     `python -m py_compile tests/test_<normalized_test_case_id>.py`).
   - If this fails, stop the chain, report the syntax/import error, and do
     not run `test-runner-agent` against broken code.

7. **Run `test-runner-agent`** on this test case file.
   - Wait for it to finish before continuing.
   - Confirm `artifacts/execution/<TEST_CASE_ID>-execution.json` exists
     and is valid JSON afterward. If it doesn't exist, stop and report
     that the run produced no execution artifact rather than guessing a
     status.

8. **Run `report-agent`** on this test case file.
   - This step always runs if we got at least as far as having a
     discovery artifact (including the BLOCKED short-circuit from step 4),
     so the user always gets a report reflecting how far the pipeline got.

9. **Surface the result to the user.**
   - Print the final report path
     (`reports/<TEST_CASE_ID>-report.md`).
   - Print the overall status (`PASSED` / `FAILED` / `BLOCKED`).
   - If the chain stopped early (steps 2, 4, or 6), say clearly at which
     step and why, instead of only showing the final report.

## Rules for this orchestration

- Never skip an agent in the sequence.
- Never let one agent's failure be silently absorbed — surface it and
  stop rather than handing bad input to the next agent.
- Never run `test-writer-agent` or `test-runner-agent` when discovery is
  `blocking_issues`-non-empty.
- Never fabricate an artifact's existence or content to keep the pipeline
  moving — always check the filesystem for real output before advancing.
