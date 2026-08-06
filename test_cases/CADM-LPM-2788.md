---
id: CADM-LPM-2788
title: "Performance Monitoring: Verify search criteria filters"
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
2. Select an option for the Technology search field.
3. Verify all tables and graphs update with the filtered value.
4. Select an option for the Scope search criteria (E911 Verizon, E911 LRA, Specific LRA).
5. Verify all tables and graphs update with the filtered value.
6. Apply an Area Criteria filter (see Criteria for nested field list).
7. Verify all tables and graphs update with the filtered value.

# Criteria

- Technology
- Scope
  - E911 Verizon
  - E911 LRA
  - Specific LRA
- Area Criteria
  - FCC Compliance Area (State, County, Cellular Market Area (Top 50 CMAs, Top 25 CMAs, Specific CMA), Monitoring Region)
  - Network Area (MCC, MNC, TAC, Cell Id, Hex Cell Id)
  - Decoded Market (Market id, Cell Id, Sector Id)
  - KPI Region
  - BSA Region

# Expected Results

- Selecting a Technology option updates all tables and graphs with the filtered value.
- Selecting a Scope option updates all tables and graphs with the filtered value.
- Applying an Area Criteria filter updates all tables and graphs with the filtered value.

# Acceptance Criteria

- [ ] Selecting a Technology option updates all tables and graphs with the filtered value.
- [ ] Selecting a Scope option updates all tables and graphs with the filtered value.
- [ ] Applying an Area Criteria filter updates all tables and graphs with the filtered value.

# Known Ambiguities

- The source does not specify whether every Area Criteria sub-field needs independent testing or one representative option per top-level group is sufficient.

# Notes

- Do not use random filter values. Derive Technology, Scope, and Area Criteria values from real dashboard data.
