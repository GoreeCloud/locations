# GoreeCloud Locations

*Your people. Your places. Your devices. Your world.*

GoreeCloud Locations is a planned native, self-hosted and privacy-first location platform combining personal timelines, consensual family location sharing, owner-authorized device recovery, and GPS/vehicle telemetry.

**Status: in development.** There is a tested core, and nothing to install yet: no server, no app, no release and no operating service. See [what is implemented](docs/IMPLEMENTED%20FEATURES.md).

## What is here
The core is written in [Codi](https://github.com/GoreeCloud/codi), in `engine/`:

| File | What it decides |
| --- | --- |
| `geo.codi` | Exact coordinates, distances, and the fixed grid behind rough locations |
| `observation.codi` | Whether a device's report may be kept, and what happens when it is sent twice |
| `sharing.codi` | Who may see where somebody is, how exactly and for how long. The answer is no unless that person said yes, or is a child with a guardian |

To run the tests, build Codi at the revision named in `.github/workflows/core.yml`, then:

```sh
codi test engine/geo.codi --check-memory
codi test engine/observation.codi --check-memory
codi test engine/sharing.codi --check-memory
codi build engine/measure.codi -o measure && python3 tests/distances.py ./measure
python3 tests/broken_rules.py codi
```

The last one removes one safety rule at a time and expects a test to fail. Tested on Linux only. Every person, place and device in the tests is made up.

## Planned scope
- Native Android and iOS clients; Linux, Windows, macOS and wearable companions; separately hosted web interface.
- Private history, trips, visits, geofences, consent-scoped circles, offline recording, portable imports/exports, hardware gateway and optional intelligence.
- Independent operator-controlled hosting; explicit user/device enrollment, no public registration by default, no automatic access to any other installation.
- No covert tracking, advertising, paywalls or compulsory AI. Core functions work without AI.

See [implemented](docs/IMPLEMENTED%20FEATURES.md) and [planned features](docs/PLANNED%20FEATURES.md), [roadmap](docs/ROADMAP.md), [objectives](docs/COMPETITIVE-OBJECTIVES.md), [architecture](docs/ARCHITECTURE.md), [integrations](docs/INTEGRATIONS.md), [security](SECURITY.md), [upstream audit](docs/IMPORTS.md) and [changes](docs/CHANGELOGS.md).

Original project material: AGPL-3.0-or-later, see LICENSE. No third-party engines or assets are included. Component licenses and data attribution will be verified before reuse. No trademark license is implied.

Internal document revision: rev.3
External document version: not assigned
Last edited: 2026-12-26T22:42:23+00:00
