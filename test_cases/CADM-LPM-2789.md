---
id: CADM-LPM-2789
title: "Performance Monitoring: Verify Time filters and Location criteria filters"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the Performance Monitoring dashboard.

# Test Steps

1. Open the Performance Monitoring dashboard.
2. Select a time zone from the drop-down menu (see Criteria).
3. Verify the results correspond to the selected time zone.
4. Click the calendar icon and select an OpenSearch-capability date range from the Time filter.
5. Verify the tables and graphs correspond to the selected time range.
6. Check the Location Criteria search fields (see Criteria for full field list).
7. Verify the data in tables and graphs is filtered correctly with these fields.

# Criteria

- Time zone
  - Default
  - Universal Coordinated Time (UTC)
  - Pacific
  - Mountain
  - Central
  - Eastern
- Time filter (OpenSearch-capability date ranges)
- Location Criteria
  - User Identity (MSISDN, IMSI, IMEI)
  - Location Information (Latitude, Longitude, MLPAlt, MLPRadius, Morphology, ResultType)
  - Network Information (MLPPosMethod, LSPosMethod, VZWGeodeticPosSourceGroup, NetworkBand)
  - Error types (MLPError, Fix Plane)
  - Call Duration
  - Call Type

# Expected Results

- The results correspond to the selected time zone.
- The tables and graphs correspond to the selected time range.
- The data in tables and graphs is filtered correctly with the applied Location Criteria fields.

# Acceptance Criteria

- [ ] The results correspond to the selected time zone.
- [ ] The tables and graphs correspond to the selected time range.
- [ ] The data in tables and graphs is filtered correctly with the applied Location Criteria fields.

# Known Ambiguities

- The source does not specify whether every Location Criteria sub-field needs independent testing or one representative option per top-level group is sufficient.

# Notes

- Do not use random filter values. Derive real MSISDN/IMSI/IMEI and location field values from existing dashboard data.
