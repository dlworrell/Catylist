# ADR-0020: Passkey-Signed Omnibus Approval

Status: Proposed
Owner: Catylist
Date: 2026-12-23
Decision authority: Donovan Worrell
AI-assisted drafting: Claude; no independent review asserted (ADR-0007 §2.6).
Acceptance: merging this record while it says Proposed does not accept it. It
is accepted when the owner merges a change that sets Status to Accepted.
Would amend, once accepted:
[ADR-0016](ADR-0016-owner-approved-omnibus-merges.md) rule 2 (merging the
omnibus is no longer enough on its own) and rule 6 (what a re-run needs)
Builds on: [ADR-0000](ADR-0000-catylist-code-of-conduct.md),
[ADR-0006](ADR-0006-default-branch-protection-and-signed-commits.md),
[ADR-0010](ADR-0010-ring-0-input-gate-and-trust.md),
[ADR-0013](ADR-0013-daily-fitment-and-release-branches.md),
[ADR-0017](ADR-0017-omnibus-approval-of-ring-0-pull-requests.md)

## Context

Under ADR-0016 the owner approves a batch of pull requests by merging one
omnibus pull request. The executor confirms who approved it by reading the
GitHub login that merged it. GitHub signs that merge commit with GitHub's own
key, so the signature shows that GitHub made the merge for that account. It
does not show that the owner was there.

That matters because more than the owner acts as that account. Agent sessions
the owner has connected open pull requests as `dlworrell`; AEMS #249 and
Rocket_demo #27 and #28 are examples. Law 4 forbids an agent to approve its
own work, but nothing technical separates a merge by the owner from a merge by
a tool holding the owner's access, or by someone with a stolen session.

The owner approves from an iPhone, and asked to sign each pull request
individually using the phone's passcode. A passkey does this. Its private key
is held by the owner's devices and passkey provider, never by GitHub or an
agent. The phone uses it only after Face ID, Touch ID or the device passcode,
and it signs exactly the data it is given. The passcode and biometric data
never leave the phone.

## Decision

1. **An omnibus needs two approvals from the owner:** a passkey signature for
   its entries, and the merge ADR-0016 rule 2 already requires. Neither is
   enough alone. ring-0 merges nothing until both are verified.
2. **Each pull request is signed individually by default.** One Face ID or
   passcode check signs one entry. For a large batch the manifest may set
   `"approval": "batch"`, where one signature covers every entry. The page and
   ring-0's comment state the mode before the owner merges.
3. **What is signed.** For each signature ring-0 issues an *approval
   statement* and records it in `ring0/ledger`. It holds the omnibus pull
   request and its head commit; the manifest's id and SHA-256; the repository,
   pull request number, base and head commit of the entry, or of every entry
   in batch mode; a random 32-byte nonce; and an expiry 24 hours after issue.
   The passkey challenge is the SHA-256 of a fixed version label followed by
   the statement in canonical JSON. A signature is therefore useless for any
   other commit, pull request, manifest or request.
4. **How the owner signs.** ring-0 comments on the omnibus pull request with a
   link to the approval page. The page shows each entry's title, commit and
   checks. The owner approves each one, copies the result, and pastes it as a
   comment on the omnibus pull request. The result is not secret. The page has
   no login and holds no token.
5. **ring-0 verifies before the owner merges.** It replies with the entries it
   read from the verified statements, and posts the check
   `omnibus/owner-passkey` on the omnibus head commit. That reply comes from
   the ledger, not from the page, so the owner can catch a page that displayed
   one thing and requested a signature for another.
6. **The executor verifies again and fails closed.** After the merge, and
   before merging the first entry, it checks the signatures for all entries.
   For each it requires:
   - a statement ring-0 issued, unexpired, matching the approved manifest;
   - a credential listed in the registry (rule 7);
   - type `webauthn.get`, the exact challenge and origin, no cross-origin use,
     and the hash of the expected relying party ID;
   - the user-present and user-verified flags. A signature without user
     verification is refused, because some browser settings can skip it;
   - a valid ES256 signature, checked with the runner's OpenSSL. No
     cryptography is written for this.

   One missing or invalid signature refuses the whole omnibus, and nothing
   merges. ADR-0016 rule 3 then applies to each entry as before. A re-run
   accepts the same signatures until they expire; after that, new statements
   are issued and signed.
7. **Registered passkeys.** AEMS `config/owner-passkeys.json` lists each
   credential's ID, public key and label. The executor reads it from AEMS
   `main`. The first passkey is enrolled by a pull request the owner merges
   after comparing the key fingerprint shown on the phone with the one in the
   file. Later additions and removals must also be signed by a passkey already
   listed. At least two are enrolled before enforcement, on separate devices
   or providers, so losing one does not lock the owner out.
8. **The approval page is a trust boundary.** It is a static page built from
   AEMS `main`, on a host name used for nothing else, because a passkey is
   bound to its host and any page on that host could ask for a signature. It
   loads no third-party script and sets a strict content security policy.
9. **Agents never take part in signing.** An agent may write the manifest. It
   may not enroll a passkey, operate the approval page, or ask the owner for a
   passcode. A request for the passcode in a chat, comment or web page is
   always illegitimate.
10. **It applies equally to every governed repository.** The rule is the same
    for every repository the inventory lists as `project-owned` or
    `organizational`, whatever its class: authority, control-plane, product,
    experimental or organizational. No repository opts out, sets a weaker mode
    or gets a different start date; enforcement turns on for all of them at
    once. A repository added later is covered from the day it is classified.
    The only exception is a waiver ADR under Law 2, with an owner, a reason
    and an expiry date. External-reference repositories are not governed and
    are not affected.

## Limits

This record does not claim more than it delivers:

- **It covers omnibus merges only.** A pull request can still be merged
  directly on GitHub by anyone holding the owner's access. Requiring a passkey
  there needs a required check in every repository's ruleset, and a separate
  decision.
- **It does not stop an administrator.** Someone with full control of the
  owner's GitHub account could change the workflow, the registry or ring-0's
  environment. Those changes are visible in history, not prevented.
- **Face ID and passcode look the same.** The signature proves the phone
  verified its user, not which method was used. Someone holding the unlocked
  phone and its passcode can approve.
- **Synced passkeys follow the owner's passkey provider account,** such as
  iCloud Keychain, so that account's security matters too. They may report a
  signature counter that is always zero, so the counter is not relied on.
- **It is not a commit signature.** It proves approval of a commit. Commit
  signing under ADR-0006 is unchanged.

## Decisions left to the owner

| Question | Recommendation |
|---|---|
| Host name for the approval page | A new name such as `approve.just-a-geek.com`, on GitHub Pages. Not `dlworrell.github.io`, which other project pages can share, and not the main website. Changing the name later means enrolling again. |
| Second passkey | A hardware security key, or a device outside the first passkey's sync account |
| Default mode | Individual, as rule 2 says |

## Rollout and recovery

1. **Build in AEMS,** in report-only mode. Results are recorded and nothing is
   refused. Tests cover every refusal in rule 6, plus a replayed signature, a
   moved head commit, an unlisted credential and a missing entry. The ring-0
   sweep must recognise a pasted approval so that it is not hidden under
   ADR-0010. Comment text is untrusted input and is never passed to a shell.
2. **Enroll two passkeys** and confirm signing works from the GitHub iPhone
   app and from Safari.
3. **Trial on `ruleset-sandbox`:** one omnibus that must merge, and one
   refused for each class in rule 6. Record the results in the ledger.
4. **The owner turns on enforcement** in `config/omnibus.json` by a separate
   pull request, for every governed repository at once.

If a passkey is lost, the owner signs with the second one and removes the lost
one. If both are lost, or the page is down, omnibus merges stop, but the owner
can still merge each pull request directly and enroll again. Turning
enforcement off is a reviewed pull request that takes effect when it reaches
AEMS `main`.

## Alternatives considered

- **Lock the GitHub app with Face ID.** Worth doing now and needs no code. It
  protects one app on one phone, covers opening the app rather than each pull
  request, and leaves no evidence the executor can check.
- **Give an agent or workflow the passcode.** Rejected. It would expose the
  phone and prove nothing about who approved.
- **A personal SSH or GPG key on the phone.** Gives a true commit signature,
  but needs another app and a signing step for every commit, and does not by
  itself show what was reviewed.
- **Required reviewers on a GitHub environment.** Simple, but the approval is
  a click by the same GitHub account, so it has the same gap.
- **A server that receives signatures.** Removes the copy and paste, but adds
  a service, a token and a new target. It can be reconsidered if pasting
  proves a burden.

## Consequences

- Holding the owner's GitHub access is no longer enough to approve an omnibus.
  The owner's passkey is needed too.
- Each approval leaves evidence that anyone can check against the public key,
  tied to one commit.
- Approving takes longer: one check per pull request, one paste and one merge.
- AEMS gains a page, a credential registry and verification code to maintain.
- The Code of Conduct does not change. This strengthens how Law 4 is enforced.

## Authority and affected repositories

- **Catylist** owns this decision.
- **AEMS** owns the implementation: `scripts/omnibus_merge.py`,
  `config/omnibus.json`, the registry, the page and the ring-0 sweep.
- **`ruleset-sandbox`** hosts the trial.
- **Every governed repository** is bound equally (rule 10). None needs a file
  change, because the check runs once in AEMS for entries from all of them.

## Related documents

- [W3C Web Authentication Level 3](https://www.w3.org/TR/webauthn-3/), §7.2
  (verifying an assertion) and §13.4.3 (challenges)
- [Apple: About the security of passkeys](https://support.apple.com/102195)
- AEMS `docs/engineering/omnibus-merge.md`

## Revision history

- 2026-12-23: Proposed.
