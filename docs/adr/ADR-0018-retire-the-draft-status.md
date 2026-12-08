# ADR-0018: Retire the Draft Status

Status: Accepted
Owner: Catylist
Date: 2026-12-03
Decision authority: Donovan Worrell
AI-assisted drafting: Claude; no independent review asserted (ADR-0007 §2.6).
Numbering: ADR-0014 is unused and is left free; this record takes the next
number after ADR-0017.
Amends: [Standards lifecycle](../architecture/standards-lifecycle.md)
Builds on: [ADR-002](ADR-002-standards-hierarchy.md),
[ADR-003](ADR-003-authority-chain.md),
[ADR-0007](ADR-0007-governed-check-in-and-shared-automation.md),
[ADR-0009](ADR-0009-codeql-assisted-security-review.md)

## Context

Most Catalyst governance, standards and architecture documents carry a Draft
status, in several forms: `Draft`, `Draft Complete`, `Active draft`,
`Draft v1`, `Draft v0.2` and `status: draft` in front matter and manifests.
Several of them already govern work every day. AES-DEV-001, for example, is
`draft` but is used through project-local profiles and AEMS evidence. A label
that no longer separates in-force documents from unfinished ones gives readers
and tools no information, and one rule, "draft standards are reporting only",
was tied to it.

The owner has decided to remove the Draft provision from all Catalyst
project-owned repositories.

## Decision

1. **Draft is no longer a Catalyst status.** The standards lifecycle becomes
   proposal, review, adopted, active enforcement, revision or deprecation, and
   archival. Repository-local lifecycle vocabularies follow (for example, the
   Atarix documentation taxonomy).
2. **Every document marked Draft is Adopted as of 2026-12-03.** This covers
   every form listed above, in `Status:` and `Lifecycle:` lines, `## Status`
   sections, YAML front matter, `aes-manifest.yaml` and spec indexes. A
   qualifier after the label is kept, so `Draft v1` becomes `Adopted v1`.
   Where a Draft `Status:` was paired with `Lifecycle: Proposed`, as in
   CAT-001, CAT-002 and CAT-003, both lines become Adopted, as the
   Consequences already state for those documents.
3. **New documents start as Proposed.** Templates that defaulted to Draft now
   default to Proposed.
4. **Adopted does not mean blocking.** Enforcement still follows the ratchet in
   the standards lifecycle, ADR-0007 §2.5 and ADR-0009 decision 8. A clause
   that kept a standard report-only "while it is Draft" now keeps it
   report-only until the owner approves each repository's transition to
   enforcement. No required check, ruleset or workflow mode changes because of
   this decision.
5. **Uses of the word draft that are not a document status are unchanged:**
   - revision-history entries such as "Initial draft";
   - proposal-lineage identifiers such as `DRAFT-CAT-CODEQL-REVIEW`;
   - JSON Schema Draft 2020-12;
   - GitHub draft pull requests and the tools that read them;
   - the CAT-CON-001 draft closure-record profile, which is a record maturity
     level in the closure schema, not a document status;
   - external specifications (for example W3C Working Drafts);
   - vendored upstream content such as EVO's `rea/` tree;
   - test fixtures;
   - quotations of pinned source text, such as the AEMS CodeQL controls
     catalogue; and
   - the text of review artifacts under `docs/reviews/`, including the
     proposals and examples they contain, such as the
     `catalyst-production-v1` profile in CAT-REV-001's proposed ecosystem
     graph. Review artifacts are kept as lineage and are not rewritten
     (README, Current maturity); none carries a Draft status of its own.

## Consequences

- One pull request per repository applies the decision. Each one names this
  ADR (Code Law 1).
- AES-DEV-001, AES-BLD-001 and AES-SEC-003 are adopted in
  `aes-manifest.yaml`. Their AEMS checks stay in reporting mode until each
  repository's transition is approved.
- CAT-001, CAT-002, CAT-003, CAT-CON-001 and the Catylist architecture and
  governance documents are adopted.
- Tools that list document statuses (AEMS traceability, the Atarix spec index)
  report `adopted` instead of `draft`.
- External-reference repositories are not changed (ADR-0001).

## Revision History

- 2026-12-03: Accepted.
- 2026-12-07: Clarifications that change no decision. Each answers a fitment
  finding:
  - Catylist #77: decision 2 says how a Draft status paired with a Proposed
    lifecycle is resolved (both Adopted). The `Lifecycle:` lines of CAT-001,
    CAT-002 and CAT-003 now read Adopted, matching their `Status:` lines.
  - Catylist #78: review artifacts are added to the decision 5 exceptions.
    CAT-REV-001's ecosystem-manifest assessment, changed on 2026-12-03
    from `status: draft` to `status: adopted` in its proposed
    `catalyst-production-v1` profile, is restored to its original text.
