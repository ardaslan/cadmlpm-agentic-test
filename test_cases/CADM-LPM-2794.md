---
id: CADM-LPM-2794
title: "Position Finder:: Verify search criteria filters"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2794: Position Finder:: Verify search criteria filters

## Summary
This test verifies the Technology, Scope, and Area Criteria search filters on the Position Finder dashboard.

## Preconditions
- The user is on the Position Finder dashboard.

## Steps
1. Select options for the "Technology" search field.
   Expected: All tables, maps, and graphs are updated with the filtered value.
2. Select the following options for "Scope" under Search Criteria: E911 Verizon, E911 LRA, Specific LRA.
   Expected: All tables, maps, and graphs are updated with the filtered value.
3. Apply the following "Area Criteria" filters: FCC Compliance Area (State, County, Cellular Market Area (Top 50 CMAs, Top 25 CMAs, Specific CMA), Monitoring Region); Network Area (TAC, Cell Id); Decoded Market (Market Id, Cell Id); KPI Region; BSA Region.
   Expected: All tables, maps, and graphs are updated with the filtered value.

## Acceptance Criteria
- [ ] Applying a Technology filter updates all tables, maps, and graphs.
- [ ] Applying a Scope filter (E911 Verizon, E911 LRA, Specific LRA) updates all tables, maps, and graphs.
- [ ] Applying any Area Criteria filter updates all tables, maps, and graphs.

## Dependencies
- None
