---
id: CADM-LPM-2825
title: User can filter date with Reference Date component
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the BSA Finder dashboard.
- Custom Criteria is enabled.
- Raw data is visible.

# Test Steps

1. Open the BSA Finder dashboard.
2. Add the required Custom Criteria.
3. Enter valid filter values derived from existing data.
4. Apply the filters.

# Criteria

- TX Power
- Network Band
- Contains Repeater
- PRS Bandwidth
- Antenna Latitude Min / Max
- Antenna Longitude Min / Max
- Antenna Range Min / Max

# Expected Results

- Matching BSA cell records are displayed.
- Locations of the result records are displayed on the map.

# Acceptance Criteria

- [ ] Matching BSA cell records are displayed after applying the filters.
- [ ] Result locations are displayed on the map.

# Known Ambiguities

- The title mentions Reference Date, but the supplied steps do not contain a date value or date assertion.

# Notes

- Do not use random filter values.
