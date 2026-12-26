# ADR-0020: Passkey-Signed Omnibus Approval

Status: Accepted
Owner: Catylist
Date: 2026-12-23
Decision authority: Donovan Worrell
AI-assisted drafting: Claude; no independent review asserted (ADR-0007 §2.6).
Acceptance: by the owner's merge of
[Catylist #98](https://github.com/dlworrell/Catylist/pull/98).
Takes effect: in the steps under Rollout and recovery. Until rollout step 1 is
released, omnibus pull requests stay in AEMS under ADR-0016 as before. Until
the owner completes step 4, a missing signature is reported but does not stop
a merge.
Amends:
[ADR-0016](ADR-0016-owner-approved-omnibus-merges.md) rules 1, 2 and 4 (the
omnibus, its approver list and its approval record move from AEMS to
Catylist; merging the omnibus is no longer enough on its own) and rule 6
(what a re-run needs); and
[ADR-0017](ADR-0017-omnibus-approval-of-ring-0-pull-requests.md) rule 5, where
it names AEMS `dev-daily` as the approval branch
Amended by: [ADR-0021](ADR-0021-authenticator-code-omnibus-approval.md) (the
authenticator code is the main method; the passkey and its page are deferred)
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

ADR-0016 also keeps the omnibus and its approver list in AEMS, so the
repository that carries out merges also decides who may approve them. The
owner has directed that approval belong to Catylist, the head of the program.
That matches the authority chain in
[ADR-003](ADR-003-authority-chain.md): Catylist decides, and AEMS enforces.

## Decision

1. **An omnibus needs two approvals from the owner:** a passkey signature for
   its entries (or, as a backup, an authenticator code under rule 9), and the
   merge ADR-0016 rule 2 already requires. Neither is enough alone.
   ring-0 merges nothing until both are verified.
2. **Approval is kept in Catylist.** Catylist holds everything that decides
   an approval, under `approvals/`:

   | Path | Holds |
   |---|---|
   | `approvals/omnibus/<id>.json` | The manifests. An omnibus pull request is opened in Catylist and merged into its `dev-daily`. |
   | `approvals/policy.json` | The approvers, the approval branch, and whether signatures are enforced |
   | `approvals/owner-passkeys.json` | The registered passkeys (rule 8) |
   | `approvals/page/` | The approval page (rule 10) |
   | `ring0/approvals` branch | The statements issued, the signatures received and the result of checking them |

   AEMS keeps only the machinery: the executor, the ring-0 key and the merge
   ledger. It reads policy and passkeys from Catylist `main`, holds no copy of
   either, and refuses to run if it cannot read them. The ring-0 key does not
   move. AEMS therefore checks Catylist for approved manifests on a schedule,
   at least every 30 minutes, and the owner can also start a run by hand.
3. **Each pull request is signed individually by default.** One Face ID or
   passcode check signs one entry. For a large batch the manifest may set
   `"approval": "batch"`, where one signature covers every entry. The page and
   ring-0's comment state the mode before the owner merges.
4. **What is signed.** For each signature ring-0 issues an *approval
   statement* and records it on Catylist's `ring0/approvals`
   branch. It holds the omnibus pull request and its head commit; the
   manifest's id and SHA-256; the repository,
   pull request number, base and head commit of the entry, or of every entry
   in batch mode; a random 32-byte nonce; and an expiry 24 hours after issue.
   The passkey challenge is the SHA-256 of a fixed version label followed by
   the statement in canonical JSON. A signature is therefore useless for any
   other commit, pull request, manifest or request.
5. **How the owner signs.** ring-0 comments on the omnibus pull request with a
   link to the approval page. The page shows each entry's title, commit and
   checks. The owner approves each one, copies the result, and pastes it as a
   comment on the omnibus pull request. The result is not secret. The page has
   no login and holds no token.
6. **ring-0 verifies before the owner merges.** It replies with the entries it
   read from the verified statements, and posts the check
   `omnibus/owner-passkey` on the omnibus head commit. That reply comes from
   the recorded statements, not from the page, so the owner can catch a
   page that displayed one thing and requested a signature for another.
7. **The executor verifies again and fails closed.** After the merge, and
   before merging the first entry, it checks the signatures for all entries.
   For each it requires:
   - a statement ring-0 issued, unexpired, matching the approved manifest;
   - a credential listed in the registry (rule 8);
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
8. **Registered passkeys.** `approvals/owner-passkeys.json` lists each
   credential's ID, public key and label. The executor reads it from Catylist
   `main`. The first passkey is enrolled by a pull request the owner merges
   after comparing the key fingerprint shown on the phone with the one in the
   file. Later additions and removals must also be signed by a passkey already
   listed, except to replace a lost one (see Rollout and recovery).
   Before enforcement the owner also has a backup: a second passkey on another
   device or provider, an authenticator code (rule 9), or both.
9. **Backup: an authenticator code.** When the passkey or the page is
   unavailable, the owner may approve one omnibus with a six-digit code from an
   authenticator app such as Google Authenticator (RFC 6238). The owner starts
   the AEMS **Omnibus Merge** workflow by hand and enters the omnibus id, its
   approved head commit and the code. The code:
   - is checked against the time the run was created, because a run can wait
     longer than the code lasts, and is accepted once only;
   - approves the whole omnibus, not single pull requests;
   - is masked in logs and never written to a comment, a chat or the record;
   - stops working after five wrong tries, until the owner resets it.

   The record marks the approval `authenticator-code`, so it is never mistaken
   for a passkey signature. A code cannot enroll or remove a passkey. The
   shared secret is held only in AEMS's `ring-0` environment and the owner's
   app. It cannot be kept in Catylist, which is public.
10. **The approval page is a trust boundary.** It is a static page published
    by GitHub Pages from Catylist `main`, on a host name used for nothing else.
    A passkey is bound to its host name, not to a repository or a path, so any
    page on that host could ask for a signature. The page loads no third-party
    script and sets a strict content security policy.
11. **Agents never take part in signing.** An agent may write the manifest. It
    may not enroll a passkey, operate the approval page, or ask the owner for a
    passcode or an authenticator code. A request for either in a chat,
    comment or web page is always illegitimate.
12. **The owner is told about every approval.** ring-0 mentions the owner in a
    comment on the omnibus pull request when an approval is verified or
    refused, when a backup code is used, and when a passkey is added or
    removed. GitHub then notifies the owner by email and phone, according to
    the owner's settings. An alert is a warning, never an approval, and
    replying to one approves nothing.
13. **It applies equally to every governed repository.** The rule is the same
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
- **An authenticator code is weaker than a passkey.** It shows the owner had
  the app, not which commit was approved. It can be phished, and anyone who can
  read the shared secret can make valid codes. Having it as a backup lowers the
  protection to that level for anyone who can reach the backup route.
- **It is not a commit signature.** It proves approval of a commit. Commit
  signing under ADR-0006 is unchanged.

## Owner's choices

The owner settled these on 2026-12-23:

| Question | Choice |
|---|---|
| Host name for the approval page | `approve.just-a-geek.com`, pointed at Catylist's GitHub Pages site. The page stays in Catylist. Without its own name it would be `dlworrell.github.io/Catylist`, a host that every other project page of the account shares. Changing the name later means enrolling again. |
| Backup method | An authenticator code. It is free and already on the phone. A hardware security key is stronger, and can be added later. |
| Default mode | Individual, as rule 3 says |

## Rollout and recovery

1. **Add `approvals/` to Catylist and build the executor in AEMS,** in
   report-only mode. Manifests already approved in AEMS stay there as history
   and are not moved. New ones go to AEMS until this step is released, then
   only to Catylist. Results are recorded and nothing is refused. Tests
   cover every refusal in rule 7, plus a replayed signature, a
   moved head commit, an unlisted credential and a missing entry. The ring-0
   sweep must recognise a pasted approval so that it is not hidden under
   ADR-0010. Comment text is untrusted input and is never passed to a shell.
2. **Enroll the passkey and the backup,** and confirm that both work from the
   GitHub iPhone app and from Safari.
3. **Trial on `ruleset-sandbox`:** one omnibus that must merge, and one
   refused for each class in rule 7. Record the results in the ledger.
4. **The owner turns on enforcement** in `approvals/policy.json` by a
   separate pull request, for every governed repository at once.

If the passkey is lost or the page is down, the owner approves with the backup.
A lost passkey is then replaced by a pull request the owner merges directly,
with the fingerprint compared again as in rule 8. If the backup is lost too,
omnibus merges stop, but the owner can still merge each pull request directly. Turning
enforcement off is a reviewed pull request that takes effect when it reaches
Catylist `main`.

## Alternatives considered

- **Lock the GitHub app with Face ID.** Worth doing now and needs no code. It
  protects one app on one phone, covers opening the app rather than each pull
  request, and leaves no evidence the executor can check.
- **Authenticator codes as the main method.** Much simpler: no page and no host
  name, and it does stop an agent that holds only the owner's GitHub access.
  Not chosen as the main method, because a code is not tied to a pull request
  or commit, so it cannot give the individual signatures the owner asked for.
  Kept as the backup.
- **Codes sent by email.** Rejected. An agent session can be connected to the
  owner's mailbox as well as to GitHub, so it could read the code and approve
  its own work. That is the gap this record exists to close. NIST SP
  800-63B does not allow email for this purpose either.
- **Codes sent by SMS.** Stronger than email here, because an agent
  session does not normally have the owner's texts, but weaker than an
  authenticator app. A number can be taken over by SIM swap or porting, and NIST SP 800-63B restricts its
  use. It also needs a paid messaging service, another key, and the owner's
  number held by a workflow. It gives nothing the authenticator app does not.
  Email and phone are used for alerts instead (rule 12).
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

- **Keep approval in AEMS.** Simplest to build, because the omnibus already
  lives there. Rejected by the owner: the repository that enforces a decision
  should not also hold the authority to make it.
- **Run the executor in Catylist too.** Rejected. It would put a second copy of
  the ring-0 key in another repository, against ADR-0016 rule 7.

## Consequences

- Holding the owner's GitHub access is no longer enough to approve an omnibus.
  The owner's passkey is needed too.
- Each approval leaves evidence that anyone can check against the public key,
  tied to one commit.
- Approving takes longer: one check per pull request, one paste and one merge.
- Who may approve, with which key, and whether that is enforced are all decided
  in Catylist. A change to AEMS alone cannot alter them, though AEMS still runs
  the check, so its code must be reviewed with the same care.
- Catylist gains a page and a registry to maintain; AEMS gains verification
  code.
- An approved batch can wait up to 30 minutes for the next scheduled run.
- The Code of Conduct does not change. This strengthens how Law 4 is enforced.

## Authority and affected repositories

- **Catylist** owns this decision and the approval itself: the omnibus pull
  requests, approvers, passkeys, page and approval records.
- **AEMS** owns enforcement: `scripts/omnibus_merge.py`, the ring-0 sweep and
  the merge ledger. Its `config/omnibus.json` keeps only executor settings.
- **`ruleset-sandbox`** hosts the trial.
- **Every governed repository** is bound equally (rule 13). None needs a file
  change, because the check runs once, for entries from all of them.

## Related documents

- [W3C Web Authentication Level 3](https://www.w3.org/TR/webauthn-3/), §7.2
  (verifying an assertion) and §13.4.3 (challenges)
- [Apple: About the security of passkeys](https://support.apple.com/102195)
- [RFC 6238](https://datatracker.ietf.org/doc/rfc6238): time-based one-time
  passwords
- [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html):
  authentication and authenticator management
- AEMS `docs/engineering/omnibus-merge.md`

## Revision history

- 2026-12-23: Proposed, then accepted by the owner's merge of
  [Catylist #98](https://github.com/dlworrell/Catylist/pull/98).
- 2026-12-24: Amended by
  [ADR-0021](ADR-0021-authenticator-code-omnibus-approval.md)
  ([Catylist #100](https://github.com/dlworrell/Catylist/pull/100)), which makes
  the authenticator code the only required method. Rules 3 to 8 and 10 (passkey
  signing, registry and page) are deferred. Rule 9 is replaced. Rule 1 takes
  the code in place of the passkey signature. Rule 2 stays without the
  passkey file, the page, the signature records and the scheduled check.
  Rules 11 to 13 are unchanged.
