---
id: CADM-LPM-2800
title: "PSAP Finder: Search Criteria"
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
2. Select a Technology filter value (LTE, 5G, or CDMA).
3. Verify the field filters the tvw index's Technology field as selected.
4. Select a Time Criteria (reference date) value.
5. Verify only available reference dates of the index can be selected.
6. Apply an Area Criteria filter: FCC Compliance Area (State, County) or Decoded Market (MarketId).
7. Verify the field is displayed and filters correctly.
8. Enter a value in the FCC PSAP ID field.
9. Verify the field filters the "FCC_PSAPId" field of the index.
10. Enter a keyword in the PSAP Name field (wildcard text input).
11. Verify the entered keyword is searched against the PSAPName field of the tvw index.
12. Click the Export button.
13. Verify the results are exported as Excel and downloaded.
14. Click the selectable view dropdown of the result table.
15. Verify "All Columns" and "Subset of Columns" are selectable options.

# Criteria

- Technology (LTE, 5G, CDMA)
- Time criteria (available reference dates)
- Area Criteria
  - FCC Compliance Area (State, County)
  - Decoded Market (MarketId)
- FCC PSAP ID
- PSAP Name (wildcard text search)
- Export button
- Selectable view (All Columns, Subset of Columns)

# Expected Results

- Selecting a Technology value filters the tvw index's Technology field accordingly.
- The Time Criteria control only allows selecting available reference dates of the index.
- Area Criteria filters (FCC Compliance Area, Decoded Market) display and filter correctly.
- The FCC PSAP ID field filters the "FCC_PSAPId" field of the index.
- The PSAP Name field performs a wildcard search against the PSAPName field of the tvw index.
- Clicking Export downloads the results as an Excel file.
- The selectable view dropdown offers "All Columns" and "Subset of Columns".

# Acceptance Criteria

- [ ] Selecting a Technology value filters the tvw index's Technology field accordingly.
- [ ] The Time Criteria control only allows selecting available reference dates of the index.
- [ ] Area Criteria filters (FCC Compliance Area, Decoded Market) display and filter correctly.
- [ ] The FCC PSAP ID field filters the "FCC_PSAPId" field of the index.
- [ ] The PSAP Name field performs a wildcard search against the PSAPName field of the tvw index.
- [ ] Clicking Export downloads the results as an Excel file.
- [ ] The selectable view dropdown offers "All Columns" and "Subset of Columns".

# Known Ambiguities

- None beyond standard "any option" wording for filter values.

# Notes

- Do not use random filter values. Derive Technology, reference date, Area Criteria, FCC PSAP ID, and PSAP Name values from real dashboard/index data.
- If Export downloads a file, verify the file exists and is not empty.
