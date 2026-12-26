# Integrations

None is implemented. This is what each one will be asked to do, and what holds until then.

| System | Intended use | State |
| --- | --- | --- |
| GoreeCloud Identity | Sign-in and proof of who is asking. Accounts are made by an administrator, never by sign-up | Not connected. The core takes a proven name as input. Later Identity also has to say which accounts are children's, and that has to be fixed when the account is made |
| GoreeCloud Mesh | Scoped actions and events for other apps, only for what a person allowed | Not connected |
| GoreeCloud UI | All screens, after the founder approved their drawings | No screen exists |
| Open Sync | Moving a person's own data between their devices | Not connected |
| Wardveil | Security evidence for every release | Not assessed |
| GoreeShield | Privacy controls and consent | Not connected. The sharing rules in `engine/sharing.codi` are the product's own |
| GoreeCloud Maps | Map drawing, routes, search and offline maps. Locations draws no maps of its own | Not connected |
| GoreeCloud Family | Household records. Being family gives nobody a view, and a family record never makes somebody a guardian | Not connected |
| Traccar, OwnTracks, Dawarich | See the [upstream audit](IMPORTS.md) | Nothing imported |

An outside installation uses its own addresses and accounts. No GoreeCloud address is built in.

Internal document revision: rev.2
External document version: not assigned
Last edited: 2026-12-26T22:42:23+00:00
