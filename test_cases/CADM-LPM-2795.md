---
id: CADM-LPM-2795
title: "Position Finder: Verify Time filters and Location criteria filters"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the Position Finder dashboard.

# Test Steps

1. Open the Position Finder dashboard.
2. Check the Time Zone drop-down menu options (see Criteria).
3. Select a time zone.
4. Verify the selected time zone is reflected in the table results, maps, and graphs.
5. Click the calendar icon and select an OpenSearch-capability date range from the Time filter.
6. Verify the tables, maps, and graphs correspond to the selected time range.
7. Check the Location Criteria search fields (see Criteria for full field list).
8. Verify the data in tables, maps, and graphs is filtered correctly with these fields.

# Criteria

- Time zone
  - Universal Coordinated Time (UTC)
  - Pacific
  - Mountain
  - Central
  - Eastern
  - Default
- Time filter (OpenSearch-capability date ranges)
- Location Criteria
  - User Identity (MSISDN, IMSI, IMEI)
  - Location Information (Latitude, Longitude, MLPAlt, MLPRadius, Morphology, ResultType)
  - Network Information (MLPPosMethod, LSPosMethod, VZWGeodeticPosSourceGroup, NetworkBand)
  - Error types (MLPError, Fix Plane)
  - Call Duration
  - Call Type

# Expected Results

- The Time Zone drop-down offers the listed time zones, and the selected time zone is reflected in table results, maps, and graphs.
- The tables, maps, and graphs correspond to the selected time range.
- The data in tables, maps, and graphs is filtered correctly with the applied Location Criteria fields.

# Acceptance Criteria

- [ ] The Time Zone drop-down offers the listed time zones, and the selected time zone is reflected in table results, maps, and graphs.
- [ ] The tables, maps, and graphs correspond to the selected time range.
- [ ] The data in tables, maps, and graphs is filtered correctly with the applied Location Criteria fields.

# Known Ambiguities

- The source does not specify whether every Location Criteria sub-field needs independent testing or one representative option per top-level group is sufficient.

# Notes

- Do not use random filter values. Derive real MSISDN/IMSI/IMEI and location field values from existing dashboard data.
