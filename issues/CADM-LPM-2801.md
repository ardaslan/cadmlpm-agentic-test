---
id: CADM-LPM-2801
title: "PSAP finder:: Area Criteria - Export - Selectable View"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2801: PSAP finder:: Area Criteria - Export - Selectable View

## Summary
This test verifies the Area Criteria search options (All, FCC Compliance Area, Decoded Market), the Export function, and the selectable view on the PSAP Finder dashboard. Note: the source test case's lettered list of area search options skips from "b." directly to "d." (no "c." item is printed); transcribed as written.

## Preconditions
- The user is on the PSAP Finder Dashboard.

## Steps
1. Check the area criteria options.
   Expected: The system provides the following area search options: (a) All – no area filter (Select: Cover all combinations); (b) FCC Compliance Area – i. State (state-dropdown) and county (PSAPCounty-dropdown); (d) Decoded Market – Filter on market id (MarketId-Text). Note: the source lettering skips "c." as printed.
2. Click the Export button.
   Expected: The results are exported as Excel and downloaded.
3. Click the selectable view dropdown of the result table.
   Expected: The following options are selectable: All Columns, Subset of Columns.

## Acceptance Criteria
- [ ] The Area Criteria options "All", "FCC Compliance Area" (State and county), and "Decoded Market" (market id) are all available and work correctly.
- [ ] Export downloads the results as Excel.
- [ ] The selectable view offers All Columns and Subset of Columns.

## Dependencies
- None
