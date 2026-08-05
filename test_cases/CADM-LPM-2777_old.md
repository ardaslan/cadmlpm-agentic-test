---
id: CADM-LPM-2777_OLD
title: Detailed Map - Verify Time Filter and Call Filter in Detailed Map View
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the Detailed Map View Dashboard after navigating from another dashboard.
- Map data and call filters are available.
- Reference Date data is available.

# Test Steps

1. Open a dashboard that can navigate to the Detailed Map View Dashboard.
2. Navigate to the Detailed Map View Dashboard.
3. Open the call filters.
4. Select and unselect each supported call filter option.
5. Verify the map after each filter change.
6. Click the **Reference Date** control.
7. Verify that a calendar opens.
8. Inspect the available dates in the calendar.
9. Verify that dates containing BSA data are selectable.

# Criteria

- HorzError > 50m
- Cell Points
- Horizontal Error Distances
- Reference Date

# Expected Results

- Each call filter option can be selected and unselected.
- Map data reflects the currently selected call filter options.
- Clicking **Reference Date** opens a calendar.
- Calendar dates containing BSA data are selectable.

# Known Ambiguities

- The source test case does not define the expected map state for each individual call filter.
- It does not specify whether multiple call filters must be tested together.
- It does not state how dates with no BSA data should appear or behave.
- The expected dashboard behavior after selecting a Reference Date is not explicitly provided.

# Notes

- Validate each call filter independently before testing combinations.
- Use dates derived from existing BSA data.
- Record which calendar dates are enabled and disabled during discovery.
