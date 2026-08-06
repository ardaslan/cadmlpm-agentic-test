---
id: CADM-LPM-2783
title: "KPI Drilldown: Verify Location Criteria filters in KPI Drilldown"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the KPI Drilldown dashboard.

# Test Steps

1. Open the KPI Drilldown dashboard.
2. Apply the User Identity location criteria (MSISDN, IMSI, IMEI).
3. Apply the Location Information location criteria (see Criteria for full field list).
4. Apply the Network Information location criteria (MLPPosMethod, LSPosMethod, VZWGeodeticPosSourceGroup, NetworkBand, Dispatchable Location Type).
5. Apply the Error types location criteria (MLPError, Fix Plane).
6. Apply the Call Duration criteria.
7. Apply the Call Type criteria.
8. Verify the data is filtered correctly with these fields.
9. Click the "reset filters" button.
10. Verify the applied filters are cleared.

# Criteria

- User Identity
  - MSISDN
  - IMSI
  - IMEI
- Location Information
  - MLPLat
  - MLPLon
  - MLPAlt
  - PtUncertainty
  - Morphology
  - ResultType
  - Server CNF Identifier
  - Altitude Uncertainty
  - Cell Type
  - Fix Type
  - HorzError
  - Location Duration
  - BestXY
  - BestZ
- Network Information
  - MLPPosMethod
  - LSPosMethod
  - VZWGeodeticPosSourceGroup
  - NetworkBand
  - Dispatchable Location Type
- Error types
  - MLPError
  - Fix Plane
- Call Duration
- Call Type
- reset filters

# Expected Results

- The data is filtered correctly using the applied location criteria fields.
- Clicking "reset filters" clears the applied filters.

# Acceptance Criteria

- [ ] The data is filtered correctly using the applied location criteria fields.
- [ ] Clicking "reset filters" clears the applied filters.

# Known Ambiguities

- The source does not state whether each nested field must be tested independently or whether one representative value per top-level group is sufficient.

# Notes

- Do not use random filter values. Derive real MSISDN/IMSI/IMEI and location field values from existing dashboard data.
