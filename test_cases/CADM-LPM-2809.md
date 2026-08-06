---
id: CADM-LPM-2809
title: "RBAC: Newly added"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- An `LBSRole_user` account already exists on Keycloak with the `LBSRole` role assigned.

# Test Steps

1. Open the OpenSearch dashboard login page.
2. Log in as `911AdminRole_user` using "Log in with single sign-on".
3. Verify the user can create dashboard(s).
4. Verify the user can download Translogs.
5. Verify the user can export any accessible row data.
6. Verify the user can access all LBS dashboards.
7. Verify the user cannot access the OpenSearch Management pages.
8. Verify the user cannot access any of the LBS dashboards.

# Criteria

- LBSRole_user / 911AdminRole_user login (single sign-on)
- dashboard creation
- Translogs download
- row data export
- LBS dashboard access
- OpenSearch Management pages access (denied)

# Expected Results

- The user can create dashboards.
- The user can download Translogs.
- The user can export any accessible row data.
- The user can access all LBS dashboards.
- The user cannot access the OpenSearch Management pages.
- The user cannot access any of the LBS dashboards.

# Acceptance Criteria

- [ ] The user can create dashboards.
- [ ] The user can download Translogs.
- [ ] The user can export any accessible row data.
- [ ] The user can access all LBS dashboards.
- [ ] The user cannot access the OpenSearch Management pages.
- [ ] The user cannot access any of the LBS dashboards.

# Known Ambiguities

- This is the most seriously malformed test case in the source PDF, transcribed literally without any attempt to resolve it:
  - The title ("RBAC: Newly added") is non-descriptive and gives no indication of which role is actually being verified.
  - GIVEN references `LBSRole_user` (with the `LBSRole` role), but the WHEN step logs in with `911AdminRole_user` credentials instead — it is unclear which account/role this test is actually meant to exercise.
  - The THEN block both grants "access [to] all LBS dashboards" and, later in the same test case, denies "any of the lbs dashboard" — these two expected results directly contradict each other and cannot both be true for a single login.
  - Because of the above, this test case cannot be automated as written. Discovery should record what it actually observes for whichever account is used, and the ambiguity must be resolved with the test case's author (clarify: which account/role, and which of the two contradictory LBS-access statements is correct) before a real assertion can be written.

# Notes

- Do not attempt to guess the intended role or "fix" the contradiction — report it as a test case ambiguity/defect back to the source (TestLink "Sprint 12 Sanity" test plan) for clarification.
- Coordinate with the user/DevOps to provision whichever Keycloak account is confirmed correct, and add its env vars to `.env.example` once clarified.
