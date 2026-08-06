---
id: CADM-LPM-2770
title: AAD State - County - Detailed Analysis
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the Accuracy Analysis (AAD) dashboard.

# Test Steps

1. Open the Accuracy Analysis dashboard.
2. Select an individual state from the map.
3. Verify the All States table is replaced with a statistics table for the selected state.
4. Verify the map zooms in to the selected state with colored counties and county boundaries.
5. Select an individual county from the map.
6. Verify the state table is replaced with a statistics table for the selected county.
7. Verify the map zooms into the selected county with call points.
8. Verify the Detailed Analysis button is available for the selected county.
9. Click the Detailed Analysis button.
10. Verify a new window opens with data for the selected county.
11. Click the Main tab and verify its contents.
12. Click the Device Breakdown tab and verify its contents.
13. Click the Vendor tab and verify its contents.

# Criteria

- State selection (map)
- County selection (map)
- Detailed Analysis button
- Main tab
- Device Breakdown tab
- Vendor tab

# Expected Results

- Selecting a state replaces the All States table with a statistics table for the selected state and zooms the map with colored counties/boundaries.
- Selecting a county replaces the state table with a statistics table for the selected county and zooms the map with call points.
- The Detailed Analysis button is available for the selected county.
- Clicking Detailed Analysis opens a new window with data for the selected county.
- The Main, Device Breakdown, and Vendor tabs each display correct, working content.

# Acceptance Criteria

- [ ] Selecting a state replaces the All States table with a statistics table and zooms the map with colored counties/boundaries.
- [ ] Selecting a county replaces the state table with a statistics table and zooms the map with call points.
- [ ] The Detailed Analysis button is available for the selected county.
- [ ] Clicking Detailed Analysis opens a new window with data for the selected county.
- [ ] The Main, Device Breakdown, and Vendor tabs each display correct, working content.

# Known Ambiguities

- "Tab contents should be displayed and work as expected" does not define what "as expected" means per tab; discovery must record actual tab content to make this concretely assertable.

# Notes

- Do not use random state/county values. Derive them from real data present on the map.
