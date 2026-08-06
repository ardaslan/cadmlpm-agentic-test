---
id: CADM-LPM-2803
title: "Reporting Dashboard: Verify scope and archived reports functions"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the Reporting Dashboard.

# Test Steps

1. Open the Reporting Dashboard.
2. Select "E911 Verizon" as the Scope search criteria.
3. Verify the reports dropdown displays the expected report list (see Criteria, E911 Verizon reports).
4. Select "E911 LRA" as the Scope search criteria.
5. Verify the reports dropdown displays the expected report list (see Criteria, E911 LRA reports).
6. Select "A selected LRA network" as the Scope search criteria.
7. Verify the user can select a specific LRA Partner from a dropdown list.
8. Generate a manual or scheduled report.
9. Verify the generated report is displayed in the Archived Reports table.
10. Verify the user is able to download all generated reports from Archived Reports.

# Criteria

- Scope (E911 Verizon, E911 LRA, A selected LRA network)
- Reports dropdown
  - E911 Verizon reports: 50mTestCallReport_VZW, Call Error Report, FCC_Compliance_Report_VZW_Baseline, InactiveTestCallReport, Internal_County_Compliance_Report_Monitoring_Region, Internal_County_Compliance_Report_VZW_Baseline, LiveCallDataReport_VZW, Missing Call Report, MixedCallDataReport_VZW, PSAP On Demand Report
  - E911 LRA reports: 50mTestCallReport_LRA, FCC_Compliance_Report_LRA_Baseline, Call Error Report, InactiveTestCallReport, Internal_County_Compliance_Report_LRA_Baseline, Missing Cell Report, LiveCallDataReport_LRA, MixedCallDataReport_LRA, PSAP on Demand Report
- LRA Partner dropdown
- Archived Reports table

# Expected Results

- Selecting "E911 Verizon" as Scope shows the E911 Verizon report list on the reports dropdown.
- Selecting "E911 LRA" as Scope shows the E911 LRA report list on the reports dropdown.
- Selecting "A selected LRA network" as Scope allows selecting a specific LRA Partner.
- Generated reports (manual or scheduled) appear in the Archived Reports table.
- All generated reports can be downloaded from Archived Reports.

# Acceptance Criteria

- [ ] Selecting "E911 Verizon" as Scope shows the E911 Verizon report list on the reports dropdown.
- [ ] Selecting "E911 LRA" as Scope shows the E911 LRA report list on the reports dropdown.
- [ ] Selecting "A selected LRA network" as Scope allows selecting a specific LRA Partner.
- [ ] Generated reports (manual or scheduled) appear in the Archived Reports table.
- [ ] All generated reports can be downloaded from Archived Reports.

# Known Ambiguities

- None beyond confirming the exact report-name lists against the live dropdown, since dropdown contents can change between releases.

# Notes

- Do not use random report names or LRA Partner values. Derive them from the live dashboard's dropdown contents.
- If reports are downloaded from Archived Reports, verify the file(s) exist and are not empty.
