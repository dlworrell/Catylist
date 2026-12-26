# Catylist Architecture Decision Records

Status: Active
Owner: Catylist
Repository: `dlworrell/Catylist`

## Purpose

This directory records program-governance decisions for the Catalyst umbrella and managing organization.

Catylist ADRs are for decisions that affect Catalyst-wide structure, repository ownership, governance boundaries, program policy, or cross-repository coordination.

## Scope

Use Catylist ADRs for decisions such as:

- defining or changing the Catalyst repository tree;
- classifying repositories as Catalyst project-owned, external/reference, or third-party mirrors/forks;
- establishing cross-repository governance boundaries;
- changing program-level documentation authority;
- adopting or retiring project-management conventions;
- resolving ambiguity between Catalyst, AES, AEMS, Atarix, EDT, and repo template responsibilities.

Do not use Catylist ADRs for:

- engineering standards owned by `dlworrell/AES`;
- enforcement implementation details owned by `dlworrell/AEMS`;
- Atarix OS or target-hardware integration decisions owned by `dlworrell/atarix`;
- template implementation details owned by `dlworrell/repo_templates`;
- EDT implementation details owned by `dlworrell/engineering-docs-toolkit`;
- external/reference repository internals.

## Format

ADR files should use a stable numeric prefix and a short descriptive slug:

```text
ADR-0001-short-title.md
ADR-0002-short-title.md
```

Each ADR should record:

- status;
- context;
- decision;
- consequences;
- affected repositories;
- related standards or reports.

## Current Index

| ADR | Title | Status | Date |
|---|---|---|---|
| [ADR-0000](ADR-0000-catylist-code-of-conduct.md) | Catylist Code of Conduct (Ring 0) | Accepted | 2026-10-26 |
| [ADR-000](ADR-000-governance-authority.md) | Establish Catylist as the Program-Governance Authority | Accepted | 2026-07-12 |
| [ADR-0001](ADR-0001-catalyst-repository-tree.md) | Catalyst Repository Tree | Accepted | 2026-07-06 |
| [ADR-001](ADR-001-repository-taxonomy.md) | Adopt an Explicit Catalyst Repository Taxonomy | Accepted | 2026-07-12 |
| [ADR-002](ADR-002-standards-hierarchy.md) | Separate Governance, Standards, and Enforcement Authority | Accepted | 2026-07-12 |
| [ADR-003](ADR-003-authority-chain.md) | Catalyst Authority Chain | Accepted | 2026-07-12 |
| [ADR-0004](ADR-0004-governed-project-scopes.md) | Governed Project Scopes Within a Repository | Accepted | 2026-10-15 |
| [ADR-0005](ADR-0005-agent-instruction-files.md) | Agent Instruction Files | Accepted | 2026-10-15 |
| [ADR-0006](ADR-0006-default-branch-protection-and-signed-commits.md) | Default-Branch Protection and Signed Commits | Accepted | 2026-10-15 |
| [ADR-0007](ADR-0007-governed-check-in-and-shared-automation.md) | Governed Check-In and Shared Automation | Accepted | 2026-10-25 |
| [ADR-0009](ADR-0009-codeql-assisted-security-review.md) | CodeQL-assisted Security Review and Evidence-Based Gate Promotion | Accepted | 2026-10-25 |
| [ADR-0010](ADR-0010-ring-0-input-gate-and-trust.md) | Ring 0 Input Gate and Trust (Code 1.1.0) | Accepted | 2026-10-26 |
| [ADR-0011](ADR-0011-agent-attribution-and-trusted-contributors.md) | Agent Attribution and Trusted Contributors | Accepted | 2026-10-26 |
| [ADR-0012](ADR-0012-ring-0-opens-verified-automation-pull-requests.md) | Ring 0 Opens Verified Automation Pull Requests | Accepted | 2026-10-26 |
| [ADR-0013](ADR-0013-daily-fitment-and-release-branches.md) | Daily, Fitment and Release Branches | Accepted | 2026-10-26 |
| [ADR-0015](ADR-0015-rea-recovery-through-evo.md) | REA Recovery Capability through EVO | Accepted | 2026-10-26 |
| [ADR-0016](ADR-0016-owner-approved-omnibus-merges.md) | Owner-Approved Omnibus Merges | Accepted | 2026-10-29 |
| [ADR-0017](ADR-0017-omnibus-approval-of-ring-0-pull-requests.md) | Omnibus Approval of Ring 0 Pull Requests (Code 1.2.0) | Accepted | 2026-10-29 |
| [ADR-0018](ADR-0018-retire-the-draft-status.md) | Retire the Draft Status | Accepted | 2026-12-03 |
| [ADR-0019](ADR-0019-temporary-suspension-of-law-4-agent-restrictions.md) | Temporary Suspension of Law 4's Agent Restrictions (24 hours from acceptance) | Accepted | 2026-12-08 |
| [ADR-0020](ADR-0020-passkey-signed-omnibus-approval.md) | Passkey-Signed Omnibus Approval | Accepted | 2026-12-23 |
| [ADR-0021](ADR-0021-authenticator-code-omnibus-approval.md) | Authenticator Code as the Main Omnibus Approval | Accepted | 2026-12-23 |
| [ADR-0022](ADR-0022-inventory-desired-state.md) | Desired State in the Repository Inventory | Accepted | 2026-12-26 |
| [ADR-0023](ADR-0023-agent-skills-in-governed-repositories.md) | Agent Skills in Governed Repositories | Accepted | 2026-12-26 |

ADR-0008 is historical proposal lineage superseded within ADR-0007; the distinct CodeQL proposal uses ADR-0009 without reusing that identity.

This index previously stated that no Catylist ADRs had been adopted, even
though the ADRs listed above had already been accepted. The table above
replaces that stale statement.

### ADR-0000 is ring 0

`ADR-0000` is reserved in every governed repository for adopting the
[Catylist Code of Conduct](../../CODE_OF_CONDUCT.md). It ranks above every
other ADR, including the ones below, and is never renumbered or amended
locally. `ADR-0000` and `ADR-000` are different records: `ADR-000` establishes
Catylist as the governance authority and ranks below ADR-0000.

### Historical numbering

The existing ADRs do not follow the four-digit format above consistently:

- `ADR-000` uses three digits;
- `ADR-001`, `ADR-002`, and `ADR-003` use three digits;
- `ADR-0001` uses four digits, so `ADR-0001` and `ADR-001` are different
  records with the same numeric value.

These files are preserved under their original names as lineage. Other
documents reference them by path, including:

- this repository's `scripts/validate_repository.py`, which requires
  `ADR-000` through `ADR-002`;
- AES's `aes-manifest.yaml` and AES-BLD-001, which cite
  `docs/adr/ADR-003-authority-chain.md`;
- AEMS ownership-inventory reports, which cite
  `docs/adr/ADR-0001-catalyst-repository-tree.md`.

Renaming them would break those references.

New ADRs use the four-digit format and take the next number that collides with
neither naming form. The first such number is `ADR-0004`. Always cite ADRs by
their full file name or link, because a bare number such as "ADR-001" is
ambiguous between `ADR-001` and `ADR-0001`.
