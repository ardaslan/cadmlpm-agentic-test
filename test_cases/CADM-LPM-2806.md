---
id: CADM-LPM-2806
title: "Reporting Dashboard: Verify Verizon reports contents"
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
3. Generate the "50mTestCallReport_VZW" report.
4. Verify the generated Excel file contains the tabs: Monitoring regions (Atlanta, San Francisco), Aggregated data, Exclusions.
5. Generate the "FCC_Compliance_Report_VZW_Baseline" report.
6. Verify the generated Excel file contains the "VZWFCCComplianceReport" tab with the expected columns.
7. Generate the "InactiveTestCallReport" report.
8. Verify the downloaded Excel tab contains the columns: Contractor, Inactive Reason, State, County, Number Of Calls, Average Error Distance, First Call Tms, Last Call Tms.
9. Generate the "Internal_County_Compliance_Report_Monitoring_Region" report.
10. Verify the generated Excel file contains the "CountyComplianceReport" tab with the expected columns.
11. Generate the "Internal_County_Compliance_Report_VZW_Baseline" report.
12. Verify the generated Excel file contains the "CountyComplianceReport" tab with the expected columns.
13. Generate the "LiveCallDataReport_VZW" report.
14. Verify the generated Excel file contains the tabs: Instructions, "Report by Morphology 'region'", Region, Report by Morphology Aggregate, Exclusion Overview.
15. Generate the "MixedCallDataReport_VZW" report.
16. Verify the generated Excel file contains the tabs: Regions (Atlanta, Chicago, Denver, NewYork, Philadelphia, SF_SF), Aggregated Data, Exclusions.

# Criteria

- Scope: E911 Verizon
- Reports: 50mTestCallReport_VZW, FCC_Compliance_Report_VZW_Baseline, InactiveTestCallReport, Internal_County_Compliance_Report_Monitoring_Region, Internal_County_Compliance_Report_VZW_Baseline, LiveCallDataReport_VZW, MixedCallDataReport_VZW

# Expected Results

- 50mTestCallReport_VZW produces an Excel file with the specified monitoring-region tabs, Aggregated data, and Exclusions.
- FCC_Compliance_Report_VZW_Baseline produces an Excel file with a "VZWFCCComplianceReport" tab and the expected columns.
- InactiveTestCallReport produces an Excel file whose tab has the specified columns.
- Internal_County_Compliance_Report_Monitoring_Region and Internal_County_Compliance_Report_VZW_Baseline each produce an Excel file with a "CountyComplianceReport" tab and the expected columns.
- LiveCallDataReport_VZW produces an Excel file with the specified tabs.
- MixedCallDataReport_VZW produces an Excel file with the specified region tabs, Aggregated Data, and Exclusions.

# Acceptance Criteria

- [ ] 50mTestCallReport_VZW produces an Excel file with the specified monitoring-region tabs, Aggregated data, and Exclusions.
- [ ] FCC_Compliance_Report_VZW_Baseline produces an Excel file with a "VZWFCCComplianceReport" tab and the expected columns.
- [ ] InactiveTestCallReport produces an Excel file whose tab has the specified columns.
- [ ] Internal_County_Compliance_Report_Monitoring_Region and Internal_County_Compliance_Report_VZW_Baseline each produce an Excel file with a "CountyComplianceReport" tab and the expected columns.
- [ ] LiveCallDataReport_VZW produces an Excel file with the specified tabs.
- [ ] MixedCallDataReport_VZW produces an Excel file with the specified region tabs, Aggregated Data, and Exclusions.

# Known Ambiguities

- "Expected columns in the report Excel file" is referenced for FCC_Compliance_Report_VZW_Baseline and both Internal_County_Compliance_Report variants without listing the actual column names in the source; discovery must record the real columns observed for these reports.
- The specific monitoring-region/city names (Atlanta, San Francisco, Chicago, Denver, NewYork, Philadelphia, SF_SF) may be environment-specific data rather than fixed UI labels; discovery must confirm against the live environment rather than assuming these exact names always appear.

# Notes

- Do not use random report parameters. Derive real values from the live dashboard.
- Verify each generated report file exists and is not empty.
