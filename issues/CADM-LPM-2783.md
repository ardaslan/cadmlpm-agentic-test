---
id: CADM-LPM-2783
title: "KPI Drilldown:: Verify Location Criteria filters in KPI Drilldown"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2783: KPI Drilldown:: Verify Location Criteria filters in KPI Drilldown

## Summary
This test verifies that the Location Criteria filters (User Identity, Location Information, Network Information, Error types, Call Duration, Call Type) on the KPI Drilldown Dashboard correctly filter the data, and that the reset filters function clears them.

## Preconditions
- The user is on the KPI Drilldown Dashboard.

## Steps
1. Apply the following location criteria filters: User Identity (MSISDN, IMSI, IMEI); Location Information (MLPLat, MLPLon, MLPAlt, PtUncertainty, Morphology, ResultType, Server CNF Identifier, Altitude Uncertainty, Cell Type, Fix Type, HorzError, Location Duration, BestXY, BestZ); Network Information (MLPPosMethod, LSPosMethod, VZWGeodeticPosSourceGroup, NetworkBand, Dispatchable Location Type); Error types (MLPError, Fix Plane); Call Duration; Call Type.
   Expected: The user sees the data filtered correctly with these fields.
2. Click the "reset filters" button.
   Expected: The applied filters are cleared.

## Acceptance Criteria
- [ ] Applying any of the listed Location Criteria fields correctly filters the KPI Drilldown data.
- [ ] Clicking "reset filters" clears all applied filters.

## Dependencies
- None
