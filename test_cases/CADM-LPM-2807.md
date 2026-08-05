---
id: CADM-LPM-2807
title: "RBAC:: Verify Admin Role Access Privileges"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2807: RBAC:: Verify Admin Role Access Privileges

## Summary
This test verifies that a Keycloak user assigned the admin role has full access privileges after single sign-on into OpenSearch, including dashboard creation, status/location management, Settings access, reporting, data export/download, access to all listed dashboards, and access to the OpenSearch Management pages.

## Preconditions
- An admin_user is already created on Keycloak and assigned the admin role.

## Steps
1. Log into OpenSearch with admin_user credentials using "Log in with single sign-on".
   Expected: The user can: create dashboard(s); at the Position Finder dashboard, change status between Active/Inactive; assign Known Location(s); at the Phase2 County dashboard, change Phase2 status; access the Settings page; schedule reports; download generated reports; download Translogs; export any accessible row data; access the following dashboards: Position Finder, KPI Drilldown, KPI Trending, KPI Distribution, Performance Monitoring, Ad hoc Accuracy Analysis, Accuracy Analysis, Reporting, Detailed Map, Phase2 County, BSA Finder, CDR; and access the OpenSearch Management pages.

## Acceptance Criteria
- [ ] The admin role can create dashboards.
- [ ] The admin role can change Active/Inactive status on Position Finder and Phase2 status on Phase2 County.
- [ ] The admin role can assign Known Locations, access Settings, schedule and download reports, and download Translogs.
- [ ] The admin role can export any accessible row data.
- [ ] The admin role can access all listed dashboards: Position Finder, KPI Drilldown, KPI Trending, KPI Distribution, Performance Monitoring, Ad hoc Accuracy Analysis, Accuracy Analysis, Reporting, Detailed Map, Phase2 County, BSA Finder, CDR.
- [ ] The admin role can access the OpenSearch Management pages.

## Dependencies
- None
