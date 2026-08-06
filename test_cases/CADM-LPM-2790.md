---
id: CADM-LPM-2790
title: "Performance Monitoring LBS: Verify search criteria filters"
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
2. Select an option for the Technology search field.
3. Verify all tables and graphs update with the filtered value.
4. Apply an Area Criteria filter (see Criteria for nested field list).
5. Verify all tables and graphs update with the filtered value.

# Criteria

- Technology
- Area Criteria
  - FCC Compliance Area (State, County)
  - Network Area (MCC, MNC, TAC, Cell Id, Hex Cell Id)
  - Decoded Market (Market Id, Cell Id, Sector Id)
  - KPI Region
  - BSA Region

# Expected Results

- Selecting a Technology option updates all tables and graphs with the filtered value.
- Applying an Area Criteria filter updates all tables and graphs with the filtered value.

# Acceptance Criteria

- [ ] Selecting a Technology option updates all tables and graphs with the filtered value.
- [ ] Applying an Area Criteria filter updates all tables and graphs with the filtered value.

# Known Ambiguities

- The source repeats the same THEN line ("the user verifies that all tables and graphs are updated with the filtered value") twice, back-to-back, immediately after the Technology step and before the Area Criteria step is even introduced — likely a copy-paste duplication in the source document. Transcribed by keeping the assertion once for the Technology step and once for the Area Criteria step, rather than duplicating it.
- The source does not specify whether every Area Criteria sub-field needs independent testing or one representative option per top-level group is sufficient.

# Notes

- Do not use random filter values. Derive Technology and Area Criteria values from real dashboard data.
