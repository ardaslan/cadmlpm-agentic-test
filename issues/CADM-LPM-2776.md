---
id: CADM-LPM-2776
title: "Detailed Map:: Verify that Map and Details in Detailed Map View Dashboard"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2776: Detailed Map:: Verify that Map and Details in Detailed Map View Dashboard

## Summary
This test verifies that the map on the Detailed Map View Dashboard shows accurate state/county boundaries and supports zoom in/out, regardless of which upstream dashboard (Position Finder, Accuracy Analysis Detailed analysis, or Ad hoc Accuracy Analysis) the user navigated from.

## Preconditions
- The user is on the Detailed Map View dashboard, having navigated there from one of: Position Finder, Accuracy Analysis (Detailed analysis), or Ad hoc Accuracy Analysis.

## Steps
1. Verify the map's states/counties and state/county boundaries.
   Expected: States/counties and state/county boundaries are visible and accurate.
2. Verify zoom in/out on the map.
   Expected: Zoom in/out works as expected.

## Acceptance Criteria
- [ ] State/county boundaries are visible and accurate on the Detailed Map View regardless of the originating dashboard.
- [ ] Zoom in/out on the map works as expected.

## Dependencies
- None
