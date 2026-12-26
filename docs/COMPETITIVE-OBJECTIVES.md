# Competitive objectives

Build an independently hosted location system integrating the useful lawful capabilities of Life360, Dawarich, Google Maps Timeline, Apple Find My and Traccar, without copying proprietary code or brands. Improve ownership, portability, offline continuity, visible uncertainty, battery use, duplicate handling and granular consent. Measured comparisons remain future work.

Own original domain, orchestration, native experience and privacy model; reuse qualified interoperable engines when justified. Use first-party components and Codi where qualified; temporary fallbacks must have explicit migration gates. Maps owns cartography and routing, Locations owns location history and telemetry. Maintain permission boundaries across all integrations.

Acceptance targets: durable acknowledged records; idempotent retry; 24-hour offline queue recovery; no cross-user leakage in defined negative tests; timely revocation; clear stale/accuracy labels; defined battery and latency benchmarks; accessible native clients; encrypted restore; independently configured installation. Repeated reports and the refusals of the sharing rules are tested in the core. No other target is reached, and none is measured in a running system.

## What the published faults of others teach
Checked on December 26, 2026. These are lessons for tests, not claims that this product is safer.

| Fault elsewhere | Answer here |
| --- | --- |
| Dawarich: live family updates could show places inside a privacy zone ([GHSA-pf8f-p36x-2cg8](https://github.com/Freika/dawarich/security/advisories/GHSA-pf8f-p36x-2cg8)) | One way out for every view. Live, look back and all three precisions are tested with a hidden place |
| Dawarich: administrators who were switched off kept their rights ([GHSA-g7w3-486w-j9wv](https://github.com/Freika/dawarich/security/advisories/GHSA-g7w3-486w-j9wv)) | An administrator has no view to lose. Tested in the core; the server has to follow |
| Dawarich: public default administrator password and shared default signing key ([GHSA-6rcw-6vp7-xgqj](https://github.com/Freika/dawarich/security/advisories/GHSA-6rcw-6vp7-xgqj), [GHSA-3h83-98fx-xq46](https://github.com/Freika/dawarich/security/advisories/GHSA-3h83-98fx-xq46)) | Requirement for the server: no default secret; it does not start without its own |
| Dawarich: an import could run code ([GHSA-3589-7h9w-fr6h](https://github.com/Freika/dawarich/security/advisories/GHSA-3589-7h9w-fr6h)) | Requirement for imports: read data only, never objects |
| Traccar: SQL injection by a signed-in user, media without sign-in ([GHSA-jx5h-fxhc-cc9w](https://github.com/traccar/traccar/security/advisories/GHSA-jx5h-fxhc-cc9w), [GHSA-w59q-j9pg-pw7x](https://github.com/traccar/traccar/security/advisories/GHSA-w59q-j9pg-pw7x)) | Identifiers hold only letters, digits, `-` and `_`. The server uses bound parameters and checks every path |

Internal document revision: rev.2
External document version: not assigned
Last edited: 2026-12-26T22:21:19+00:00
