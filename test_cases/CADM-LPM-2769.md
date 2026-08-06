---
id: CADM-LPM-2769
title: AAD Scope - Reports - Test Area / Generate Report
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
2. Select an option from the Scope filter.
3. Select an option from the Reports field (related to the selected Scope option).
4. Select an option from the Test Area field.
5. Click the Generate button.
6. Verify the related report is generated.
7. Verify the report data matches the filtered statistics.

# Criteria

- Scope
- Reports
- Test Area

# Expected Results

- Selecting a Scope option displays selectable Scope options.
- Selecting Reports displays options related to the selected Scope.
- Selecting Test Area displays selectable options.
- Clicking Generate produces the related report.
- The generated report's data matches the filtered statistics.

# Acceptance Criteria

- [ ] Selecting a Scope option displays selectable Scope options.
- [ ] Selecting Reports displays options related to the selected Scope.
- [ ] Selecting Test Area displays selectable options.
- [ ] Clicking Generate produces the related report.
- [ ] The generated report's data matches the filtered statistics.

# Known Ambiguities

- The source describes fields only as "any option"; discovery must record real Scope/Reports/Test Area option values.

# Notes

- Do not use random filter values. Derive Scope, Reports, and Test Area values from the live dashboard.
