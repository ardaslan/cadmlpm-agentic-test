---
id: CADM-LPM-2803
title: "Reporting Dashboard:: Verify scope and archived reports functions"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2803: Reporting Dashboard:: Verify scope and archived reports functions

## Summary
This test verifies that the reports dropdown on the Reporting Dashboard shows the correct report list per selected Scope (E911 Verizon, E911 LRA, or a selected LRA network), and that generated reports appear in and can be downloaded from Archived Reports.

## Preconditions
- The user is on the Reporting Dashboard.

## Steps
1. Select "E911 Verizon" as the "Scope" search criteria.
   Expected: The following reports are displayed on the reports dropdown: 50mTestCallReport_VZW, Call Error Report, FCC_Compliance_Report_VZW_Baseline, InactiveTestCallReport, Internal_County_Compliance_Report_Monitoring_Region, Internal_County_Compliance_Report_VZW_Baseline, LiveCallDataReport_VZW, Missing Call Report, MixedCallDataReport_VZW, PSAP On Demand Report.
2. Select "E911 LRA" as the "Scope" search criteria.
   Expected: The following reports are displayed on the reports dropdown: 50mTestCallReport_LRA, FCC_Compliance_Report_LRA_Baseline, Call Error Report, InactiveTestCallReport, Internal_County_Compliance_Report_LRA_Baseline, Missing Cell Report, LiveCallDataReport_LRA, MixedCallDataReport_LRA, PSAP on Demand Report.
3. Select "A selected LRA network" as the "Scope" search criteria.
   Expected: The user can select a specific LRA Partner from the dropdown list.
4. Generate a manual or scheduled report.
   Expected: The generated report is displayed in the Archived Reports table, and the user is able to download all generated reports from Archived Reports.

## Acceptance Criteria
- [ ] Selecting "E911 Verizon" as Scope shows the listed VZW-scoped reports in the dropdown.
- [ ] Selecting "E911 LRA" as Scope shows the listed LRA-scoped reports in the dropdown.
- [ ] Selecting "A selected LRA network" as Scope allows choosing a specific LRA Partner.
- [ ] Generated reports (manual or scheduled) appear in Archived Reports and are downloadable.

## Dependencies
- None
