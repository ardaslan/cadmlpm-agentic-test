---
id: CADM-LPM-2810
title: "RBAC:: Test Case CADM-LPM-2006: Verify 911Role Access Privileges"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2810: RBAC:: Test Case CADM-LPM-2006: Verify 911Role Access Privileges

## Summary
This test verifies the access privileges of the 911Role after single sign-on into OpenSearch: limited access allowing Translogs download (from Position Finder), row data export, and access to a defined subset of dashboards, while explicitly disallowing dashboard creation, Settings access, report downloads, OpenSearch Management access, status changes, and access to several other dashboards. Note: the title as printed in the source embeds a reference to a different test case ID ("Test Case CADM-LPM-2006") inside the title of this test case (CADM-LPM-2810); this appears to be a leftover artifact from the source document rather than an obvious typo, so it is transcribed exactly as printed.

## Preconditions
- A 911_user is already created with the 911Role on Keycloak.

## Steps
1. Log into OpenSearch with 911_user credentials using "Log in with single sign-on".
   Expected: The user can: download Translogs in PF; export any accessible row data; access the following dashboards: Position Finder, KPI Drilldown, KPI Trending, KPI Distribution, Performance Monitoring, Detailed Map, Phase2 County, BSA Finder, CDR. The user cannot: create dashboard(s); access the Settings page; download generated reports; access the OpenSearch Management pages; at the Position Finder dashboard, change status between Active/Inactive; at the Phase2 County dashboard, change Phase2 status; access the following dashboards: AAD, AdhocAD, Reporting Dashboard.

## Acceptance Criteria
- [ ] The 911Role can download Translogs in Position Finder and export any accessible row data.
- [ ] The 911Role can access Position Finder, KPI Drilldown, KPI Trending, KPI Distribution, Performance Monitoring, Detailed Map, Phase2 County, BSA Finder, and CDR dashboards.
- [ ] The 911Role cannot create dashboards, access Settings, download generated reports, or access the OpenSearch Management pages.
- [ ] The 911Role cannot change Active/Inactive status on Position Finder or Phase2 status on Phase2 County.
- [ ] The 911Role cannot access the AAD, AdhocAD, or Reporting Dashboard.

## Dependencies
- None
