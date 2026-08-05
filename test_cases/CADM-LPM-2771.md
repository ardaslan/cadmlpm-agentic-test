---
id: CADM-LPM-2771
title: "Adhoc AA: Verify filters"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2771: Adhoc AA: Verify filters

## Summary
This test verifies the Search Criteria filters, reset filters function, and CDF error graphs/percentiles on the Adhoc Accuracy Analysis dashboard. Note: the source test case ends with a final WHEN step ("the user selects any option(s) from the Search Criteria fields") that has no matching THEN/expected result; this is transcribed as written rather than resolved.

## Preconditions
- The user is on the Adhoc Accuracy Analysis dashboard.

## Steps
1. Apply the following Search Criteria filter fields: Test Location, IMSI, MSISDN, Horz Error, Vert Error.
   Expected: The result table and graphs are reflected by the filtered value(s).
2. Click the "reset filters" button.
   Expected: The applied filters are cleared.
3. Check the error graphs and percentiles: verify the CDF Hor Error - CDF Ver Error graphs and verify a specific percentile of the CDF graphs.
   Expected: The CDF Hor Error - CDF Ver Error graphs and the specific percentile of the CDF graphs are verified.
4. Select any option(s) from the Search Criteria fields.
   Expected: Not specified in the source test case — the test case ends with this WHEN step and no corresponding THEN/expected result. Transcribed as printed.

## Acceptance Criteria
- [ ] The result table and graphs reflect the filtered value(s) when Test Location, IMSI, MSISDN, Horz Error, and Vert Error filters are applied.
- [ ] Clicking "reset filters" clears all applied filters.
- [ ] CDF Hor Error and CDF Ver Error graphs and their specific percentiles can be verified.

## Dependencies
- None
