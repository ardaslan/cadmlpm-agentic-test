# Knowledge Base — CADM-LPM-Solution Project

This file captures long-term, cross-run context about the CADM-LPM-Solution
application, gathered from processed test case sources. It is organized by
topic (Modules, Terminology, Business Rules) rather than chronologically,
and is intended to be loaded before analyzing any new PDF of test cases so
that terminology and known behavior don't need to be re-derived each time.

Sources processed so far:
- `docs/Sprint12Sanity.pdf` — Test Plan "Sprint 12 Sanity", Test Suite
  "Dashboards + RBAC + Settings", Test Project "CADM-LPM-Solution Project".
  CADM-LPM-Solution project is an inventory of manual test cases for
  testing the location performance monitoring functions and dashboards
  implemented for Verizon Wireless. Test cases are organized as test
  suites categorized by different functions. (Test cases CADM-LPM-2768
  through CADM-LPM-2813.)

## Modules

- **Accuracy Analysis Dashboard (AAD)** — Time filter with "Report Cycles"
  (commonly used cycles selectable via a time button); Scope -> Reports ->
  Test Area cascading filters with a Generate button that produces a
  report matching the filtered statistics; map-based State -> County
  drill-down (selecting a state replaces the "All States" table with a
  state statistics table and zooms the map; selecting a county replaces
  it with a county statistics table with call points and enables a
  "Detailed Analysis" button); Detailed Analysis opens a new window with
  Main, Device Breakdown, and Vendor tabs.

- **Ad hoc Accuracy Analysis (Adhoc AA / AdhocAD)** — Search Criteria
  filters: Test Location, IMSI, MSISDN, Horz Error, Vert Error; "reset
  filters" button; CDF Hor Error / CDF Ver Error graphs with percentiles;
  "Add Test Location" button navigates to Settings to add a new Known
  Location; selecting a State/County in the Results table enables a
  Detailed Map button (navigates to Detailed Map View) and a Position
  Finder button (navigates to Position Finder with matching data);
  "Change Location Information" updates table/graph statistics; Export
  downloads the result table to Excel; Time filter changes displayed time
  range.

- **BSA Finder** — Technology filter; Area Criteria filter (FCC
  Compliance Area, Network Area, Decoded Market, BSA Region, KPI Region);
  "reset filters" button; Reference Date filter; Generate Report button
  produces a BSA Audit Report from the filtered criteria; Custom Criteria
  filters area (Antenna Latitude, Antenna Longitude, Antenna Range, TX
  Power, Network Band, Contains Repeater, PRS Bandwidth); map-based
  state/county selection that matches the result table.

- **CDR Dashboard** — CDR Raw Table is the default view; selectable view
  (Main columns / Subset of columns); row selection enables a Download
  button that downloads table data; Time filter changes the displayed
  time range.

- **Detailed Map View** — Reached by navigation from Position Finder,
  Accuracy Analysis (Detailed Analysis), or Ad hoc Accuracy Analysis (also
  from Position Finder-LBS / Ad hoc AA result tables via a "Detailed Map"
  button after a county filter is applied). Displays states/counties and
  boundaries accurately, with working zoom in/out. Has call filters
  (HorzError > 50m, Cell Points, Horizontal Error Distances) and a
  Reference Date calendar where only dates with BSA data are selectable.

- **KPI Distribution (+ LBS variant)** — Charts: Solution Source Results,
  ULPError/MLPError/SLGError/SLsError Pie Charts, TimeToFix for
  FINAL/INTERMEDIATE (Count/Percentage), Location Duration for
  FINAL/INTERMEDIATE (Count/Percentage), Call Duration Range
  (Count/Percentage). LBS variant charts: ULPErrorTag, MLPError,
  SLGErrorTag, SLsError Pie Charts, Location Duration (Count/Percentage).
  Filters: Time (date + TZ), Technology (LTE/5G, or LTE/5G/CDMA for LBS),
  Scope (E911Verizon/E911 LRA/Specific LRA — non-LBS only), Area Criteria
  (see common Area Criteria structure below), reset filters.

- **KPI Drilldown (+ LBS variant)** — "View in Position Finder" /
  "View in BSA Finder" navigation buttons; Export to Excel; drill-down
  Network level order: MCC > MNC > MarketID > TAC > CellID; BSA Region /
  KPI Region filters; Time (date + TZ), Technology, Scope, Area Criteria
  filters; Location Criteria filters (User Identity, Location Information,
  Network Information, Error types, Call Duration, Call Type — see
  Terminology for MLP- vs LS-prefixed field naming between the standard
  and LBS variants).

- **KPI Trending (+ LBS variant)** — Charts: ULPError Count Graph,
  MLPError Count Graph, Solution Source Percentage, PlaneType Count Graph,
  DL-Percentage, MLPRadius Average per MLPPosMethod, ELS and NextNAV Graph,
  ELS and NextNAV Percentage. LBS variant charts: ULPError Count Graph,
  MLPError Count Graph, PlaneType Count Graph. Filters: Time (date + TZ),
  Technology, Area Criteria, reset filters.

- **Performance Monitoring (+ LBS variant)** — Technology, Scope, Area
  Criteria filters; Time filter (TZ dropdown + calendar-based "OpenSearch
  capability date ranges"); Location Criteria search fields (User
  Identity, Location Information, Network Information, Error types, Call
  Duration, Call Type). LBS variant additionally has editable tables:
  MLPError Pie Chart, MLPError Count and Percentage Table, Failure
  Tracking - Percentage, CDF-LSAltUnc Vertical Uncertainty,
  CDF-LSRadiusCL68, LSAltUnc Percentiles/Ranges, LSRadiusCL68
  Percentiles/Ranges, and an editable "LSRadius and LSAltUnc Percentile"
  table (LSRadiusCL68/CL90/CL95 Percentile, LSAltUnc Percentile, with an
  "update" button) — see Business Rules for its refresh behavior.

- **Phase2 County Dashboard** — Search Criteria: State, County, Scope;
  Phase2 County Results table with selectable view (Main Columns / Subset
  of Columns); "Phase 2 Status" button toggles a county's status; Export
  downloads the list of Phase 2 counties; "Import excel" imports an
  updated file and reflects its statuses on the dashboard.

- **Position Finder (+ LBS variant)** — Technology, Scope, Area Criteria
  filters; Time filter (TZ dropdown + calendar-based OpenSearch capability
  date ranges); Location Criteria search fields; result tables (Position
  Finder Results, HorzError/VertError Percentiles for non-LBS); selectable
  view (Main Columns, 911 Transaction Columns, Drive Test Columns, Ad hoc
  Test Columns for non-LBS; All Columns/Subset of Columns for LBS);
  Export; "Change Status" button updates ActivationStatus
  Active/Inactive for records with the test call field = "true"
  (non-LBS only, per source); "Translogs" button downloads transaction
  details as a zip file, excluding records where DNCStatus = Unmatched;
  applying a county filter enables a "Detailed Map" button that navigates
  to Detailed Map View with matching data points.

- **PSAP Finder** — Search Criteria: Technology (LTE/5G/CDMA, filters the
  tvw index technology field), Time criteria (only available reference
  dates of the index selectable), Area criteria (All/no filter; FCC
  Compliance Area -> State/County; Decoded Market -> MarketId), FCC PSAP
  ID (filters the "FCC_PSAPId" index field), PSAP Name (wildcard text
  search against the PSAPName index field); Export to Excel; selectable
  view (All Columns / Subset of Columns).

- **Reporting Dashboard** — Scope, Reports, and Scheduled Reports areas.
  Scheduling flow: select report type, name, frequency/interval, time,
  toggle send-E-mail with a recipient from the E-mail Distribution List
  (managed on the Settings page), click Schedule; scheduled reports
  appear under Scheduled Reports and can be deleted (stopping further
  e-mail delivery). The Reports dropdown's available report list depends
  on the selected Scope: distinct sets exist for "E911 Verizon", "E911
  LRA", and "A selected LRA network" (which additionally requires picking
  a specific LRA Partner from a dropdown). Generated reports (manual or
  scheduled) appear in and are downloadable from the Archived Reports
  table. Exclusion filters (922 compliance test calls, Non 911 dialled
  digits, IMSI, WiFi, OTT, Roaming calls, calls under 30 seconds,
  Handset/Network, MLPRadius) exclude matching data from generated
  reports, with an "Exclusion Overview" tab in the output Excel and an
  "Add Detailed Tabs" checkbox controlling whether the exclusion tab is
  included at all.

- **RBAC** — Role-based access control enforced via Keycloak/SSO login
  ("Log in with single sign-on") into OpenSearch. Roles observed: admin,
  911AdminRole, LBSRole, 911Role — see Business Rules for the permission
  matrix.

- **Settings** — Known Locations (Add New Location with GTLon/GTLat/GTAlt;
  used by AAD to set a test call's location; supports update and delete);
  E-mail Distribution List (add/update/delete, with e-mail format
  validation); Report Settings (FCC Compliance Report Settings and BSA
  Audit Report Settings, each with numeric default/min/max values — see
  Business Rules) that are used when reports are generated.

## Terminology

- **AAD** — Accuracy Analysis Dashboard.
- **Adhoc AA / AdhocAD** — Ad hoc Accuracy Analysis dashboard.
- **BSA** — Used as a region/finder/report concept throughout (BSA
  Region, BSA Finder, BSA Audit Report, "BSA data" on the Reference Date
  calendar). Exact expansion not stated in source; treated as a domain
  term for a base-station/site-related area concept.
- **CDR** — Call Detail Record (CDR Dashboard, CDR Raw Table).
- **CDF** — Cumulative Distribution Function (used for Hor Error/Ver
  Error graphs and for LSAltUnc/LSRadiusCL68 graphs).
- **FCC** — Federal Communications Commission (FCC Compliance Area/Report,
  FCC PSAP ID).
- **KPI** — Key Performance Indicator (KPI Distribution, KPI Drilldown,
  KPI Trending, and "KPI Region" as a filter option).
- **LBS** — Location Based Services. Many dashboards have an "LBS"
  variant with a parallel field-naming convention using an "LS" prefix
  (e.g., LSLat, LSLon, LSAlt, LSPosMethod, LSRadius) instead of the
  standard "MLP" prefix (MLPLat, MLPLon, MLPAlt, MLPPosMethod, MLPRadius,
  MLPError) used on non-LBS dashboards.
- **LRA** — Appears as a Scope option ("E911 LRA", "A selected LRA
  network") and in report names (e.g., 50mTestCallReport_LRA). Represents
  an alternate data ownership/coverage scope to "E911 Verizon" that has
  its own set of "LRA Partners".
- **MLP** — Mobile Location Protocol-style field prefix used for
  location/error fields on non-LBS dashboards (MLPLat, MLPLon, MLPAlt,
  MLPRadius, MLPError, MLPPosMethod).
- **MSISDN / IMSI / IMEI** — Subscriber identity fields, grouped under
  "User Identity" in Location Criteria filters across dashboards.
- **PSAP** — Public Safety Answering Point (PSAP Finder dashboard, PSAP
  Name/FCC PSAP ID filters, PSAP-related reports).
- **Report Cycles** — Commonly used time periods surfaced by the AAD
  Time filter.
- **Reference Date** — A date filter used on BSA Finder and Detailed Map
  View; only dates that have associated BSA data are selectable.
- **Translogs** — A transaction-log export (delivered as a zip file)
  available from the Position Finder / Position Finder-LBS result table,
  restricted to records where DNCStatus is not "Unmatched".
- **DNCStatus** — A status field on call/transaction records; the value
  "Unmatched" excludes a record from the Translogs export.
- **ActivationStatus** — An Active/Inactive status settable on Position
  Finder records via the "Change Status" button, only for records whose
  "test call" field is "true".
- **Phase2 Status** — A per-county status field on the Phase2 County
  Dashboard, toggled via the "Phase 2 Status" button and importable via
  Excel.
- **E911 Verizon / E911 LRA / Specific LRA** — Scope filter options
  appearing across most dashboards, representing different data
  ownership/coverage scopes.
- **TZ options** — Default, Universal Coordinated Time (UTC), Pacific,
  Mountain, Central, Eastern — the standard set of time zone options in
  Time filter dropdowns across nearly all dashboards.
- **tvw index** — The underlying search index referenced by PSAP Finder
  filter descriptions (e.g., "filter the technology field of the tvw
  index", "PSAPName field of tvw index").
- **Keycloak / SSO** — Identity provider used for user/role management;
  users log into OpenSearch via "Log in with single sign-on".

## Business Rules

- On Performance Monitoring-LBS, values entered in the "LSRadius and
  LSAltUnc Percentile" table (LSRadiusCL68/CL90/CL95 Percentile, LSAltUnc
  Percentile) are **not preserved** and revert to their defaults upon
  page refresh. (Confirmed expected behavior per source note, not a
  defect.)
- Position Finder / Position Finder-LBS "Translogs" export only includes
  transaction details for records where DNCStatus is not "Unmatched";
  the downloaded data is placed in a separate file inside a zip file.
- Position Finder "Change Status" (setting ActivationStatus to
  Active/Inactive) can only be applied to records where the "test call"
  field is set to "true".
- KPI Drilldown (and LBS variant) Network drill-down level order is
  fixed: MCC > MNC > MarketID > TAC > CellID.
- Reporting Dashboard's available report list depends on the selected
  Scope: "E911 Verizon", "E911 LRA", and "A selected LRA network" each
  expose a distinct set of report types; "A selected LRA network" further
  requires choosing a specific LRA Partner from a dropdown before
  reports can be generated.
- Reporting Dashboard: unchecking "Add Detailed Tabs" before generating a
  report causes the Exclusion tab to be omitted from the generated Excel
  file entirely.
- PSAP Finder's FCC PSAP ID filter operates on the "FCC_PSAPId" field of
  the index; the PSAP Name filter is a wildcard text search against the
  PSAPName field of the index (not an exact match).
- RBAC permission matrix (as documented; note some source inconsistencies
  flagged in CADM-LPM-2808 and CADM-LPM-2809):
  - **admin**: Full access — create dashboards; change Position Finder
    Active/Inactive status; assign Known Locations; change Phase2 County
    status; access Settings; schedule and download reports; download
    Translogs; export any accessible row data; access all listed
    dashboards (Position Finder, KPI Drilldown, KPI Trending, KPI
    Distribution, Performance Monitoring, Ad hoc Accuracy Analysis,
    Accuracy Analysis, Reporting, Detailed Map, Phase2 County, BSA
    Finder, CDR); access the OpenSearch Management pages.
  - **911AdminRole**: Same as admin, plus can see any LBS data on LBS
    dashboards; but explicitly **cannot** access the OpenSearch
    Management pages.
  - **LBSRole**: Per source (CADM-LPM-2809, flagged as self-contradictory
    and pending clarification) — can create dashboards, download
    Translogs, export row data, and (per one statement) access "all LBS
    dashboards", while another statement in the same test case says the
    user cannot access "any of the lbs dashboard". The only unambiguous,
    non-contradictory statement is that LBSRole cannot access the
    OpenSearch Management pages. Do not treat the LBS-dashboard-access
    statements as reliable until clarified.
  - **911Role**: Can download Translogs in Position Finder, export
    accessible row data, and access Position Finder, KPI Drilldown, KPI
    Trending, KPI Distribution, Performance Monitoring, Detailed Map,
    Phase2 County, BSA Finder, and CDR dashboards. Cannot create
    dashboards, access Settings, download generated reports, access the
    OpenSearch Management pages, change Position Finder Active/Inactive
    status, change Phase2 County status, or access AAD, AdhocAD, or the
    Reporting Dashboard.
- Settings > Report Settings default values:
  - **FCC Compliance Report Settings**: Minimum Horizontal Error=67
    (Min=1, Max=99); Maximum Horizontal Error=90 (Min=1, Max=99); Minimum
    Call=200 (Min=1, Max=2000); Site Count Level 1=5; Site Count Level
    2=50; Cell Coverage Percentage=100; Site Coverage Percentage Level
    1=100; Site Coverage Percentage Level 2=80; Early Termination=30
    (Min=1, Max=120); County Exclusion List=empty (Min=0, Max=10 FIPS);
    Confidence Interval=5 (Min=0, Max=100).
  - **BSA Audit Report Settings**: Minimum Horizontal Antenna Range
    Outside of Acceptable Range=10; Maximum Horizontal Antenna Range
    Outside of Acceptable Range=10000; Minimum Vertical Position Outside
    of Acceptable Range=-100; Maximum Vertical Position Outside of
    Acceptable Range=2000; Minimum Antenna Height=0; Maximum Antenna
    Height=300; Cell position not acceptable for TAC=100000.
  - Modifying and saving Report Settings persists the new values and
    they are used by subsequent report generation; invalid input is
    rejected with an error message.

## Common Area Criteria filter structure (repeated across dashboards)

Most dashboards (KPI Distribution, KPI Drilldown, KPI Trending,
Performance Monitoring, Position Finder, PSAP Finder, and their LBS
variants) share a common "Area Criteria" filter shape, though the exact
sub-fields offered vary slightly per dashboard:
- **FCC Compliance Area** — State, County, and (on some dashboards)
  Cellular Market Area (Top 50 CMAs, Top 25 CMAs, Specific CMA) and/or
  Monitoring Region / Top Cellular Market Area.
- **Network Area** — MCC, MNC, TAC, Cell id, Hex Cell Id (subset varies
  per dashboard).
- **Decoded Market** — Market id, Cell id, Sector Id.
- **KPI Region**
- **BSA Region**

## Known open questions / follow-ups for future runs

- CADM-LPM-2809 (RBAC:: Newly added) needs author clarification: which
  role's credentials should actually be used to log in (LBSRole_user or
  911AdminRole_user), and whether LBSRole can or cannot access LBS
  dashboards.
- CADM-LPM-2810's title embeds a reference to an older/different test
  case ID (CADM-LPM-2006); worth confirming with the test author whether
  this was an intentional cross-reference or a stale rename artifact.
