---
id: CADM-LPM-2813
title: "Settings: Verify Report settings"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the Settings page.

# Test Steps

1. Open the Settings page.
2. Navigate to the Report Settings section.
3. Verify the default FCC Compliance Report Settings values match the documented defaults (see Criteria).
4. Verify the default BSA Audit Report Settings values match the documented defaults (see Criteria).
5. Modify one or more Report Settings values.
6. Click "Save".
7. Verify the report settings are updated with the new value(s).
8. Generate a report.
9. Verify the system uses the current Report Settings for report generation.
10. Enter an invalid value for a setting.
11. Click "Save".
12. Verify an error message is displayed indicating the invalid input.

# Criteria

- FCC Compliance Report Settings
  - Minimum Horizontal Error (default 67, min 1, max 99)
  - Maximum Horizontal Error (default 90, min 1, max 99)
  - Minimum Call (default 200, min 1, max 2000)
  - Site Count Level 1 (default 5)
  - Site Count Level 2 (default 50)
  - Cell Coverage Percentage (default 100)
  - Site Coverage Percentage Level 1 (default 100)
  - Site Coverage Percentage Level 2 (default 80)
  - Early Termination (default 30, min 1, max 120)
  - County Exclusion List (default empty, min 0, max 10 FIPS)
  - Confidence Interval (default 5, min 0, max 100)
- BSA Audit Report Settings
  - Minimum Horizontal Antenna Range Outside of Acceptable Range (default 10)
  - Maximum Horizontal Antenna Range Outside of Acceptable Range (default 10000)
  - Minimum Vertical Position Outside of Acceptable Range (default -100)
  - Maximum Vertical Position Outside of Acceptable Range (default 2000)
  - Minimum Antenna Height (default 0)
  - Maximum Antenna Height (default 300)
  - Cell position not acceptable for TAC (default 100000)

# Expected Results

- The Report Settings section displays the documented default values for FCC Compliance Report Settings and BSA Audit Report Settings.
- Modifying a Report Settings value and saving updates it.
- Generating a report uses the current Report Settings.
- Entering an invalid value and saving shows an error message.

# Acceptance Criteria

- [ ] The Report Settings section displays the documented default FCC Compliance Report Settings values.
- [ ] The Report Settings section displays the documented default BSA Audit Report Settings values.
- [ ] Modifying a Report Settings value and saving updates it.
- [ ] Generating a report uses the current Report Settings.
- [ ] Entering an invalid value and saving shows an error message.

# Known Ambiguities

- The exact validation rule triggering "invalid input" per field is not specified beyond the documented min/max bounds; discovery must confirm the live form's actual validation behavior at and beyond those bounds.

# Notes

- Do not use random settings values. Use the documented defaults/bounds above as a reference, and derive actual current values from the live Settings page.
- This test modifies global Report Settings — ensure the original values are restored after the test (e.g., revert to the values recorded at test start) so it doesn't affect other tests.
