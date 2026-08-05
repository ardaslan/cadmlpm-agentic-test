---
id: CADM-LPM-2769
title: "AAD Scope - Reports - Test Area / Generate Report"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2769: AAD Scope - Reports - Test Area / Generate Report

## Summary
This test verifies that the Scope, Reports, and Test Area filters on the Accuracy Analysis dashboard are cascading (each dropdown's options depend on the prior selection), and that generating a report with the filtered options produces a report whose data matches the filtered statistics.

## Preconditions
- The user is on the Accuracy Analysis dashboard.

## Steps
1. Select the Scope filter.
   Expected: The dropdown displays options and the user can select any option.
2. Select the Reports field.
   Expected: The dropdown displays and allows selection of any option related to the selected Scope option.
3. Select the Test Area field.
   Expected: The dropdown displays and allows selection of any option.
4. Click the Generate button with the filtered options selected.
   Expected: The system generates the related report, and the data in the report matches the filtered statistics.

## Acceptance Criteria
- [ ] The Reports dropdown options are related to the selected Scope option.
- [ ] Clicking Generate with Scope, Reports, and Test Area filters applied produces a report.
- [ ] The generated report's data matches the filtered statistics.

## Dependencies
- None
