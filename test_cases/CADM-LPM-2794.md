---
id: CADM-LPM-2794
title: "Position Finder: Verify search criteria filters"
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
2. Select an option for the Technology search field.
3. Verify all tables, maps, and graphs update with the filtered value.
4. Select an option for the Scope search criteria (E911 Verizon, E911 LRA, Specific LRA).
5. Verify all tables, maps, and graphs update with the filtered value.
6. Apply an Area Criteria filter (see Criteria for nested field list).
7. Verify all tables, maps, and graphs update with the filtered value.

# Criteria

- Technology
- Scope
  - E911 Verizon
  - E911 LRA
  - Specific LRA
- Area Criteria
  - FCC Compliance Area (State, County, Cellular Market Area (Top 50 CMAs, Top 25 CMAs, Specific CMA), Monitoring Region)
  - Network Area (TAC, Cell Id, Decoded Market (Market id, Cell Id))
  - KPI Region
  - BSA Region

# Expected Results

- Selecting a Technology option updates all tables, maps, and graphs with the filtered value.
- Selecting a Scope option updates all tables, maps, and graphs with the filtered value.
- Applying an Area Criteria filter updates all tables, maps, and graphs with the filtered value.

# Acceptance Criteria

- [ ] Selecting a Technology option updates all tables, maps, and graphs with the filtered value.
- [ ] Selecting a Scope option updates all tables, maps, and graphs with the filtered value.
- [ ] Applying an Area Criteria filter updates all tables, maps, and graphs with the filtered value.

# Known Ambiguities

- The source's Network Area bullet nesting is inconsistent (TAC and Cell Id appear as siblings while Decoded Market appears as a nested sub-item under the same bullet) — transcribed as printed; discovery should confirm the real field grouping in the live UI.

# Notes

- Do not use random filter values. Derive Technology, Scope, and Area Criteria values from real dashboard data.
