# Threat model

Who could misuse a location, and what stops them. "Core" means built and tested in `engine/`. "Open" means that nothing protects against it yet, so the product must not be used with real people before it is closed.

The most likely attacker is not a stranger. It is somebody in the same household, with the same devices, who can put pressure on a person.

| Who, and what they try | Answer | State |
| --- | --- | --- |
| A family member looks without having been allowed | Nothing is shown without a grant from the person who is seen | Core |
| Somebody gives a grant in another person's name | Only the person who is seen can give one | Core; proof of who is asking is open |
| Somebody holds the phone for a minute and shares with themselves | A notice on every device of the person, a list of all grants that is always visible, a reminder from time to time | Open |
| Somebody is pressed into sharing | Pausing and ending are always possible. A viewer gets no reason, so hidden, paused, ended and "no signal" look the same | Core; how the screens say it is open |
| A viewer watches for a long time to find a home or a school | Hidden places in grid steps; rough views by cell and quarter of an hour | Core; an exact view with a look back still shows that a gap exists |
| A viewer keeps what they saw | It can not be taken back. The screens must say so before sharing | Open |
| The person who runs the server reads the database | An administrator gets no view through the product. Somebody who controls the machine can still read what is not encrypted for its owner | Open; the private vault is planned |
| A former member or an ended session keeps a live stream | Every message has to ask `shown` again, with the current time | Core decides; streams do not exist |
| A device reports for another one, or a removed one goes on | Both refused | Core; proof of the device is open |
| False positions are sent on purpose | Impossible values are refused. A believable lie from the person's own device can not be recognized | Accepted limit |
| A device is hidden in somebody's bag or car | Tracking a person is not a use of this product. Trackers need their own protection before they are supported | Open; blocks M06 and M09 |
| A crafted import or tracker message attacks the server | Read as data only, with limits, in a separate program | Open; blocks M04 imports and M05 |
| A message, an export, a map request or a log tells a place | They have to use the same way out, and logs hold no positions | Open |
| An erased history comes back from a backup | Erased periods are remembered and applied again after a restore | Open |

Whether and how a parent may see a child who did not agree is not decided here. The core has no exception for it.

Internal document revision: rev.1
External document version: not assigned
Last edited: 2026-12-26T22:22:20+00:00
