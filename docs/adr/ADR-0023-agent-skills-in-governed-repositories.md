# ADR-0023: Agent Skills in Governed Repositories

Status: Accepted
Owner: Catylist
Date: 2026-12-26
Decision authority: Donovan Worrell
AI-assisted drafting: Claude; no independent review asserted (ADR-0007 §2.6).
Acceptance: by the owner's merge of the pull request that adds this record.
Amends: [ADR-0005](ADR-0005-agent-instruction-files.md) rule 2 (permitted
files), by adding `.agents/`
Builds on: [ADR-0000](ADR-0000-catylist-code-of-conduct.md),
[ADR-0007](ADR-0007-governed-check-in-and-shared-automation.md)

## Context

An agent skill is a folder with a `SKILL.md` file that tells an AI agent how to
do one kind of work, such as debugging or reviewing a change. The owner keeps a
collection in [dlworrell/agent-skills](https://github.com/dlworrell/agent-skills),
a fork of `addyosmani/agent-skills`.

Claude gets these skills from a plugin on the owner's account. Other agents work
in the governed repositories too, and the plugin does not reach them. OpenAI
Codex, GitHub Copilot and Capy each document `.agents/skills/` in the repository
as a place they read skills from.

ADR-0005 rule 2 lists the agent files a repository may contain: `CLAUDE.md` and
a minimal `.claude/` directory. It does not permit skills.

## Decision

1. **A governed repository MAY contain `.agents/skills/`,** with a
   `.agents/README.md` that records where the skills came from. Adopting them is
   optional. Nothing else is permitted under `.agents/`.
2. **The skills are unmodified copies from one commit of
   `dlworrell/agent-skills`.** The README names that commit. A change is made
   there first and then copied, so the repositories do not drift apart.
3. **Skills are advice, not policy.** The Code, Catylist ADRs, AES standards and
   the repository's own records win wherever a skill differs. A skill grants no
   permission: it never lets an agent merge, approve, rewrite history, delete or
   publish. ADR-0005 rules 3 and 5 apply to skills as well.
4. **Skills are third-party content, not evidence.** Tools that look for a
   repository's own documentation or engineering evidence skip `.agents/`, as
   they skip `third_party/`. Checks for secrets, unsafe code and workflow safety
   do not skip it.
5. **Licences travel with the copies.** The MIT licence of the collection and
   the separate Apache-2.0 licence of `iterate-pr` stay beside them.
6. **`.claude/skills/` stays unused.** Claude already has the plugin, and a
   second copy would show it every skill twice.

## Alternatives considered

- **Account plugin only.** Rejected: it reaches Claude and no other agent.
- **A Git submodule.** Rejected: a checkout without submodules has an empty
  folder, so an agent finds no skills and reports nothing wrong.
- **A pointer file instead of copies.** Rejected: agents load skills from the
  folder, not from a link in a document.
- **Only the skills that suit each repository.** Rejected: a different set in
  every repository is harder to update and compare, and agents load the full
  text of a skill only when it applies.

## Consequences

- Every agent that reads `.agents/skills/` gets the same skills in every
  repository that adopts them.
- Each repository gains 63 files, about 0.7 MB, and an update to the skills
  needs a pull request in each one.
- Agents that do not read this folder, such as Notion, are not helped.
- The skills do not tell an agent about the Code or ADR-0005. Other agents have
  no equivalent of `CLAUDE.md` yet; that needs a separate decision.

### Security and trust-boundary impact

Skills influence what agents do, and seven of the files are scripts an agent may
run. They are reviewed in `dlworrell/agent-skills` and pinned to a commit. No
workflow runs them.

### Recovery and migration impact

Deleting `.agents/` removes the skills with no other effect.

## Follow-up work in owning repositories

- **AEMS:** the AES-DEV-001 scanner skips `.agents/` (decision 4).
- **atarix:** the document authority census skips `.agents/` (decision 4).

## Affected repositories

- `dlworrell/Catylist`
- `dlworrell/AEMS`
- `dlworrell/atarix`
- every repository in the [inventory](../../inventory/repositories.json) that is
  `project-owned` or `organizational` and adopts the skills
