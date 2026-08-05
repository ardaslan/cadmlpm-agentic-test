---
id: CADM-LPM-2768
title: "AAD Time Period"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2768: AAD Time Period

## Summary
This test verifies that the Reports Cycles time filter on the Accuracy Analysis dashboard (AAD) displays commonly used report cycles and that selecting one correctly filters the map and statistics to the selected period.

## Preconditions
- The user is on the Accuracy Analysis dashboard.

## Steps
1. Click the time button on the Reports Cycles field.
   Expected: The commonly used report cycles are displayed.
2. Select any of the displayed report cycles.
   Expected: The map and statistics are reflected by the selected period.

## Acceptance Criteria
- [ ] Clicking the time button on the Reports Cycles field displays the commonly used report cycles.
- [ ] Selecting a report cycle updates the map and statistics to reflect the selected period.

## Dependencies
- None
