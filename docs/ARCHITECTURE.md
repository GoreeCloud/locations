# Architecture

Planned modular monolith: native/web clients -> authenticated API -> location ingestion and domain modules -> durable spatial storage and outbox -> permission-scoped projections/events. Isolate protocol adapters; preserve raw sources separately from derived journeys and corrections. Candidate DB PostgreSQL/PostGIS, encrypted local SQLite, native map renderer and independently configured Maps service. The core is written in Codi, the first-party language. Codi also has HTTP, PostgreSQL and SQLite libraries, so the server is planned in Codi as well; another language covers a gap only if one is proven, and the gap is reported to Codi. Kotlin/Compose Android, SwiftUI iOS, Qt Quick Linux, qualified desktop and React/TypeScript web as appropriate. The core is tested; no engine, database or service is chosen or verified.

Independently qualify GC UI, Mesh, Identity, Open Sync, Wardveil, GoreeShield and optional AI. Use scoped identities, API versioning, least privilege and fail-closed configuration. Separate user/admin/tracker/gateway privileges; no blanket administrator access to location history. No hardcoded live endpoints.

## The core
`observation.admit` is the only way in and `Sharing.shown` the only way out. Both work on values and do no input or output, so they can be tested completely and used by a server, an app and an import alike.

- **Private fields.** A point outside the Earth, an observation that was not checked and a grant that its owner did not give can not be made in another file.
- **One value for all decisions of a person.** Grants, hidden places, pauses and the chosen device come together. A caller can not forget one of them.
- **One exception, in one place.** Administrators and device owners have no rule that could let them through. A guardian has: only for an account that was made as a child's account, by the person who keeps the server. No function turns another account into one. Storage has to keep that mark unchangeable as well.
- **Rough means a grid and a clock.** A rough view tells the cell somebody was in at the end of each quarter of an hour. Added noise would average out, and a cell that changed at once would tell the moment somebody crossed its edge.
- **Hidden stays hidden.** When the latest point is hidden, a live view shows nothing instead of the last visible point.

## Engines
| Engine | Answer today | Checked again when |
| --- | --- | --- |
| Traccar (Java) | Not imported. The core does not need it. Candidate for a separate, isolated program that speaks to hardware trackers | M05 starts |
| Dawarich (Ruby) | Not imported. Its history rules are written new in Codi | M04 imports start; then only file formats, from their public descriptions |
| PostgreSQL with PostGIS | Candidate for storage. A first version may need no PostGIS, because the core has its own distances | The storage design of M01 |
| MapLibre | Belongs to GoreeCloud Maps, not here | Maps offers a view |

Internal document revision: rev.3
External document version: not assigned
Last edited: 2026-12-26T22:42:23+00:00
