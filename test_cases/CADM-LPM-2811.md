---
id: CADM-LPM-2811
title: "Settings:: Verify add/update/delete Known locations"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2811: Settings:: Verify add/update/delete Known locations

## Summary
This test verifies the full CRUD lifecycle of Known Locations on the Settings page (add, use in Ad hoc Accuracy Analysis, update, delete).

## Preconditions
- The user is on the Settings page.

## Steps
1. Click the "Add New Location" button, enter GTLon, GTLat, and GTAlt values, and click "Save".
   Expected: The new known location is added to the list.
2. Navigate to the Ad hoc Accuracy Analysis Dashboard (AAD).
   Expected: The user is able to set the test call's location using the known locations from the Settings page.
3. Select an existing known location from the Settings page.
   Expected: The user is able to update the known location with new values.
4. Click the "Delete" button of any known location.
   Expected: The system removes the known location from the list.

## Acceptance Criteria
- [ ] Adding a known location with GTLon, GTLat, and GTAlt values and clicking Save adds it to the list.
- [ ] Known locations from Settings are usable to set a test call's location on the AAD dashboard.
- [ ] An existing known location can be updated with new values.
- [ ] Deleting a known location removes it from the list.

## Dependencies
- None
