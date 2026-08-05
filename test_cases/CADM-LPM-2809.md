---
id: CADM-LPM-2809
title: "RBAC:: Newly added"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2809: RBAC:: Newly added

## Summary
This test case's title ("Newly added") is non-descriptive and transcribed exactly as printed in the source. The test case also contains two significant issues, transcribed as written rather than resolved: (1) the precondition creates "LBSRole_user" with LBSRole on Keycloak, but the login step uses "911AdminRole_user" credentials instead — a mismatch between the GIVEN and WHEN steps; and (2) the expected result is self-contradictory, stating the user CAN "access following dashboards: all LBS dashboards" while also stating the user CANNOT access "any of the lbs dashboard."

## Preconditions
- An LBSRole_user is already created with LBSRole on Keycloak (as stated in the source test case).

## Steps
1. Log into OpenSearch with 911AdminRole_user credentials using "Log in with single sign-on". Note: this uses "911AdminRole_user" credentials as printed in the source, which does not match the precondition's "LBSRole_user"; transcribed as written.
   Expected: The user can: create dashboard(s); download Translogs; export any accessible row data; access the following dashboards: all LBS dashboards. The user cannot: access the OpenSearch Management pages; any of the LBS dashboard(s). Note: this expected result is self-contradictory as printed (it states the user both can and cannot access LBS dashboards); transcribed as written without resolving the contradiction.

## Acceptance Criteria
- [ ] Clarify with the test author which credentials (LBSRole_user or 911AdminRole_user) should actually be used to log in for this test case.
- [ ] Clarify with the test author whether the role under test should be able to access LBS dashboards or not, since the source states both outcomes.
- [ ] Once clarified: the role can create dashboards, download Translogs, and export any accessible row data.
- [ ] Once clarified: the role cannot access the OpenSearch Management pages.

## Dependencies
- None
