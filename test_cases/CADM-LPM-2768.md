---
id: CADM-LPM-2768
title: AAD Time Period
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
2. Click the time button on the Reports Cycles field.
3. Verify the commonly used report cycles are displayed.
4. Select one of the displayed report cycles.
5. Verify the map and statistics reflect the selected period.

# Criteria

- Reports Cycles field (time button)

# Expected Results

- Clicking the time button on Reports Cycles displays commonly used report cycles.
- The map and statistics reflect the selected report cycle period.

# Acceptance Criteria

- [ ] Clicking the time button on Reports Cycles displays commonly used report cycles.
- [ ] The map and statistics reflect the selected report cycle period.

# Known Ambiguities

- "Commonly used report cycles" is not defined with concrete values in the source; discovery must record the actual options shown.

# Notes

- Do not use random filter values. Derive Reports Cycles options from what is actually displayed on the dashboard.
