---
id: CADM-LPM-2797
title: "Position Finder LBS:: Verify search criteria filters"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2797: Position Finder LBS:: Verify search criteria filters

## Summary
This test verifies the Technology and Area Criteria search filters on the Position Finder-LBS dashboard. Note: the source test case repeats the THEN clause "the user verifies that all tables, maps, and graphs are updated with the filtered value" twice in immediate succession after the Technology step, with no intervening action between them; transcribed as a single step rather than invented as two distinct actions.

## Preconditions
- The user is on the Position Finder-LBS dashboard.

## Steps
1. Select options for the "Technology" search field.
   Expected: The user verifies that all tables, maps, and graphs are updated with the filtered value. (Note: this THEN clause is printed twice in a row in the source with no intervening action; both instances are captured by this single step.)
2. Apply the following "Area Criteria" filters: FCC Compliance Area (State, County); Network Area (MCC, MNC, TAC, Cell Id, Hex Cell Id); Decoded Market (Market Id, Cell Id, Sector Id); KPI Region; BSA Region.
   Expected: The user verifies that all tables, maps, and graphs are updated with the filtered value.

## Acceptance Criteria
- [ ] Applying a Technology filter updates all tables, maps, and graphs with the filtered value.
- [ ] Applying any Area Criteria filter updates all tables, maps, and graphs with the filtered value.

## Dependencies
- None
