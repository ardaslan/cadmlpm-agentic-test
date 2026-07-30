---
id: CADM-LPM-2826
title: User can zoom and navigate the BSA Finder map
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is logged in to the OpenSearch Dashboard.
- User is on the BSA Finder dashboard.
- All raw data is displayed in the result field.
- Locations of all BSA cell finder results are displayed on the map.

# Test Steps

1. Open the BSA Finder dashboard.
2. Verify that all result locations are displayed on the map.
3. Zoom in on the map using the available map controls.
4. Continue zooming in until at least zoom level 16 is reached.
5. Verify that the map displays a closer view of the selected area.
6. Zoom out on the map.
7. Verify that the map displays a wider geographical area.
8. Click on a state that is visible on the map.
9. Verify that the map zooms into the selected state.
10. Click on a state or territory that is outside of the default map view (for example, Alaska or an island).
11. Verify that the map automatically navigates to and zooms into the selected state or territory.

# Criteria

- Map View
- Zoom In Control
- Zoom Out Control
- State Selection
- Map Navigation

# Expected Results

- All BSA cell finder result locations are displayed on the map.
- Zooming in displays a closer view of the selected area.
- The map supports zooming to at least zoom level 16.
- Zooming out displays a wider geographical area.
- Clicking a visible state zooms into the selected state.
- Clicking a state or territory outside of the default map view automatically re-centers and zooms to the selected location.

# Known Ambiguities

- The test case does not specify how the current zoom level is displayed or verified.
- The list of supported out-of-view states or island territories is not explicitly defined.
- It is not specified whether both mouse interactions and map control buttons must be validated.

# Notes

- Perform map interactions using the application's built-in map controls rather than browser zoom.
- If multiple out-of-view regions are available, Alaska should be used as the primary validation target.
- Do not rely on fixed map coordinates or marker positions, as these may vary depending on the underlying dataset.