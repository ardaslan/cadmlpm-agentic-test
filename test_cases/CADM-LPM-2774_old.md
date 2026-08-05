---
id: CADM-LPM-2774_OLD
title: BSA Finder - Filtering by Map - Custom Criteria
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the BSA Finder dashboard.
- The Custom Criteria filters area is available.
- Result table and map are visible.

# Test Steps

1. Open the BSA Finder dashboard.
2. Open the Custom Criteria filters area.
3. Select one or more supported Custom Criteria options.
4. Enter valid filter values derived from existing data.
5. Apply the selected filters.
6. Verify the result table and map.
7. Select a specific state or county on the map.
8. Verify the result table after the map selection.
9. Click the **Reset Filters** button.

# Criteria

- Antenna Latitude
- Antenna Longitude
- Antenna Range
- TX Power
- Network Band
- Contains Repeater
- PRS Bandwidth

# Expected Results

- The result table reflects the selected Custom Criteria filter values.
- The map reflects the selected Custom Criteria filter values.
- After selecting a state or county on the map, the result table contains only data matching the selected state or county.
- Clicking **Reset Filters** clears all applied filters.

# Known Ambiguities

- The source test case does not define exact filter values.
- The source test case does not specify which state or county must be selected.
- The expected map behavior after reset is not explicitly stated.

# Notes

- Do not use random filter values.
- Derive filter values, state, and county selections from data currently available in the dashboard.
- Verify table and map consistency after each filter operation.
