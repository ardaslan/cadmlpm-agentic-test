---
id: CADM-LPM-2795
title: "Position Finder:: Verify Time filters and Location criteria filters"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2795: Position Finder:: Verify Time filters and Location criteria filters

## Summary
This test verifies the Time filter (time zone and OpenSearch capability date ranges) and the Location Criteria search fields on the Position Finder dashboard.

## Preconditions
- The user is on the Position Finder dashboard.

## Steps
1. Check the Time Zones from the Time Filter drop-down menu.
   Expected: The time zone drop-down allows selecting from the following: Universal Coordinated Time (UTC), Pacific, Mountain, Central, Eastern, Default. The selected time zone is reflected in the table results, maps, and graphs.
2. Click the calendar icon and select the OpenSearch capability date ranges from the Time filter.
   Expected: The tables, maps, and graphs correspond to the selected time range.
3. Check the Location Criteria search section.
   Expected: The user sees the following fields: User Identity (MSISDN, IMSI, IMEI); Location Information (Latitude, Longitude, MLPAlt, MLPRadius, Morphology, ResultType); Network Information (MLPPosMethod, LSPosMethod, VZWGeodeticPosSourceGroup, NetworkBand); Error types (MLPError, Fix Plane); Call Duration; Call Type. The data in the tables, maps, and graphs is filtered correctly with these fields.

## Acceptance Criteria
- [ ] The time zone drop-down offers UTC, Pacific, Mountain, Central, Eastern, and Default, and the selection is reflected in results, maps, and graphs.
- [ ] Selecting an OpenSearch capability date range updates the tables, maps, and graphs to that range.
- [ ] Each listed Location Criteria field is present and correctly filters the tables, maps, and graphs.

## Dependencies
- None
