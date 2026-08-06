---
id: CADM-LPM-2812
title: "Settings: Verify add/update/delete E-mail Distribution List"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the Settings page.

# Test Steps

1. Open the Settings page.
2. Scroll down to the E-mail Distribution List section.
3. Verify the current e-mail distribution list(s) are displayed.
4. Click the "Add New e-mail list" button.
5. Enter a valid e-mail address.
6. Click "Save".
7. Verify the new e-mail address is added to the distribution list.
8. Select an existing e-mail address.
9. Modify the e-mail address.
10. Click "Save".
11. Verify the e-mail address is updated in the distribution list.
12. While adding or editing an e-mail address, enter an invalid e-mail address.
13. Click "Save".
14. Verify an error message is displayed indicating the invalid e-mail address.
15. Select an existing e-mail address.
16. Click the "Delete" button.
17. Verify the e-mail address is removed from the list.

# Criteria

- E-mail Distribution List section
- Add New e-mail list button
- Save button
- Delete button
- E-mail address validation

# Expected Results

- The current e-mail distribution list(s) are displayed.
- Adding a valid e-mail address and saving adds it to the distribution list.
- Modifying an existing e-mail address and saving updates it in the distribution list.
- Entering an invalid e-mail address and saving shows an error message.
- Deleting an e-mail address removes it from the list.

# Acceptance Criteria

- [ ] The current e-mail distribution list(s) are displayed.
- [ ] Adding a valid e-mail address and saving adds it to the distribution list.
- [ ] Modifying an existing e-mail address and saving updates it in the distribution list.
- [ ] Entering an invalid e-mail address and saving shows an error message.
- [ ] Deleting an e-mail address removes it from the list.

# Known Ambiguities

- The exact validation rule for "invalid e-mail address" is not specified; discovery must record what the live form actually rejects.

# Notes

- Do not use random e-mail addresses. Use a real, valid test address the environment supports (and an intentionally malformed one only for the negative-validation step).
- This test adds, updates, and deletes a distribution list entry — ensure cleanup so it doesn't leak into other test runs (the test's own delete step already covers this).
