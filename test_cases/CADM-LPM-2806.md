---
id: CADM-LPM-2806
title: "Reporting Dashboard:: Verify Verizon reports contents"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2806: Reporting Dashboard:: Verify Verizon reports contents

## Summary
This test verifies the tab and column contents of the Verizon (VZW)-scoped reports (50mTestCallReport_VZW, FCC_Compliance_Report_VZW_Baseline, InactiveTestCallReport, Internal_County_Compliance_Report_Monitoring_Region, Internal_County_Compliance_Report_VZW_Baseline, LiveCallDataReport_VZW, MixedCallDataReport_VZW) generated from the Reporting Dashboard.

## Preconditions
- The user is on the Reporting Dashboard.

## Steps
1. Select "E911 Verizon" as the "Scope" search criteria and generate the 50mTestCallReport_VZW report.
   Expected: The following tabs are displayed in the downloaded Excel: Monitoring regions (Atlanta, SanFrancisco), Aggregated data, Exclusions.
2. Generate the FCC_Compliance_Report_VZW_Baseline report.
   Expected: The "VZWFCCComplianceReport" tab is displayed with the expected columns in the Excel file.
3. Generate the InactiveTestCallReport report.
   Expected: The following columns are displayed in the downloaded Excel tab: Contractor, Inactive Reason, State, County, Number Of Calls, Average Error Distance, First Call Tms, Last Call Tms.
4. Generate the Internal_County_Compliance_Report_Monitoring_Region report.
   Expected: The "CountyComplianceReport" tab is displayed with the expected columns in the Excel file.
5. Generate the Internal_County_Compliance_Report_VZW_Baseline report.
   Expected: The "CountyComplianceReport" tab is displayed with the expected columns in the Excel file.
6. Generate the LiveCallDataReport_VZW report.
   Expected: The following tabs are displayed in the Excel file: Instructions, Report by Morphology "region", Region, Report by Morphology Aggregate, Exclusion Overview.
7. Generate the MixedCallDataReport_VZW report.
   Expected: The following tabs are displayed in the Excel file: Regions (Atlanta, Chicago, Denver, NewYork, Philadelphia, SF_SF), Aggregated Data, Exclusions.

## Acceptance Criteria
- [ ] 50mTestCallReport_VZW contains the Monitoring regions (Atlanta, SanFrancisco), Aggregated data, and Exclusions tabs.
- [ ] FCC_Compliance_Report_VZW_Baseline contains the "VZWFCCComplianceReport" tab with the expected columns.
- [ ] InactiveTestCallReport contains the listed columns.
- [ ] Internal_County_Compliance_Report_Monitoring_Region and Internal_County_Compliance_Report_VZW_Baseline each contain the "CountyComplianceReport" tab with the expected columns.
- [ ] LiveCallDataReport_VZW contains the Instructions, Report by Morphology "region", Region, Report by Morphology Aggregate, and Exclusion Overview tabs.
- [ ] MixedCallDataReport_VZW contains the Regions (Atlanta, Chicago, Denver, NewYork, Philadelphia, SF_SF), Aggregated Data, and Exclusions tabs.

## Dependencies
- None
