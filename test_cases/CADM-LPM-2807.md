---
id: CADM-LPM-2807
title: "RBAC: Verify Admin Role Access Privileges"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- An `admin_user` account already exists on Keycloak with the `admin` role assigned.

# Test Steps

1. Open the OpenSearch dashboard login page.
2. Log in as `admin_user` using "Log in with single sign-on".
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
13. Verify the user can access the OpenSearch Management pages.

# Criteria

- admin_user login (single sign-on)
- dashboard creation
- Position Finder Active/Inactive status
- Known Locations assignment
- Phase2 County status
- Settings page access
- report scheduling
- report/Translogs download
- row data export
- dashboard access list
- OpenSearch Management pages access

# Expected Results

- admin_user can create dashboards.
- admin_user can change Active/Inactive status on Position Finder.
- admin_user can assign Known Locations.
- admin_user can change Phase2 status on Phase2 County dashboard.
- admin_user can access the Settings page.
- admin_user can schedule and download reports, and download Translogs.
- admin_user can export any accessible row data.
- admin_user can access all listed dashboards.
- admin_user can access the OpenSearch Management pages.

# Acceptance Criteria

- [ ] admin_user can create dashboards.
- [ ] admin_user can change Active/Inactive status on Position Finder.
- [ ] admin_user can assign Known Locations.
- [ ] admin_user can change Phase2 status on Phase2 County dashboard.
- [ ] admin_user can access the Settings page.
- [ ] admin_user can schedule and download reports, and download Translogs.
- [ ] admin_user can export any accessible row data.
- [ ] admin_user can access all listed dashboards.
- [ ] admin_user can access the OpenSearch Management pages.

# Known Ambiguities

- This test case requires logging in as a specific role-mapped account (`admin_user` with the Keycloak `admin` role) via single sign-on, not the generic dashboard login. The frontmatter's `username_env`/`password_env` point at the generic `OPENSEARCH_USERNAME`/`OPENSEARCH_PASSWORD` credentials as a placeholder — these are almost certainly not the right credentials for a role-restricted RBAC check. Dedicated env vars (e.g. `OPENSEARCH_ADMIN_USERNAME`/`OPENSEARCH_ADMIN_PASSWORD`) need to be added to `.env.example` and set before discovery can actually log in as this role. Flag this to `discover-agent` and stop rather than guessing credentials.

# Notes

- This test verifies access/permissions, not filter behavior — assertions should check presence/absence of UI affordances (buttons, menu entries, page access) per the listed capabilities, not filter output.
- Coordinate with the user/DevOps to provision the `admin_user` Keycloak account and corresponding env vars before running discovery.
