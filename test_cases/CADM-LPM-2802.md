---
id: CADM-LPM-2802
title: "Reporting Dashboard: Verify scheduled reports and sending e-mail"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the Reporting Dashboard.
- Scope, Reports, and Scheduled Reports areas are available.

# Test Steps

1. Open the Reporting Dashboard.
2. Add a new E-mail Distribution List entry from the Settings page.
3. On the Reporting Dashboard, select a report type.
4. Fill in the name of the report.
5. Specify the frequency and interval of the report generation.
6. Specify a time.
7. Click the "send E-mail" box and select the newly added e-mail address for reports to be sent to.
8. Click "Schedule".
9. Verify the newly added e-mail is available on the Reporting Dashboard.
10. Verify a message indicates the report was scheduled successfully.
11. Verify the newly scheduled report is added to the Scheduled Reports list.
12. Verify the selected e-mail address receives the scheduled report after it is generated.
13. Delete the scheduled report.
14. Verify the e-mail recipients no longer receive report e-mails.

# Criteria

- E-mail Distribution List (Settings page)
- Report type
- Report name
- Frequency / interval
- Time
- send E-mail
- Schedule button
- Scheduled Reports list

# Expected Results

- The newly added e-mail is available for selection on the Reporting Dashboard.
- A success message is shown confirming the report was scheduled.
- The newly scheduled report appears in the Scheduled Reports list.
- The selected e-mail address receives the scheduled report once generated.
- Deleting the scheduled report stops further report e-mails from being sent to the recipients.

# Acceptance Criteria

- [ ] The newly added e-mail is available for selection on the Reporting Dashboard.
- [ ] A success message is shown confirming the report was scheduled.
- [ ] The newly scheduled report appears in the Scheduled Reports list.
- [ ] The selected e-mail address receives the scheduled report once generated.
- [ ] Deleting the scheduled report stops further report e-mails from being sent to the recipients.

# Known Ambiguities

- Verifying actual e-mail receipt requires access to a mailbox for the distribution-list address, which is outside the dashboard UI itself; discovery must determine whether a test mailbox is available or whether this assertion must be scoped to what the UI/API can confirm (e.g., a "sent" status) instead.

# Notes

- Do not use random report names, e-mail addresses, or schedules. Derive real, valid values from the live dashboard, and use a test mailbox if one is available for this environment.
- This test creates a scheduled report and an e-mail distribution list entry — discovery/test-writer must ensure cleanup (the test already includes deleting the scheduled report as its own verification step).
