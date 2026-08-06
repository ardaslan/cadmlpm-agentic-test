---
id: CADM-LPM-2801
title: "PSAP finder:: Area Criteria - Export - Selectable View"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the PSAP Finder dashboard.

# Test Steps

1. Open the PSAP Finder dashboard.
2. Check the Area Criteria options: "All" (no area filter, covers all combinations).
3. Verify the "All" option applies no area filter and covers all combinations.
4. Select the FCC Compliance Area option and choose a State (dropdown) and County (dropdown).
5. Verify the field is displayed and filters correctly.
6. Select the Decoded Market option and enter a Market Id (text field).
7. Verify the field is displayed and filters correctly.
8. Click the Export button.
9. Verify the results are exported as Excel and downloaded.
10. Click the selectable view dropdown of the result table.
11. Verify "All Columns" and "Subset of Columns" are selectable options.

# Criteria

- Area Criteria
  - All (no area filter)
  - FCC Compliance Area (State dropdown, County dropdown)
  - Decoded Market (Market Id text field)
- Export button
- Selectable view (All Columns, Subset of Columns)

# Expected Results

- The "All" area option applies no filter and covers all combinations.
- The FCC Compliance Area State/County filter displays and works correctly.
- The Decoded Market Market Id filter displays and works correctly.
- Clicking Export downloads the results as an Excel file.
- The selectable view dropdown offers "All Columns" and "Subset of Columns".

# Acceptance Criteria

- [ ] The "All" area option applies no filter and covers all combinations.
- [ ] The FCC Compliance Area State/County filter displays and works correctly.
- [ ] The Decoded Market Market Id filter displays and works correctly.
- [ ] Clicking Export downloads the results as an Excel file.
- [ ] The selectable view dropdown offers "All Columns" and "Subset of Columns".

# Known Ambiguities

- The source's lettered list of area options jumps from "b. FCC Compliance Area" directly to "d. Decoded Market" — item "c." is missing/lost from the source document, and formatting artifacts (stray underscores) suggest a copy-paste or export issue. It is unclear whether a third area option existed between FCC Compliance Area and Decoded Market. Transcribed with only the two area options ("All" and the two named ones) that are actually legible in the source.

# Notes

- Do not use random filter values. Derive State/County and Market Id values from real dashboard data.
- If Export downloads a file, verify the file exists and is not empty.
