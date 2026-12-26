# Threat model

Who could misuse a location, and what stops them. "Core" means built and tested in `engine/`. "Open" means that nothing protects against it yet, so the product must not be used with real people before it is closed.

The most likely attacker is not a stranger. It is somebody in the same household, with the same devices, who can put pressure on a person.

| Who, and what they try | Answer | State |
| --- | --- | --- |
| A family member looks without having been allowed | Nothing is shown without a grant from the person who is seen. The only exception is a guardian of a child's account | Core |
| Somebody gives a grant in another person's name | Only the person who is seen can give one | Core; proof of who is asking is open |
| The guardian rule is used to watch an adult | Only the person who keeps the server can set up a child's account, and only when it is made. An account that exists can not be turned into one, and one that ended can not go back. It ends by itself at 18. Everybody sees the full list of who can see them | Core; showing on the screens that an account is a child's, and that its list is always one step away, is open |
| A child is watched in secret | The list of viewers always names every guardian, and nothing from before a guardian was named is shown | Core; telling the child at that moment is open |
| A guardian passes on what they see, or was the wrong person to name | The keeper can end it at once. What was seen can not be taken back | Core for ending; the rest is an accepted limit |
| Somebody holds the phone for a minute and shares with themselves | A notice on every device of the person, a list of all grants that is always visible, a reminder from time to time | The list is in the core; the rest is open |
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

## Children
Decided by the founder on December 26, 2026: a parent may see a child who did not agree, only for children's accounts that he set up, and always visibly to the child. In the core that means:

- The keeper of the server sets up the account as a child's account and names each guardian. Keeping the server gives no view by itself.
- A guardian sees the exact place of one device. A pause or a hidden place of the child does not hold for a guardian. It does hold for everybody else.
- The child sees every guardian in the list of viewers. Nobody else gets that list.
- It ends by itself when the child turns 18, at the first moment of that day. The keeper can end it earlier. Either way all guardians lose their view, also of the past, for good. The child can see the date beforehand.

The end was decided by the founder on the same day. The keeper gives the day of birth once, when the account is made. Only the moment of the 18th birthday is kept, and nothing can move it later. A wrong day of birth can therefore not be corrected, only ended early, so the screen has to ask twice.

The core trusts the clock of the server. What the law of a country asks for is not decided here. Whoever installs this elsewhere has to check that.

Internal document revision: rev.3
External document version: not assigned
Last edited: 2026-12-26T23:23:36+00:00
