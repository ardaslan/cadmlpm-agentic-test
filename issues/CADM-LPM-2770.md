---
id: CADM-LPM-2770
title: "AAD State – County -Detailed Analysis"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2770: AAD State – County -Detailed Analysis

## Summary
This test verifies the drill-down navigation on the Accuracy Analysis dashboard: from the All States map view, into a selected state, into a selected county, and finally into the Detailed Analysis window with its Main, Device Breakdown, and Vendor tabs.

## Preconditions
- The user is on the Accuracy Analysis dashboard.

## Steps
1. Select an individual state from the map.
   Expected: The All States table is replaced with a statistics table for the selected state, and the map zooms in to the selected state showing colored counties and county boundaries.
2. Select an individual county from the map.
   Expected: The state table is replaced with a statistics table for the selected county, the map zooms into the selected county with call points, and the Detailed Analysis button is present for the selected county.
3. Click the Detailed Analysis button.
   Expected: A new window opens with data for the selected county.
4. Click on each of the following tabs of detailed analysis: Main, Device Breakdown, Vendor.
   Expected: Each tab's contents are displayed and work as expected.

## Acceptance Criteria
- [ ] Selecting a state replaces the All States table with a state statistics table and zooms the map to that state with colored counties and boundaries.
- [ ] Selecting a county replaces the state table with a county statistics table, zooms the map with call points, and shows the Detailed Analysis button.
- [ ] Clicking Detailed Analysis opens a new window with data for the selected county.
- [ ] The Main, Device Breakdown, and Vendor tabs each display and work as expected.

## Dependencies
- None
