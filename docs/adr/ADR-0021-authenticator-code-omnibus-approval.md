# ADR-0021: Authenticator Code as the Main Omnibus Approval

Status: Accepted
Owner: Catylist
Date: 2026-12-23
Decision authority: Donovan Worrell
AI-assisted drafting: Claude; no independent review asserted (ADR-0007 §2.6).
Acceptance: by the owner's merge of the pull request that adds this record.
Takes effect: in the steps under Rollout. Until the owner completes step 4,
omnibus pull requests stay in AEMS and work as ADR-0016 describes.
Amends: [ADR-0020](ADR-0020-passkey-signed-omnibus-approval.md) (which method
is the main one; see decision 1)
Builds on: [ADR-0000](ADR-0000-catylist-code-of-conduct.md),
[ADR-0016](ADR-0016-owner-approved-omnibus-merges.md),
[ADR-0017](ADR-0017-omnibus-approval-of-ring-0-pull-requests.md)

## Context

ADR-0020 makes a passkey the main way to approve an omnibus, with an
authenticator code as the backup. The passkey needs a web page, a host name
and an enrollment step, and none of these exist. The owner already has Google
Authenticator and wants to use only that.

The gap ADR-0020 set out to close is that the executor recognises the owner by
GitHub login alone, and agent sessions share that login. An authenticator code
closes it: an agent with the owner's GitHub access does not have the code.
What a code cannot do is name the pull request it approves.

## Decision

1. **The authenticator code is the main and only required method.** An omnibus
   needs the owner's merge and one valid code. The passkey, its registry and
   the approval page become an optional later upgrade. Nothing is built for
   them until the owner decides to, in a new ADR.

   | ADR-0020 rule | Now |
   |---|---|
   | 1 (two approvals) | Kept, with the code in place of the passkey signature |
   | 2 (approval kept in Catylist) | Kept, without the passkey file, the page and the signature records. The scheduled check for approved manifests, at least every 30 minutes, is dropped: the form in decision 2 starts the run |
   | 3 to 8 and 10 (passkey signing, registry and page) | Deferred |
   | 9 (authenticator code) | Replaced by decisions 2 to 5 |
   | 11 (agents never take part), 12 (alerts), 13 (applies equally) | Kept |

2. **How the owner approves.** The owner merges the omnibus pull request in
   Catylist. ring-0 comments with a link to the AEMS **Omnibus Merge** form,
   the omnibus id and the merged manifest's commit, ready to copy. The owner
   opens the form on GitHub's website and enters the id, the first 12 or more
   characters of the commit, and the six-digit code. That starts the run, so
   no scheduled check is needed. The merge alone starts nothing.
3. **What a code covers.** One code approves one whole omnibus. To approve a
   pull request on its own, the owner puts it in an omnibus by itself.
4. **How the code is checked.** The executor follows RFC 6238 with Python's
   standard library, and merges nothing unless all of these hold:
   - the id and commit match a manifest approved under ADR-0016 rule 2;
   - the code is right for the time GitHub created the run, or for the
     30-second step on either side, because a run can wait in a queue;
   - neither that time step nor a later one has been used before;
   - fewer than five wrong codes have been entered in a row. After five, codes
     stop working until the owner resets them; and
   - the secret matches the fingerprint in Catylist (decision 5).

   The code is read from the event file, not passed as a step variable, so it
   is not printed in the public log. It is never written to a comment or the
   record. The record shows the omnibus, the commit, the time and the result.
   ADR-0016 rule 3 then applies to each pull request as before.
5. **The shared secret.** It is at least 160 random bits, created by the owner
   on the owner's own device. It is held only in the authenticator app and in
   AEMS's `ring-0` environment. No agent creates, sees or handles it. Its
   SHA-256 fingerprint is kept in Catylist `approvals/policy.json`, so a secret
   swapped in AEMS alone is refused. A secret that may have been seen by anyone
   else is replaced.
6. **A code belongs in the form and nowhere else.** An agent, message or page
   that asks the owner for a code is breaking this rule, whatever reason it
   gives.

## Limits

- **A code does not show what was approved.** It shows that someone with the
  authenticator app approved the id and commit entered beside it. The evidence
  is weaker than a passkey signature.
- **A code can be phished or relayed** within about a minute of being shown.
- **Anyone who can read the secret can make codes.** That includes code running
  in AEMS's `ring-0` environment, so changes to it need careful review.
- **It does not stop an administrator.** Someone with full control of the
  owner's GitHub account could replace both the secret and its fingerprint.
  The fingerprint change would be visible in Catylist's history.
- **It covers omnibus merges only.** Pull requests can still be merged directly
  on GitHub, as ADR-0020 also notes.

## Rollout

1. **Build it.** Catylist gains `approvals/omnibus/` and
   `approvals/policy.json`. The AEMS executor gains the code check. Tests cover
   the RFC 6238 published values and a refusal for each condition in decision
   4.
2. **The owner sets up the secret** by written steps that involve no agent.
3. **Trial on `ruleset-sandbox`,** from the owner's phone: one omnibus that
   must merge, and refusals for a wrong code, a reused code, an expired code
   and a wrong commit.
4. **The owner turns it on** in `approvals/policy.json` by a separate pull
   request, for every governed repository at once. New omnibus pull requests
   then go to Catylist.

**If the phone or app is lost,** the owner replaces the secret in the app and
AEMS, and its fingerprint in Catylist by a pull request merged directly. Until
then omnibus merges stop, but the owner can still merge each pull request on
GitHub.

## Alternatives considered

- **Keep the passkey as the main method.** Stronger, and signs each pull
  request individually, but needs a page, a host name and enrollment that the
  owner does not have. Deferred, not rejected.
- **Ask for one code per pull request.** A code still would not name the pull
  request, and each one means waiting for the next code. A single-entry omnibus
  gives the same result.
- **Enter the code in a pull request comment.** Rejected. Comments are public
  and permanent, and it would teach the owner to type codes outside the form.

## Consequences

- There is no new page, host name or app. The owner uses GitHub and Google
  Authenticator.
- An agent holding only the owner's GitHub access cannot approve an omnibus.
- Approving takes one more step after the merge. An approved batch no longer
  waits up to 30 minutes for a scheduled check, as ADR-0020 expected.
- Individual signatures wait for the optional passkey upgrade.
- The Code of Conduct does not change.

## Authority and affected repositories

- **Catylist** owns this decision, the manifests and the approval policy.
- **AEMS** owns the executor, the form, the secret and the merge ledger.
- **Every governed repository** is bound equally, and none needs a file change.

## Related documents

- [RFC 6238](https://datatracker.ietf.org/doc/rfc6238): time-based one-time
  passwords
- AEMS `docs/engineering/omnibus-merge.md`

## Revision history

- 2026-12-23: Accepted by the owner's merge of the pull request that adds it.
- 2026-12-26: Clarified that decision 2 also ends the scheduled check in
  ADR-0020 rule 2. No decision changed.
