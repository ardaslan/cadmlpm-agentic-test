---
id: CADM-LPM-2808
title: "RBAC: Verify 911AdminUser role Access Privileges"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- A `911admin_user` account already exists on Keycloak with the `911AdminRole` role assigned.

# Test Steps

1. Open the OpenSearch dashboard login page.
2. Log in as `911admin_user` using "Log in with single sign-on".
3. Verify the user can create dashboard(s).
4. Verify the user can change status between Active/Inactive on the Position Finder dashboard.
5. Verify the user can assign Known Location(s).
6. Verify the user can change Phase2 status on the Phase2 County dashboard.
7. Verify the user can access the Settings page.
8. Verify the user can schedule reports.
9. Verify the user can download generated reports.
10. Verify the user can download Translogs.
11. Verify the user can export any accessible row data.
12. Verify the user can access the following dashboards: Position Finder, KPI Drilldown, KPI Trending, KPI Distribution, Performance Monitoring, Ad hoc Accuracy Analysis, Accuracy Analysis, Reporting, Detailed Map, Phase2 County, BSA Finder, CDR.
13. Verify the user can see any LBS data on LBS dashboards.
14. Verify the user cannot access the OpenSearch Management pages.

# Criteria

- 911admin_user login (single sign-on)
- dashboard creation
- Position Finder Active/Inactive status
- Known Locations assignment
- Phase2 County status
- Settings page access
- report scheduling
- report/Translogs download
- row data export
- dashboard access list
- LBS dashboard data visibility
- OpenSearch Management pages access (denied)

# Expected Results

- 911admin_user can perform all the same actions as admin_user (create dashboards, change Position Finder status, assign Known Locations, change Phase2 status, access Settings, schedule/download reports, download Translogs, export row data, access all listed dashboards).
- 911admin_user can additionally see any LBS data on LBS dashboards.
- 911admin_user cannot access the OpenSearch Management pages.

# Acceptance Criteria

- [ ] 911admin_user can create dashboards, change Position Finder status, assign Known Locations, change Phase2 status, access Settings, schedule/download reports, download Translogs, and export row data.
- [ ] 911admin_user can access all listed dashboards.
- [ ] 911admin_user can see any LBS data on LBS dashboards.
- [ ] 911admin_user cannot access the OpenSearch Management pages.

# Known Ambiguities

- This test case requires logging in as a specific role-mapped account (`911admin_user` with the Keycloak `911AdminRole` role) via single sign-on, not the generic dashboard login. The frontmatter's `username_env`/`password_env` point at the generic `OPENSEARCH_USERNAME`/`OPENSEARCH_PASSWORD` credentials as a placeholder — these are almost certainly not the right credentials for a role-restricted RBAC check. Dedicated env vars (e.g. `OPENSEARCH_911ADMIN_USERNAME`/`OPENSEARCH_911ADMIN_PASSWORD`) need to be added to `.env.example` and set before discovery can actually log in as this role. Flag this to `discover-agent` and stop rather than guessing credentials.
- The source uses the label "911Role_user" once in the WHEN step ("logs into OpenSearch with 911Role_user credentials") while the GIVEN and title both say "911admin_user"/"911AdminUser" — likely the same account referred to inconsistently. Transcribed as `911admin_user` for consistency with the GIVEN/title.

# Notes

- This test verifies access/permissions, not filter behavior — assertions should check presence/absence of UI affordances (buttons, menu entries, page access, LBS data visibility) per the listed capabilities.
- Coordinate with the user/DevOps to provision the `911admin_user` Keycloak account and corresponding env vars before running discovery.
