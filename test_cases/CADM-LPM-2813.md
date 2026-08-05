---
id: CADM-LPM-2813
title: "Settings:: Verify Report settings"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2813: Settings:: Verify Report settings

## Summary
This test verifies the default values, editability, and validation of the FCC Compliance Report Settings and BSA Audit Report Settings on the Settings page, and that report generation uses the current Report Settings.

## Preconditions
- The user is on the Settings page.

## Steps
1. Navigate to the Report Settings section on the Settings page.
   Expected: The system displays the following default report settings. FCC Compliance Report Settings: Minimum Horizontal Error (Default=67, Min=1, Max=99), Maximum Horizontal Error (Default=90, Min=1, Max=99), Minimum Call (Default=200, Min=1, Max=2000), Site Count Level 1 (Default=5), Site Count Level 2 (Default=50), Cell Coverage Percentage (Default=100), Site Coverage Percentage Level 1 (Default=100), Site Coverage Percentage Level 2 (Default=80), Early Termination (Default=30, Min=1, Max=120), County Exclusion List (Default=empty, Min=0, Max=10 FIPS), Confidence Interval (Default=5, Min=0, Max=100). BSA Audit Report Settings: Minimum Horizontal Antenna Range Outside of Acceptable Range (Default=10), Maximum Horizontal Antenna Range Outside of Acceptable Range (Default=10000), Minimum Vertical Position Outside of Acceptable Range (Default=-100), Maximum Vertical Position Outside of Acceptable Range (Default=2000), Minimum Antenna Height (Default=0), Maximum Antenna Height (Default=300), Cell position not acceptable for TAC (Default=100000).
2. Modify any of the Report Settings and click "Save".
   Expected: The system updates the report settings with the new value(s).
3. Generate a report.
   Expected: The system uses the current Report Settings for report generation.
4. Enter invalid values for any setting and click "Save".
   Expected: The system displays an error message indicating the invalid input.

## Acceptance Criteria
- [ ] The Report Settings section displays the listed default values for both FCC Compliance Report Settings and BSA Audit Report Settings.
- [ ] Modifying a setting and saving updates the report settings.
- [ ] Report generation uses the current Report Settings values.
- [ ] Entering an invalid value for any setting and saving displays a validation error message.

## Dependencies
- None
