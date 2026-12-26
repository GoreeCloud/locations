# Security

Do not track a person without informed authorization; ownership of a device is not permission to track its carrier. Visible enrollment, explicit per-recipient resource/precision/duration grants, separate private history, immediate future-access revocation, anti-stalking safeguards, scoped device credentials and no anonymous protected access. Use TLS, audited crypto, local encryption, encrypted backups and minimized logs. End-to-end private vault and server-assisted processing are distinct modes.

Report suspected vulnerabilities privately via repository security reporting where available; do not submit actual personal locations, credentials or private endpoint information in public issues. The [threat model](docs/THREAT-MODEL.md) says what is covered and what is still open. No server or app exists yet.

The rules in `engine/sharing.codi` refuse by default. `tests/broken_rules.py` removes them one at a time and fails if no test notices. That shows that the tests cover the rules; it is not an outside security review.

Internal document revision: rev.2
External document version: not assigned
Last edited: 2026-12-26T22:21:19+00:00
