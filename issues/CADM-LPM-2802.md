---
id: CADM-LPM-2802
title: "Reporting Dashboard:: Verify scheduled reports and sending e-mail"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2802: Reporting Dashboard:: Verify scheduled reports and sending e-mail

## Summary
This test verifies the end-to-end scheduled reporting flow: adding an e-mail distribution list, scheduling a report, confirming it appears in Scheduled Reports, confirming the e-mail is received, and confirming deletion stops further e-mails.

## Preconditions
- The user is on the Reporting Dashboard.
- The Scope, Reports, and Scheduled Reports areas are available.

## Steps
1. Add a new E-mail Distribution List from the Settings page.
   Expected: The newly added email is available at the Reporting Dashboard.
2. At the Reporting Dashboard, follow these steps: (1) select report type, (2) fill in the name of the report, (3) specify the frequency and interval of the report generation, (4) specify time, (5) click the send E-mail box and select an e-mail for reports to be sent to, (6) click Schedule.
   Expected: The user sees a message indicating that the report is successfully scheduled, and the newly scheduled report is added to the Scheduled Reports.
3. Wait for the scheduled report to be generated.
   Expected: The selected e-mail address receives the scheduled report after it is generated.
4. Delete the scheduled report.
   Expected: Email recipients should not receive report emails anymore.

## Acceptance Criteria
- [ ] A newly added e-mail distribution list entry is available for selection on the Reporting Dashboard.
- [ ] Scheduling a report with report type, name, frequency/interval, time, and e-mail produces a success message and adds it to Scheduled Reports.
- [ ] The selected e-mail address receives the report after generation.
- [ ] Deleting the scheduled report stops further report e-mails from being sent.

## Dependencies
- None
