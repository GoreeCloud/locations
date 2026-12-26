# Upstream audit

No outside code, data or artwork has been imported. This page records what was examined on December 26, 2026, through the GitHub interface of each project: exact revisions, licenses, published advisories and size. No upstream code was built or run, so this is not a security review of any of them.

| Project | Release and commit | License | Observed |
| --- | --- | --- | --- |
| [Traccar](https://github.com/traccar/traccar) | v6.18.1, `2129b16ddc61affe39c923c2918a968ff0c11726` | Apache-2.0 | 273 protocol decoders and 335 decoder tests. 18 published advisories; the version ranges of all of them end before this release |
| [Dawarich](https://github.com/Freika/dawarich) | 1.26.4, `56d74c9f41963f6717e1e9dc6a298b0c8e087603` | AGPL-3.0 | A Rails application. 8 published advisories, 7 of them from today, 4 critical. For GHSA-3h83-98fx-xq46 no fixed version is named |
| [MapLibre GL JS](https://github.com/maplibre/maplibre-gl-js) | v6.23.1, `4598385389ccba024dff049ff39e7925ae555e29` | BSD-3-Clause, with notices for older Mapbox code | 18 direct dependencies. One critical advisory, fixed in 6.4.1 |
| [MapLibre Native](https://github.com/maplibre/maplibre-native) | android-v13.8.1, `0e98316e4da449236147ed563e61593661fe83f7` | BSD-2-Clause | No published advisory |
| [OwnTracks Recorder](https://github.com/owntracks/recorder) | 1.0.7, `86b5b7c992665b37689dae01fcd65c1f3a2156ba` | GPL-2.0-or-later | 5 published advisories. Two high ones name 1.0.7 itself as affected and a later version as fixed, but 1.0.7 is the latest release |
| [PostGIS](https://github.com/postgis/postgis) | Not pinned | GPL-2.0 by GitHub's detection | Decided with the storage design |

## Decisions
- **The core is original.** What it needs is small, and the published faults of the two tracking servers lie mostly in accounts, web pages and imports, which would come along with them. Nothing of theirs was read into this code.
- **Traccar stays a candidate for hardware trackers only.** Its decoders are the valuable part. It would run as a separate program with no accounts of ours and no way to our history.
- **Dawarich is not planned as an engine.** It is a whole application, and the part we need is history rules.
- **OwnTracks Recorder is not a candidate now.** Its latest release has known high faults. Reading the OwnTracks message format is a separate question.

## Before anything is imported
Pin the commit, check every file's license and the full set of dependencies, look for advisories again, build and run it in isolation, keep notices and source duties, and record the way back. A separate process does not remove license duties. Never use public map tile servers in bulk. No proprietary Life360 or Apple code, and no way around a finding network.

Internal document revision: rev.2
External document version: not assigned
Last edited: 2026-12-26T22:21:19+00:00
