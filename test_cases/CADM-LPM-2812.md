---
id: CADM-LPM-2812
title: "Settings:: Verify add/update/delete E-mail Distribution List"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2812: Settings:: Verify add/update/delete E-mail Distribution List

## Summary
This test verifies the full CRUD lifecycle of the E-mail Distribution List on the Settings page (view, add, delete, update, and invalid-email validation).

## Preconditions
- The user is on the Settings page.

## Steps
1. Scroll down to the E-mail Distribution List section.
   Expected: The system displays the current email distribution list(s).
2. Click the "Add New e-mail list" button, enter a valid email address, and click "Save".
   Expected: The new email address is added to the distribution list.
3. Select an existing email address and click the "Delete" button.
   Expected: The system removes the email address from the list.
4. Select an existing email address, modify the email address, and click "Save".
   Expected: The system updates the email address in the distribution list.
5. When adding or editing an email address in the distribution list, enter an invalid email address and click "Save".
   Expected: The system displays an error message indicating the invalid email address.

## Acceptance Criteria
- [ ] The current e-mail distribution list(s) are displayed in the E-mail Distribution List section.
- [ ] Adding a valid new email address and saving adds it to the distribution list.
- [ ] Deleting a selected email address removes it from the list.
- [ ] Modifying and saving an existing email address updates it in the list.
- [ ] Entering an invalid email address and saving displays an error message.

## Dependencies
- None
