# Security

Do not track a person without informed authorization; ownership of a device is not permission to track its carrier. Visible enrollment, explicit per-recipient resource/precision/duration grants, separate private history, immediate future-access revocation, anti-stalking safeguards, scoped device credentials and no anonymous protected access. Use TLS, audited crypto, local encryption, encrypted backups and minimized logs. End-to-end private vault and server-assisted processing are distinct modes.

Report security problems to GoreeCloud Support, as described under [Report a problem](#report-a-problem). Do not submit actual personal locations, credentials or private endpoint information in public issues. The [threat model](docs/THREAT-MODEL.md) says what is covered and what is still open. No server or app exists yet.

The rules in `engine/sharing.codi` refuse by default. `tests/broken_rules.py` removes them one at a time and fails if no test notices. That shows that the tests cover the rules; it is not an outside security review.

## Report a problem

Security problems in Locations go to **GoreeCloud Support**, like those of every GoreeCloud product. Please don't open a public issue.

1. Open the [private form](https://github.com/GoreeCloud/support/security/advisories/new). Only GoreeCloud can read what you write there. You need a GitHub account.
2. Write "Locations", and the version or the commit.
3. Say what happens and how to make it happen again. Leave out passwords, keys and personal data, yours and those of other people.

Support has no server of its own yet. Until it has, this form on GitHub takes its place.

Internal document revision: rev.3
External document version: not assigned
Last edited: 2027-01-02T02:43:24+00:00
