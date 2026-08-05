---
id: CADM-LPM-2776_OLD
title: Detailed Map - Verify Map and Details in Detailed Map View Dashboard
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User can access the Detailed Map View Dashboard from a supported source dashboard.
- Map data is available.

# Test Steps

1. Open one of the supported source dashboards.
2. Navigate to the Detailed Map View Dashboard.
3. Verify that the map is displayed.
4. Verify that states or counties are visible.
5. Verify that state or county boundaries are displayed.
6. Zoom in on the map.
7. Verify that the map zoom level increases and map details remain usable.
8. Zoom out on the map.
9. Verify that the map zoom level decreases and map details remain usable.

# Navigation Sources

- Position Finder
- Accuracy Analysis - Detailed Analysis
- Ad hoc Accuracy Analysis

# Expected Results

- The Detailed Map View Dashboard opens successfully from the selected source dashboard.
- States or counties are visible on the map.
- State or county boundaries are displayed accurately.
- Zoom in works as expected.
- Zoom out works as expected.

# Known Ambiguities

- The source test case does not specify whether navigation from all three source dashboards is mandatory or whether any one source is sufficient.
- "Boundaries are accurate" does not define a reference dataset or exact validation method.
- No minimum or maximum zoom level is specified.
- The title mentions "Map and Details," but no separate details panel assertions are supplied.

# Notes

- Prefer validating navigation from each listed source dashboard when all are available.
- Use deterministic visual or DOM-based checks for map boundaries and zoom state where possible.
- Do not rely only on screenshots for pass/fail if map layer metadata or DOM attributes are available.
