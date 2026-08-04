---
id: CADM-LPM-2805
title: "Reporting Dashboard:: Verify LRA reports contents"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2805: Reporting Dashboard:: Verify LRA reports contents

## Summary
This test verifies the tab and column contents of the LRA-scoped reports (50mTestCallReport_LRA, FCC_Compliance_Report_LRA_Baseline, InactiveTestCallReport, Internal_County_Compliance_Report_LRA_Baseline, LiveCallDataReport_LRA, MixedCallDataReport_LRA) generated from the Reporting Dashboard.

## Preconditions
- The user is on the Reporting Dashboard.

## Steps
1. Select "E911 LRA" as the "Scope" search criteria and generate the 50mTestCallReport_LRA report.
   Expected: The following tabs are displayed in the report Excel file: LRA Partners, Exclusions.
2. Generate the FCC_Compliance_Report_LRA_Baseline report.
   Expected: The "LRAFCCComplianceReport" tab is displayed with the expected column fields in the report Excel file.
3. Generate the InactiveTestCallReport report.
   Expected: The following columns are displayed in the downloaded Excel tab: Contractor, Inactive Reason, State, County, Number Of Calls, Average Error Distance, First Call Tms, Last Call Tms.
4. Generate the Internal_County_Compliance_Report_LRA_Baseline report.
   Expected: The "CountyComplianceReport" tab is displayed with the expected columns in the report Excel file.
5. Generate the LiveCallDataReport_LRA report.
   Expected: The following tabs are displayed in the report Excel file: Instructions, County, Report by Morphology Aggregate, Exclusion Overview.
6. Generate the MixedCallDataReport_LRA report.
   Expected: The following tabs are displayed in the report Excel file: LRA Partners, Exclusions.

## Acceptance Criteria
- [ ] 50mTestCallReport_LRA contains the LRA Partners and Exclusions tabs.
- [ ] FCC_Compliance_Report_LRA_Baseline contains the "LRAFCCComplianceReport" tab with the expected columns.
- [ ] InactiveTestCallReport contains the listed columns.
- [ ] Internal_County_Compliance_Report_LRA_Baseline contains the "CountyComplianceReport" tab with the expected columns.
- [ ] LiveCallDataReport_LRA contains the Instructions, County, Report by Morphology Aggregate, and Exclusion Overview tabs.
- [ ] MixedCallDataReport_LRA contains the LRA Partners and Exclusions tabs.

## Dependencies
- None
