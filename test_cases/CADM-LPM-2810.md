---
id: CADM-LPM-2810
title: "RBAC: Test Case CADM-LPM-2006: Verify 911Role Access Privileges"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- A `911_user` account already exists on Keycloak with the `911Role` role assigned.

# Test Steps

1. Open the OpenSearch dashboard login page.
2. Log in as `911_user` using "Log in with single sign-on".
3. Verify the user can download Translogs in Position Finder.
4. Verify the user can export any accessible row data.
5. Verify the user can access the following dashboards: Position Finder, KPI Drilldown, KPI Trending, KPI Distribution, Performance Monitoring, Detailed Map, Phase2 County, BSA Finder, CDR.
6. Verify the user cannot create dashboard(s).
7. Verify the user cannot access the Settings page.
8. Verify the user cannot download generated reports.
9. Verify the user cannot access the OpenSearch Management pages.
10. Verify the user cannot change status between Active/Inactive on the Position Finder dashboard.
11. Verify the user cannot change Phase2 status on the Phase2 County dashboard.
12. Verify the user cannot access the following dashboards: AAD, AdhocAD, Reporting Dashboard.

# Criteria

- 911_user login (single sign-on)
- Translogs download (Position Finder)
- row data export
- dashboard access list (allowed)
- dashboard creation (denied)
- Settings page access (denied)
- report download (denied)
- OpenSearch Management pages access (denied)
- Position Finder Active/Inactive status (denied)
- Phase2 County status (denied)
- dashboard access list (denied): AAD, AdhocAD, Reporting Dashboard

# Expected Results

- 911_user can download Translogs in Position Finder.
- 911_user can export any accessible row data.
- 911_user can access the allowed dashboard list.
- 911_user cannot create dashboards.
- 911_user cannot access the Settings page.
- 911_user cannot download generated reports.
- 911_user cannot access the OpenSearch Management pages.
- 911_user cannot change Active/Inactive status on Position Finder.
- 911_user cannot change Phase2 status on Phase2 County dashboard.
- 911_user cannot access AAD, AdhocAD, or the Reporting Dashboard.

# Acceptance Criteria

- [ ] 911_user can download Translogs in Position Finder.
- [ ] 911_user can export any accessible row data.
- [ ] 911_user can access the allowed dashboard list.
- [ ] 911_user cannot create dashboards, access Settings, download reports, or access OpenSearch Management pages.
- [ ] 911_user cannot change Active/Inactive status on Position Finder or Phase2 status on Phase2 County.
- [ ] 911_user cannot access AAD, AdhocAD, or the Reporting Dashboard.

# Known Ambiguities

- This test case requires logging in as a specific role-mapped account (`911_user` with the Keycloak `911Role` role) via single sign-on, not the generic dashboard login. The frontmatter's `username_env`/`password_env` point at the generic `OPENSEARCH_USERNAME`/`OPENSEARCH_PASSWORD` credentials as a placeholder — these are almost certainly not the right credentials for a role-restricted RBAC check. Dedicated env vars (e.g. `OPENSEARCH_911_USERNAME`/`OPENSEARCH_911_PASSWORD`) need to be added to `.env.example` and set before discovery can actually log in as this role. Flag this to `discover-agent` and stop rather than guessing credentials.
- The title embeds a reference to a different, older test case ID ("Test Case CADM-LPM-2006") that is unrelated to this PDF's own numbering — this looks like a copy-paste artifact from an earlier test case rather than a real cross-reference. The file's own ID remains CADM-LPM-2810, as printed; the embedded "CADM-LPM-2006" reference is preserved in the title only for traceability, not treated as a real dependency.

# Notes

- This test verifies access/permissions, not filter behavior — assertions should check presence/absence of UI affordances (buttons, menu entries, page access) per the listed capabilities.
- Coordinate with the user/DevOps to provision the `911_user` Keycloak account and corresponding env vars before running discovery.
