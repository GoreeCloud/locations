# Planned features

Nothing on this list is finished. What exists is in [implemented features](IMPLEMENTED%20FEATURES.md).

## Next, in this order
1. **Storage and a server** (M01): the core's decisions in front of a database. Accepted when an acknowledged point survives a restart, a repeated one is stored once, and a stranger, another member and an administrator each get nothing.
2. **Geofences** (M03) with a dead band and a minimum stay, so that a jumping position does not send messages. A message must obey the same sharing rules.
3. **A privacy ledger**: each person sees who looked at what, and when.
4. **Telling a child** on their own device when a guardian is named or removed, in words that a child understands.
5. **Exceptions to a hidden place**, for example so that the household sees when somebody is home.
6. **Erasing and keeping periods**, also in copies and backups.

## Later
- Live positions with age, accuracy, battery and connectivity; opt-in, time-bounded, revocable sharing; family/travel circles, safe arrival, voluntary check-ins.
- Private daily/monthly/yearly timelines, visits, transport modes, replay, corrections, heatmaps, statistics, annotations, imports/exports (GPX, GeoJSON, KML, CSV/JSON, supported Timeline and tracker archives).
- Atlas geographic workspace, Location Fusion, Adaptive Sampling, Privacy Lens, Location Health/Confidence, Journey Vault, Journey Guardian, Capsules, Replay, Privacy Ledger, Offline Continuity and Location Integrity.
- Owner-authorized phones, computers, compatible BLE/UWB/GPS items, last-known, separation and lost-device workflows. FindMesh is gated research, not a proprietary finding network.
- GPS gateways, read-only telemetry/OBD-II where supported, vehicle trips, mileage, parking, driving estimates and reports.
- Geofences (circle/polygon/corridor/scheduled) with hysteresis, dwell, deduplication and scoped events.
- Optional AI for authorized own history and diagnostic summaries; no essential AI dependency.
- Native clients, separately scoped admin/gateway/tracker, independent web/PWA, CLI/TUI, API, SDK and stateless MCP.
- Searchable settings, accessibility, support, feedback, version/build and license information.

Safety alerts and experimental collision inference are not emergency dispatch or guaranteed rescue. No covert tracking, hidden enrollment or unrestricted AirTag access.

Internal document revision: rev.3
External document version: not assigned
Last edited: 2026-12-26T22:42:23+00:00
