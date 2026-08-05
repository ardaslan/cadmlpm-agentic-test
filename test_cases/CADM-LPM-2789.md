---
id: CADM-LPM-2789
title: "Performance Monitoring:: Verify Time filters and Location criteria filters"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2789: Performance Monitoring:: Verify Time filters and Location criteria filters

## Summary
This test verifies the Time filter (time zone and OpenSearch capability date ranges) and the Location Criteria search fields on the Performance Monitoring dashboard.

## Preconditions
- The user is on the Performance Monitoring dashboard.

## Steps
1. Select the following time zones from the drop-down menu: TZ:Default, TZ:Universal Coordinated Time (UTC), TZ:Pacific, TZ:Mountain, TZ:Central, TZ:Eastern.
   Expected: The results correspond to the selected time zone.
2. Click the calendar icon and select the OpenSearch capability date ranges from the Time filter.
   Expected: The tables and graphs correspond to the selected time range.
3. Check the Location Criteria search part.
   Expected: The user sees the following fields: User Identity (MSISDN, IMSI, IMEI); Location Information (Latitude, Longitude, MLPAlt, MLPRadius, Morphology, ResultType); Network Information (MLPPosMethod, LSPosMethod, VZWGeodeticPosSourceGroup, NetworkBand); Error types (MLPError, Fix Plane); Call Duration; Call Type. The data in the tables and graphs is filtered correctly with these fields.

## Acceptance Criteria
- [ ] Selecting a time zone updates the results to correspond to that zone.
- [ ] Selecting an OpenSearch capability date range updates the tables and graphs to that range.
- [ ] Each listed Location Criteria field is present and correctly filters the tables and graphs.

## Dependencies
- None
