---
id: CADM-LPM-2788
title: "Performance Monitoring:: Verify search criteria filters"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2788: Performance Monitoring:: Verify search criteria filters

## Summary
This test verifies the Technology, Scope, and Area Criteria search filters on the Performance Monitoring dashboard.

## Preconditions
- The user is on the Performance Monitoring dashboard.

## Steps
1. Select options for the "Technology" search field.
   Expected: All tables and graphs are updated with the filtered value.
2. Select the following options for the "Scope" search criteria: E911 Verizon, E911 LRA, Specific LRA.
   Expected: All tables and graphs are updated with the filtered value.
3. Apply the following "Area Criteria" filters: FCC Compliance Area (State, County, Cellular Market Area (Top 50 CMAs, Top 25 CMAs, Specific CMA), Monitoring Region); Network Area (MCC, MNC, TAC, Cell Id, Hex Cell Id); Decoded Market (Market Id, Cell Id, Sector Id); KPI Region; BSA Region.
   Expected: All tables and graphs are updated with the filtered value.

## Acceptance Criteria
- [ ] Applying a Technology filter updates all tables and graphs.
- [ ] Applying a Scope filter (E911 Verizon, E911 LRA, Specific LRA) updates all tables and graphs.
- [ ] Applying any Area Criteria filter updates all tables and graphs.

## Dependencies
- None
