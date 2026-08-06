---
id: CADM-LPM-2791
title: "Performance Monitoring LBS: Verify Time filters and Location criteria filters"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the Performance Monitoring - LBS dashboard.

# Test Steps

1. Open the Performance Monitoring - LBS dashboard.
2. Click the calendar icon and select an OpenSearch-capability date range from the Time filter.
3. Verify the tables and graphs correspond to the selected time range.
4. Check the Location Criteria search fields (see Criteria for full field list).
5. Verify the data in tables and graphs is filtered correctly with these fields.

# Criteria

- Time filter (OpenSearch-capability date ranges)
- Location Criteria
  - User Identity (MSISDN, IMSI, IMEI)
  - Location Information (LSLat, LSLon, LSAlt, PtUncertainty, Server CNF Identifier, Altitude Uncertainty, Cell Type, Fix Type, Location Duration)
  - Network Information (MLPPosMethod, LSPosMethod, NetworkBand)
  - Error types (MLPError)

# Expected Results

- The tables and graphs correspond to the selected time range.
- The data in tables and graphs is filtered correctly with the applied Location Criteria fields.

# Acceptance Criteria

- [ ] The tables and graphs correspond to the selected time range.
- [ ] The data in tables and graphs is filtered correctly with the applied Location Criteria fields.

# Known Ambiguities

- The source does not specify whether every Location Criteria sub-field needs independent testing or one representative option per top-level group is sufficient.

# Notes

- Do not use random filter values. Derive real MSISDN/IMSI/IMEI and location field values from existing dashboard data.
