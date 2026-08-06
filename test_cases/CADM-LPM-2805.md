---
id: CADM-LPM-2805
title: "Reporting Dashboard: Verify LRA reports contents"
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
2. Select "E911 LRA" as the Scope search criteria.
3. Generate the "50mTestCallReport_LRA" report.
4. Verify the generated Excel file contains the "LRA Partners" and "Exclusions" tabs.
5. Generate the "FCC_Compliance_Report_LRA_Baseline" report.
6. Verify the generated Excel file contains the "LRAFCCComplianceReport" tab with the expected column fields.
7. Generate the "InactiveTestCallReport" report.
8. Verify the downloaded Excel tab contains the columns: Contractor, Inactive Reason, State, County, Number Of Calls, Average Error Distance, First Call Tms, Last Call Tms.
9. Generate the "Internal_County_Compliance_Report_LRA_Baseline" report.
10. Verify the generated Excel file contains the "CountyComplianceReport" tab with the expected columns.
11. Generate the "LiveCallDataReport_LRA" report.
12. Verify the generated Excel file contains the tabs: Instructions, County, Report by Morphology Aggregate, Exclusion Overview.
13. Generate the "MixedCallDataReport_LRA" report.
14. Verify the generated Excel file contains the "LRA Partners" and "Exclusions" tabs.

# Criteria

- Scope: E911 LRA
- Reports: 50mTestCallReport_LRA, FCC_Compliance_Report_LRA_Baseline, InactiveTestCallReport, Internal_County_Compliance_Report_LRA_Baseline, LiveCallDataReport_LRA, MixedCallDataReport_LRA

# Expected Results

- 50mTestCallReport_LRA produces an Excel file with "LRA Partners" and "Exclusions" tabs.
- FCC_Compliance_Report_LRA_Baseline produces an Excel file with an "LRAFCCComplianceReport" tab and the expected columns.
- InactiveTestCallReport produces an Excel file whose tab has the columns: Contractor, Inactive Reason, State, County, Number Of Calls, Average Error Distance, First Call Tms, Last Call Tms.
- Internal_County_Compliance_Report_LRA_Baseline produces an Excel file with a "CountyComplianceReport" tab and the expected columns.
- LiveCallDataReport_LRA produces an Excel file with the tabs: Instructions, County, Report by Morphology Aggregate, Exclusion Overview.
- MixedCallDataReport_LRA produces an Excel file with "LRA Partners" and "Exclusions" tabs.

# Acceptance Criteria

- [ ] 50mTestCallReport_LRA produces an Excel file with "LRA Partners" and "Exclusions" tabs.
- [ ] FCC_Compliance_Report_LRA_Baseline produces an Excel file with an "LRAFCCComplianceReport" tab and the expected columns.
- [ ] InactiveTestCallReport produces an Excel file whose tab has the specified columns.
- [ ] Internal_County_Compliance_Report_LRA_Baseline produces an Excel file with a "CountyComplianceReport" tab and the expected columns.
- [ ] LiveCallDataReport_LRA produces an Excel file with the specified tabs.
- [ ] MixedCallDataReport_LRA produces an Excel file with "LRA Partners" and "Exclusions" tabs.

# Known Ambiguities

- "Expected columns in the report Excel file" is referenced for FCC_Compliance_Report_LRA_Baseline and Internal_County_Compliance_Report_LRA_Baseline without listing the actual column names in the source; discovery must record the real columns observed for these two reports.

# Notes

- Do not use random report parameters. Derive real values from the live dashboard.
- Verify each generated report file exists and is not empty.
