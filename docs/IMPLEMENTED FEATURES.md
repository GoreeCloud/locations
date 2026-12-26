# Implemented features

What exists is a library of decisions, tested on Linux. There is no server, storage, app, map, sign-in or network code, so nobody can use it to share a location yet.

| Capability | Evidence |
| --- | --- |
| Coordinates are read and kept exactly, to about one centimetre. A point outside the Earth can not be made | `engine/geo.codi` |
| Distances on a ball with the mean radius of the Earth | 20,064 pairs agree with two formulas in Python to 0.001 mm (`tests/distances.py`) |
| A fixed grid for rough locations, with cells that stay wide enough toward the poles | `engine/geo.codi` |
| A report is kept only if it comes from an enrolled device, for itself, with a possible time, place and accuracy | `engine/observation.codi` |
| The same report sent twice is stored once. The same identifier with other content is a clash and changes nothing | `engine/observation.codi` |
| Sharing for one viewer at a time: exact, about 1 km or about 11 km, live only or with a look back, with or without an end | `engine/sharing.codi` |
| Ending a grant, by either side. It shows nothing from then on, also not of the past | `engine/sharing.codi` |
| A list for each person of everybody who can see them now | `engine/sharing.codi` |
| Children's accounts: guardians named by whoever keeps the server, always visible to the child, never for an account that exists already. They end at the 18th birthday or earlier | `engine/sharing.codi` |
| Hidden places, pauses, and one chosen device that speaks for a person | `engine/sharing.codi` |

## Known limits
- A distance can be off by about 0.6 %, because the Earth is not quite a ball.
- Hidden places take away more than was asked for: whole steps of about 550 m, plus the device's own inaccuracy.
- With an exact view and a look back, a viewer sees where a track stops and starts again near a hidden place. The grid keeps that from drawing a circle around a home, but it does not hide that there is something.
- What a viewer already saw can not be taken back.
- The decisions trust the time and the name of the viewer that they are given. The server that will prove both does not exist yet.
- A wrong day of birth of a child can not be corrected. The keeper can only end the child's account early.
- The distance from UTC on the 18th birthday is given when the account is made. If a country changes its clocks until then, the end can be off by that much.
- Cells narrower than half their height occur beyond 88 degrees north and south.

Internal document revision: rev.3
External document version: not assigned
Last edited: 2026-12-26T23:23:36+00:00
