---
id: CADM-LPM-2808
title: "RBAC:: Verify 911AdminUser role Access Privileges"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2808: RBAC:: Verify 911AdminUser role Access Privileges

## Summary
This test verifies the access privileges of the 911AdminRole after single sign-on into OpenSearch: broad dashboard/data/report access similar to admin, plus LBS data visibility, but without access to the OpenSearch Management pages. Note: the source precondition states that "911admin_user" is created with the 911AdminRole on Keycloak, but the login step logs in with "911Role_user" credentials — a naming mismatch between the GIVEN and WHEN steps; transcribed as written without resolving it.

## Preconditions
- A 911admin_user is already created with the 911AdminRole on Keycloak (as stated in the source test case).

## Steps
1. Log into OpenSearch with 911Role_user credentials using "Log in with single sign-on". Note: this uses "911Role_user" credentials as printed in the source, which does not match the precondition's "911admin_user"; transcribed as written.
   Expected: The user can: create dashboard(s); at the Position Finder dashboard, change status between Active/Inactive; assign Known Location(s); at the Phase2 County dashboard, change Phase2 status; access the Settings page; schedule reports; download generated reports; download Translogs; export any accessible row data; access the following dashboards: Position Finder, KPI Drilldown, KPI Trending, KPI Distribution, Performance Monitoring, Ad hoc Accuracy Analysis, Accuracy Analysis, Reporting, Detailed Map, Phase2 County, BSA Finder, CDR; and see any LBS data on LBS dashboards. The user cannot access the OpenSearch Management pages.

## Acceptance Criteria
- [ ] The 911AdminRole can create dashboards, change Position Finder Active/Inactive status, change Phase2 status, assign Known Locations, access Settings, schedule/download reports, download Translogs, and export accessible row data.
- [ ] The 911AdminRole can access all listed dashboards and can see LBS data on LBS dashboards.
- [ ] The 911AdminRole cannot access the OpenSearch Management pages.

## Dependencies
- None
