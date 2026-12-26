# ADR-0022: Desired State in the Repository Inventory

Status: Accepted
Owner: Catylist
Date: 2026-12-26
Decision authority: Donovan Worrell
AI-assisted drafting: Claude; no independent review asserted (ADR-0007 §2.6).
Acceptance: by the owner's merge of the pull request that adds this record.
Issue: [Catylist #18](https://github.com/dlworrell/Catylist/issues/18)
Builds on: [ADR-0004](ADR-0004-governed-project-scopes.md),
[ADR-0006](ADR-0006-default-branch-protection-and-signed-commits.md),
[ADR-0013](ADR-0013-daily-fitment-and-release-branches.md)

## Context

The [inventory](../../inventory/repositories.json) says which repositories exist,
who owns them and whether they are protected. It does not say what a protected
repository should look like. AEMS therefore keeps its own lists of required
checks and applicable standards, and nothing in Catylist can confirm them.

AES-003 now lets a manifest point back to the inventory and name its revision.
The inventory had no revision to name.

## Decision

1. **The inventory declares a desired state.** `baseline` holds what every
   protected repository shares. `desired_state` in an entry holds the rest.
   Every protected repository has one, and no other repository does.
2. **The inventory has a `revision`,** a whole number. It goes up by one in any
   change to an entry or to the baseline.
3. **A value that nobody has confirmed is `null`,** with its reason under
   `unresolved`. A standard that nobody has assessed is `undecided`, with a
   reason. Neither counts as conforming, and neither is guessed.
4. **Catylist declares, AEMS applies and reports.** Where the inventory and an
   AEMS list disagree, the inventory wins and the difference is reported.

### Fields

| Field | Meaning |
|---|---|
| `revision` | The inventory's version, as in decision 2 |
| `baseline.authority` | The record that defines the baseline: this ADR. It must be an existing file |
| `baseline.ruleset_profiles_source` | Where the ruleset profiles are kept, for a person to find them. Not checked |
| `baseline.ruleset_profiles` | Rulesets every protected repository has. Each is a file in `rulesets/` in `repo_templates` |
| `baseline.integration_ruleset_profile` | The extra ruleset for a repository that uses the ADR-0013 branches |
| `baseline.integration_checks` | The checks that `catylist-ring-0` must report on each branch of such a repository |
| `baseline.standards` | Adopted AES standards that apply to every protected repository |
| `desired_state.integration_branches` | Whether the repository uses `dev-daily` and `fitment` |
| `desired_state.required_checks` | The repository's own GitHub Actions checks that must pass, for each branch. An empty list means none is required. All three branches are always listed. If `integration_branches` is false, `dev-daily` and `fitment` must be empty |
| `desired_state.standards` | Applicability of any other standard. An entry here for a standard in the baseline overrides the baseline |
| `desired_state.scopes` | The `id` and `path` of each ADR-0004 scope. An empty list means the repository has none |
| `desired_state.unresolved` | The reason for each field that is `null` |

A required check is listed only after real runs have confirmed its name
(ADR-0006 §4).

AES-SEC-002 has an entry in every repository, because it depends on what the
repository does. AES-SEC-001 and AES-BLD-001 are in the baseline because AEMS
already expects them before the first C or C++ file is added. AES-ACC-001 is left
out until AES adopts it.

### Manifests

A manifest gives `governance.authority_repository`, `repository.class` and
`governance.inventory_revision`. The class must match the inventory. The revision
says when the manifest was last checked, so a lower number is normal and is not a
failure. A number higher than the inventory's is an error.

Catylist's own validator checks this for Catylist's manifest. AEMS checks it for
every repository.

## Alternatives considered

- **A new inventory schema name, `v2`.** Rejected for now. The new fields only
  add to `catylist.repository-inventory.v1`, and AEMS accepts only that name. A
  change that breaks a reader of v1 needs the new name.
- **The full list of standards in every entry.** Rejected: 17 copies of the same
  six lines hide the few real differences.
- **A Catylist commit SHA as the revision.** Rejected in AES ADR-0006: every
  commit would make every manifest look out of date.

## Consequences

- Nothing is newly enforced. No ruleset, check or repository changes.
- AEMS can compare each repository with its entry, in both directions. That is
  [Catylist #23](https://github.com/dlworrell/Catylist/issues/23).
- The first version leaves gaps in plain sight: required checks for
  `audiblebooks` and `MayaUSD2017Bridge`, scopes for those two and `atarix`, and
  AES-SEC-002 for six repositories.
- Adding the fields to each manifest is part of
  [Catylist #27](https://github.com/dlworrell/Catylist/issues/27).
- Security: the inventory is public. It names checks and scope folders, never
  settings or contents of a private repository.
- Recovery: revert the change. Readers of v1 ignore the added fields.

## Affected repositories

Catylist now. AEMS and every protected repository as #23 and #27 proceed.

## Related documents

- [AES-003 manifest fields](https://github.com/dlworrell/AES/blob/dev-daily/docs/standards/AES-003-manifest-fields.md)
- [AEMS required checks](https://github.com/dlworrell/AEMS/blob/dev-daily/config/required-checks.json)
