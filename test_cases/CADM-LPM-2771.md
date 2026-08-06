---
id: CADM-LPM-2771
title: "Adhoc AA: Verify filters"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the Adhoc Accuracy Analysis dashboard.

# Test Steps

1. Open the Adhoc Accuracy Analysis dashboard.
2. Apply the Search Criteria filters: Test Location, IMSI, MSISDN, Horz Error, Vert Error.
3. Verify the result table and graphs reflect the applied filter values.
4. Click the "reset filters" button.
5. Verify the applied filters are cleared.
6. Check the CDF Hor Error and CDF Ver Error graphs and percentiles.
7. Verify a specific percentile of the CDF graphs.
8. Select option(s) from the Search Criteria fields.

# Criteria

- Test Location
- IMSI
- MSISDN
- Horz Error
- Vert Error
- reset filters
- CDF Hor Error graph
- CDF Ver Error graph

# Expected Results

- The result table and graphs reflect the applied Search Criteria filter values.
- Clicking "reset filters" clears the applied filters.
- CDF Hor Error and CDF Ver Error graphs and percentiles display correctly.

# Acceptance Criteria

- [ ] The result table and graphs reflect the applied Search Criteria filter values.
- [ ] Clicking "reset filters" clears the applied filters.
- [ ] CDF Hor Error and CDF Ver Error graphs and percentiles display correctly.

# Known Ambiguities

- The source test case's final step ("the user selects any option(s) from the Search Criteria fields") has no matching expected result — it is cut off in the source document. Transcribed as-is; no expected result can be derived for step 8.

# Notes

- Do not use random filter values. Derive Test Location, IMSI, MSISDN, Horz Error, and Vert Error values from real data present in the dashboard.
