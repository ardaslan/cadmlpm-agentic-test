---
id: CADM-LPM-2800
title: "PSAP Finder:: Search Criteria"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2800: PSAP Finder:: Search Criteria

## Summary
This test verifies the Technology, Time, Area, FCC PSAP ID, and PSAP Name search criteria on the PSAP Finder dashboard, plus the Export and selectable view functions.

## Preconditions
- The user is on the PSAP Finder Dashboard.

## Steps
1. Check the search criteria options.
   Expected: The following search criteria are supported: (a) Technology - the user can filter the technology field of the tvw index as "LTE", "5G", and "CDMA"; (b) Time criteria - the user can only select available reference dates of the index; (c) Area criteria - FCC Compliance Area -> State -> county, Decoded Market -> MarketId (number) field; (d) FCC PSAP ID - the user can filter the "FCC_PSAPId" field of the index; (e) PSAP Name - a wildcard text input where the keywords entered by the user are searched for in the PSAPName field of the tvw index. All fields are displayed and work correctly.
2. Click the Export button.
   Expected: The results are exported as Excel and downloaded.
3. Click the selectable view dropdown of the result table.
   Expected: The following options are selectable: All Columns, Subset of Columns.

## Acceptance Criteria
- [ ] The Technology filter supports LTE, 5G, and CDMA.
- [ ] The Time criteria filter only allows selecting available reference dates of the index.
- [ ] The Area criteria filter supports FCC Compliance Area (State -> county) and Decoded Market (MarketId).
- [ ] The FCC PSAP ID filter filters on the "FCC_PSAPId" field.
- [ ] The PSAP Name filter performs a wildcard search on the PSAPName field.
- [ ] Export downloads the results as Excel.
- [ ] The selectable view offers All Columns and Subset of Columns.

## Dependencies
- None
