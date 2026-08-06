---
id: CADM-LPM-2811
title: "Settings: Verify add/update/delete Known locations"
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
2. Click the "Add New Location" button.
3. Enter valid GTLon, GTLat, and GTAlt values.
4. Click "Save".
5. Verify the new known location is added to the list.
6. Open the Ad hoc Accuracy Analysis Dashboard (AAD).
7. Verify the user can set the test call's location using the known locations from the Settings page.
8. Return to the Settings page and select an existing known location.
9. Update the known location with new values.
10. Verify the known location is updated.
11. Click the "Delete" button of a known location.
12. Verify the known location is removed from the list.

# Criteria

- Add New Location button
- GTLon
- GTLat
- GTAlt
- Save button
- Known locations list
- Delete button

# Expected Results

- Adding a new location with valid GTLon/GTLat/GTAlt and saving adds it to the known locations list.
- The new known location is usable to set a test call's location on the Ad hoc Accuracy Analysis dashboard.
- Updating an existing known location with new values saves the update.
- Deleting a known location removes it from the list.

# Acceptance Criteria

- [ ] Adding a new location with valid GTLon/GTLat/GTAlt and saving adds it to the known locations list.
- [ ] The new known location is usable to set a test call's location on the Ad hoc Accuracy Analysis dashboard.
- [ ] Updating an existing known location with new values saves the update.
- [ ] Deleting a known location removes it from the list.

# Known Ambiguities

- None beyond needing real, valid coordinate values for GTLon/GTLat/GTAlt.

# Notes

- Do not use random coordinate values. Derive valid GTLon/GTLat/GTAlt values from real dashboard data or documented acceptable ranges.
- This test creates, updates, and deletes a known location — ensure the created location is cleaned up (the test's own delete step already covers this) so it doesn't leak into other test runs.
