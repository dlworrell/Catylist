# ADR-0019: Temporary Suspension of Law 4's Agent Restrictions

Status: Accepted
Owner: Catylist
Date: 2026-12-08
Decision authority: Donovan Worrell
AI-assisted drafting: Claude; no independent review asserted (ADR-0007 §2.6).
Expires: 24 hours after acceptance, that is, 24 hours after the owner merges
the pull request that adds this record. It is then **Expired** without further
action.
Waives, for that period: two clauses of Law 4 of the
[Catylist Code of Conduct](../../CODE_OF_CONDUCT.md) 1.2.0 (decision 1). The
Code's text does not change.
Builds on: [ADR-0000](ADR-0000-catylist-code-of-conduct.md),
[ADR-0006](ADR-0006-default-branch-protection-and-signed-commits.md),
[ADR-0011](ADR-0011-agent-attribution-and-trusted-contributors.md),
[ADR-0013](ADR-0013-daily-fitment-and-release-branches.md),
[ADR-0017](ADR-0017-omnibus-approval-of-ring-0-pull-requests.md)

## Context

Law 4 says an agent may not "approve or merge its own work", or "change
governance files (this Code, ADRs, rulesets or enforcing workflows) without
the owner's explicit approval, recorded in the pull request".

On 2026-12-07 and 08, agents fixed the 79 open `fitment` findings across 15
repositories. To land the last 40, the owner had to open and merge 16 fix pull
requests by hand. The owner also has the fitment cycle's promotion and release
candidate pull requests to merge in every repository. These pull requests move
again whenever new commits land, as in code-noodling #333. The owner decided
to suspend Law 4's agent restrictions for a short, fixed period, so that
agents can land the backlog while the owner watches.

Law 7 changes the Code's text only through a new version, a trial on
`ruleset-sandbox`, and a pull request to every repository's ADR-0000. Undoing
the change a day later would repeat all of that. Instead, this record is a
waiver in the form Law 2 sets out: it names its owner, its reason and its
expiry date. It is a Catylist ADR accepted by the decision authority, as
Law 7 requires. By accepting it, the decision authority also accepts this
reading of Law 7: a time-limited waiver of a law, rather than a change to its
text.

## Decision

1. **Waived clauses.** Until this record expires, two clauses of Law 4 do not
   apply to agents working on governed repositories:
   - "approve or merge its own work". An agent may merge its own pull
     requests. It may also merge the pull requests that `catylist-ring-0`
     opens under ADR-0012 and ADR-0013: automation pull requests, promotions
     (`dev-daily` → `fitment`) and release candidates (`fitment` → `main`).
     No omnibus is needed for these.
   - "change governance files ... without the owner's explicit approval,
     recorded in the pull request". This record is that approval for the
     period, with the exceptions in decision 3.
2. **Still in force.** Every other law applies in full:
   - **Law 3:** pull requests only, merge commits only, signed commits, and
     no history rewriting;
   - **Law 5:** deleting anything, rewriting history, relaxing a ruleset and
     publishing a release each need the owner's explicit approval each time.
     Merging a release candidate into `main` is allowed. Dispatching the
     release workflow, and approving its `release` environment, stay with the
     owner;
   - **Law 6:** required checks pass on the exact commit being merged;
   - **the rest of Law 4:** no agent grants a licence or signs as a human;
     AI-authored work is attributed as such; and every contributor stays
     untrusted until verified.
3. **What agents still may not do in this period:**
   - change this Code, any repository's ADR-0000, or this record;
   - extend, renew or restate this waiver. Only the decision authority can,
     through a new record they accept;
   - merge a pull request on which a person has requested changes, or one
     that a person has asked agents to leave alone.
4. **Conditions on every merge an agent makes under this record:**
   - every check the target branch's ruleset requires has passed on the pull
     request's current head, and the merge names that head (`sha`), so a
     newer, untested head is refused;
   - the merge uses the merge method (Law 3);
   - right after merging, the agent posts a comment on the pull request:
     "Merged by an AI agent under Catylist ADR-0019", with the agent's
     session link. GitHub records the merge under the account whose token the
     agent uses, which is usually the owner's, so this comment is what
     attributes it (Law 4, ADR-0011).
5. **Expiry.** The waiver ends 24 hours after acceptance, with no further
   action. From then on, Law 4 applies in full, and an agent opens no new
   merge under this record. The owner can end it sooner by telling the agents
   working on their repositories, or by merging a change that marks this
   record Expired.
6. **Record of use.** Once the waiver has ended, an agent adds a list to this
   record: every merge made under it, with the repository, the pull request
   and the merge commit. That change is proposed by pull request, and the
   owner merges it, since Law 4 then applies again.
7. **Earlier merges are out of scope.** This record does not cover agent
   merges made before it was accepted, including those of 2026-12-07. The
   owner decides those separately.

## Consequences

- The fitment backlog and the promotion and release candidate pull requests
  can land without the owner pressing merge on each one. Checks still gate
  every merge, and the owner still approves every release.
- For 24 hours, a merge by an agent is not a decision by the owner. The
  attribution comment in decision 4 is what tells the two apart, because the
  merge record itself does not.
- The suspension is visible in the ADR log and ends on its own.

## Revision history

- 2026-12-08: Accepted by the owner's merge of the pull request that adds
  this record. The acceptance time starts the 24 hours.
