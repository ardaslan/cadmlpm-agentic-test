---
id: CADM-LPM-2798
title: "Position Finder LBS:: Verify Time filters and Location criteria filters"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2798: Position Finder LBS:: Verify Time filters and Location criteria filters

## Summary
This test verifies the Time filter (OpenSearch capability date ranges) and the Location Criteria search fields on the Position Finder-LBS dashboard.

## Preconditions
- The user is on the Position Finder-LBS dashboard.

## Steps
1. Click the calendar icon and select the OpenSearch capability date ranges from the Time filter.
   Expected: The tables, maps, and graphs correspond to the selected time range.
2. Check the Location Criteria search section.
   Expected: The user sees the following fields: User Identity (MSISDN, IMSI, IMEI); Location Information (LSLat, LSLon, LSAlt, PtUncertainty, Server CNF Identifier, Altitude Uncertainty, Cell Type, Fix Type, Location Duration); Network Information (MLPPosMethod, LSPosMethod, NetworkBand); Error types (MLPError). The data in the tables, maps, and graphs is filtered correctly with these fields.

## Acceptance Criteria
- [ ] Selecting an OpenSearch capability date range updates the tables, maps, and graphs to that range.
- [ ] Each listed Location Criteria field is present and correctly filters the tables, maps, and graphs.

## Dependencies
- None
