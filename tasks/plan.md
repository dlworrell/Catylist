# Catalyst ecosystem rollout plan

Status: Merged by the decision authority. Donovan Worrell merged [PR #66](https://github.com/dlworrell/Catylist/pull/66)
at its reviewed head [`ab86df2`](https://github.com/dlworrell/Catylist/commit/ab86df2d1d7086fe008d682095db1202d153237a) on 2026-11-30 (merge commit `e565780`). As with
other owner-merged governance pull requests, that merge is the owner's recorded
decision on this plan (Catylist Code, Law 4); no separate approval comment
exists, and this status line is not an approval written on his behalf. Work
started on 2026-12-26; [todo.md](todo.md) records what is done.

Prepared: 2026-11-30 (America/Los_Angeles)

Prepared by: ChatGPT for @dlworrell; AI-assisted planning, no independent review asserted

Decision authority: Donovan Worrell

Execution tracker: [Catylist #14](https://github.com/dlworrell/Catylist/issues/14) and its existing owning issues

Proposed work-order index: [tasks/todo.md](todo.md)

ADR: [ADR-0000](../docs/adr/ADR-0000-catylist-code-of-conduct.md),
[ADR-0004](../docs/adr/ADR-0004-governed-project-scopes.md),
[ADR-0006](../docs/adr/ADR-0006-default-branch-protection-and-signed-commits.md),
[ADR-0007](../docs/adr/ADR-0007-governed-check-in-and-shared-automation.md),
[ADR-0009](../docs/adr/ADR-0009-codeql-assisted-security-review.md),
[ADR-0011](../docs/adr/ADR-0011-agent-attribution-and-trusted-contributors.md),
and [ADR-0013](../docs/adr/ADR-0013-daily-fitment-and-release-branches.md).

## Approval and scope

[PR #66](https://github.com/dlworrell/Catylist/pull/66) proposed this dependency-ordered delivery plan for completing the
existing ecosystem rollout. It changed planning documentation only. No
implementation, repository classification, adopted standard, required check,
credential, runner, ruleset, release, or closure decision changed with that PR.

The decision requested in PR #66 was to approve the sequence, the coverage
contract, the proposed crypto pilot, and the acceptance criteria below,
recorded against the reviewed commit. The owner's merge of PR #66 at `ab86df2`
is that record (see Status). The implementing agent does not record
approval on Donovan's behalf. A GitHub-verified publication signature proves
commit provenance; it does not constitute human approval of the plan.

After approval, activate **one work order at a time** under the existing owning
issue. Finish its source change, documentation, verification, exact-revision
evidence, and handoff before activating the next. Each implementation and each
required-check transition remains a separate reviewable PR. Permission to draft
this plan is not a claim that those later changes have been approved or run.

Topic PRs target `dev-daily`; promotions follow `dev-daily` -> `fitment` ->
`main`. Donovan reviews the actual candidate; agents never supply his approval.
Use verified commits throughout and preserve the existing merge-commit-only,
signature, history, and no-bypass protections. This plan did not authorize
merging or releasing PR #66; the owner merged it.

## 1. Engineering model and current evidence

### 1.1 What completion means

The rollout unit is **repository + governed scope or remainder + applicable
control profile**. A whole repository is covered only when its scopes, root
automation, and repository-level remainder have explicit outcomes. A whole
ecosystem is covered only when every governed repository has that record.

For the governed file set `F`, scope sets `S_i`, and remainder `R`, require:

```text
F = R union S_1 union ... union S_n
R intersect S_i = empty
S_i intersect S_j = empty for i != j
```

The file planner must derive these sets from tracked files and the actual
manifest. A directory's existence, an empty result, or a successful workflow
exit cannot establish complete coverage. Unsupported languages, inaccessible
repositories, unrun jobs, and missing evidence stay visible.

The rollout adds checkpoints to the existing governance chain; it does not
replace it:

| Authority | Existing responsibility | Rollout responsibility |
|---|---|---|
| Catylist | Program decisions, classification, relationships | Approve scope and reconcile desired state with the inventory |
| AES | Normative obligations, applicability, exceptions | Publish compatible contracts for adopted standards (ADR-0018) |
| AEMS | Evaluation, evidence, enforcement | Implement and qualify the pinned evaluator and honest outcomes |
| repo_templates | Repository wiring | Generate thin callers and documented configuration |
| P0 | Bootstrap and remediation | Inventory and migrate one repository/scope at a time |
| EDT | Publication | Render source-derived reports and artifact provenance |
| Repository owner | Local implementation and evidence | Own extraction, tests, dispositions, migration, and recovery |
| Donovan | Decision authority | Approve governance, accepted transitions, and releases |

This preserves the useful existing separation between shared policy and local
builds. It also preserves GitHub-native commits, PRs, checks, and releases as
the lifecycle record. Reports and dashboards remain derived views.

### 1.2 Prompt selection

The planning role is **PRM-0281 — Master Plan Architect**, selected after
listing the current 522-entry `/repo/prompt` collection. Its five-part plan,
file mutation map, risk critique, validation, and rollback structure fit this
documentation-only request. Source: [selected prompt](https://www.dropbox.com/scl/fi/21w63wadux6ywop3uee9v),
Dropbox revision `0165ee1caa7f56400000003395afe81`.

**PRM-0068 — investigation reviewer / residual unknowns** supplied the
reconciliation method: preserve existing findings, distinguish source from
runtime evidence, and identify the next evidence-producing step. Source:
[reconciliation prompt](https://www.dropbox.com/scl/fi/55m9yjhul6a5qzaz8tvh6).
These are analytical methods, not new governance authority or approval.
No application production source was changed or executed to prepare the plan.

### 1.3 Inspected baseline

The baseline below is a bounded source review, not a new all-repository
security or operational qualification. The accessible repository listing is
discovery evidence, not the authoritative ownership inventory.

| Source | Exact inspected revision | Established fact |
|---|---|---|
| Catylist topic base, `dev-daily` | `1497e61843c1a7ccd79105cb2d93c661c1018358` | This proposal starts from the normal integration branch |
| Catylist `main` | `fb61dd0c6a85b8cf4565e5614d4137be558d79de` | Published governance remains a separate baseline |
| [Inventory](../inventory/repositories.json) at the topic base | Git blob `6238fbc110d6ee9b1ee915a8ace60aa1acc54a23` | 17 governed entries and 8 external references |
| AEMS `main` | `52282326291fe52c3d7d435c6f9dc78abb3efe9b` | CodeQL remains reporting-only; scope scanning and fitment implementation exist |
| AES `main` | `e54310fbf69f1a1355f28b2494d04b12bb6214b5` | SEC-001/002 adopted; DEV-001 and BLD-001 adopted by ADR-0018 after this revision |
| code-noodling `main` | `3c3eb27ce26f456174aab3029c2785f98fe9ae0e` | Crypto and election scopes declared; remainder still governed |
| code-noodling governance caller | Same subject; pinned AEMS `4df3a37418536d97865c9774701d910eb6f11bdb` | Crypto and remainder each use the older reusable workflow |

**Confirmed implementation gaps:**

- **EVID-01:** the inspected AEMS distributed workflow uses an unconditional
  upload with a scope-derived output. If setup fails before output resolution,
  the output can be empty and the resulting upload path is `/`. A prepared
  guard package is reported in the linked investigation; its current hosted
  qualification and publication were not established here. No successful data
  disclosure is asserted by this source review.
- [AEMS #176](https://github.com/dlworrell/AEMS/issues/176) remains open:
  filtered/empty drift audits must not close a global drift issue.
- [AEMS #191](https://github.com/dlworrell/AEMS/issues/191) remains open:
  source validation precedes promotion creation. Reuse its existing correction
  specification and require a live same-cycle result.
- ADR-0009 is Accepted, while CQL-G01 through CQL-G10 qualification remains
  open. Detector fixtures and historical runs do not enroll downstream
  repositories or qualify their current extraction profiles.
- The common closure schema has a bounded structural E0 closure record.
  Semantic validation, downstream adoption, and production readiness remain
  separate open claims in [CAT-IMP-001](../docs/workstreams/CAT-IMP-001-workstream-continuity.yaml).
- The account discovery returned repositories beyond the inventory. Reconcile
  those through classification before claiming an ecosystem-wide denominator.
  Keep non-public discovery details in the owning private records.

**Already delivered work to preserve:** scoped AES-SEC-001 scans; the crypto
and remainder strict ratchets; election non-native applicability checks;
verified automation publication; and the fitment batching fix on AEMS main.
The batching fix's deployment does not prove live review effectiveness. Do not
reopen completed work simply because older issue checklists are stale.

### 1.4 Required end-state coverage

| Control family | Required disposition for every repository/scope |
|---|---|
| Identity and authority | Inventory classification, manifest/back-pointer, local ADR-0000, and ownership agree |
| History and review | Verified introduced commits, attributable agent posts, expected-head checks, protected integration/release path |
| Files and rights | Exhaustive ownership map; approved SPDX/REUSE declarations and stable file identities where applicable; third-party rights preserved |
| Security | Adopted SEC-001/002 applicability, profiles, dispositions, waivers, and complementary evidence are explicit |
| CodeQL | Qualified supported-language profile or reviewed non-applicability; unsupported surfaces have a separate assessment plan |
| Build and development | Newly adopted standards remain report-only until each repository's approved enforcement transition; applicable native profiles include the approved independent build paths |
| Closure | Versioned structural and semantic validation; evidence sufficiency and authority remain claim-relative |
| Publication | Exact-subject in-toto/DSSE, Sigstore/SLSA evidence where supported; private fallback separately qualified |
| Operations | Drift detection, intelligible failures, bounded retries, retention, and a tested recovery procedure |

Experimental repositories inherit governance. They retain experimental
classification until an attributable classification decision changes it.
Governance rollout does not clear research cryptography for secret use,
establish election forecast calibration, or supply missing hardware evidence.

## 2. Failure analysis and operating constraints

| Failure vector | Consequence | Required mitigation and test |
|---|---|---|
| Empty or untrusted artifact path | Wrong files can be selected for upload | EVID-01 first; require successful setup/scope resolution and a confined explicit report allowlist; exercise setup failure, skipped scan, cancellation, and traversal/symlink refusal |
| PR replaces its evaluator or extraction profile | A change can grade itself | Base-approved full-SHA pins; substitution and changed-pin negative cases; invalidate qualification when inputs change |
| Partial scan reports global success | Unassessed repositories disappear | Preserve the denominator and every exclusion; empty/partial audits cannot publish global closure; fix #176 before audit re-enablement |
| Skipped job or broken extraction looks clean | False security acceptance | Three-outcome interpretation; missing tools, language jobs, coverage, output, or provenance are indeterminate |
| Private evidence enters public reports | Confidential code or paths leak | Separate private executor/output/retention boundary; redacted public summaries; controlled mixed/private negative cases |
| A required check is added before it can run | All PRs deadlock | Observe real check name, producer, trigger, clean case, and controlled failing case before transition |
| Stale head or concurrent publication | Evidence binds to the wrong candidate | Expected-head leases, reread before/after enumeration, full parent/tree/verification checks, revalidation on head change |
| Signing is mistaken for owner approval | Agent grants itself decision authority | Attribution on every agent post; owner decision bound to exact head; no agent-written approval phrase |
| Scope migration loses finding history | Findings or waivers disappear | Re-key with conservation evidence; migrate scope and remainder ledgers together; preserve history |
| Generated wiring drifts from shared controls | New repositories bypass the model | Deterministic template fixtures and independent P0/AEMS bootstrap assessment |
| CI fans out across unrelated projects | Cost and queue latency grow | Trusted impact selection, three CI buckets, per-scope tests, observed compute/review metrics |

Keep the previously recorded decision to skip private/uninstalled targets in
the public Ring 0 path until an owning decision explicitly changes it. A skip
is an uncovered item, not compliance. Do not reinstall Apps, copy keys,
increase permissions, expose private sources, or enroll lab runners implicitly.
Private coverage uses a separately reviewed private path or remains visibly
blocked. openCUDA's public but uninstalled status also needs an explicit
coverage disposition; dropping it from a run is not remediation.

The existing Code conformance obligation remains mandatory under ADR-0000;
its accepted exception to ADR-0007's pilot rule is preserved. New engineering
controls and CodeQL gate promotion still follow the applicable AES adoption
and qualification requirements. No existing blocker is downgraded to obtain
an easier rollout result.

## 3. Implementation blueprint

### 3.1 Ordered delivery and checkpoints

| Stage | Work and owning records | Dependency | Exit evidence |
|---|---|---|---|
| A. Contain evidence failures | EVID-01, both code-noodling caller pins, AEMS #176 and #191 | Approved plan; exact base re-read | Guard qualified and published; callers verified separately; partial audit and same-cycle source-check cases demonstrated |
| B. Reconcile authority and coverage | Catylist #18, AES #3, Catylist #23/#27, CAT-PL-0001 through 0006 | A before expanding shared automation | Current inventory/classification census, compatible desired-state contract, manifest/applicability matrix, retained exclusions |
| C. Qualify shared contracts | CAT-IMP-001, CAT-PL-0101 through 0106, AEMS CodeQL addendum | B | Semantic closure checks, compatible input/output contracts, pinned rule mappings, honest evidence packaging |
| D. Prove generation and recovery | CAT-PL-0201 through 0206, repo_templates, P0 | C | Deterministic clean fixture and ambiguous legacy fixture independently assessed by AEMS |
| E. Qualify the first full slice | Existing ADR-0007 crypto pilot; ADR-0009 CQL-G01 through G10 | A-D; relevant normative authority settled | Crypto subject's local/CI agreement, trusted evaluator, extraction lineage, exact-subject provenance, negative cases, reviewer disposition, recovery |
| F. Finish code-noodling migration | Catylist #28; existing scope and provenance records | E | Crypto, election, Prime/dice, and remainder coverage; independent CI and conserved evidence |
| G. Enroll the portfolio | Catylist #27/#23; matrix below | Qualified reusable profiles; F as exemplar | One reviewed adoption package per repository/profile; all scopes and root remainder accounted for |
| H. Verify transitions and continuity | Per-repository required-check transitions, CAT-REV-002 entry criteria | Each applicable G package | Controlled rejection/corrected acceptance, protected releases, restore/drift exercises, reproducible ecosystem report |

Stages are evidence dependencies, not promised calendar dates. Pre-existing
completed evidence may satisfy a dependency after its exact subject and
compatibility are checked. New work orders are kept small; split changes
exceeding about five files or one focused session. Do not create duplicate
issues for existing EVID-01, CQL-G, CAT-PL, CAT-IMP, or fitment findings.

### 3.2 Proposed pilot and review responsibility

Use `code-noodling/crypto_pipeline/` for the first complete shared-automation
and C/C++ CodeQL slice, consistent with ADR-0007's existing pilot. This is a
proposed selection for approval, not an assertion that the pilot has passed.
Use a hosted supported extraction environment; isolate untrusted builds from
signing and administration credentials. Qualify Swift separately when an
actual applicable Swift consumer is identified. Do not invent a Swift
consumer or require a macOS job on repositories without Swift.

Donovan is the proposed accountable reviewer and transition approver. Agent
analysis is recorded as machine review. Where the standing process permits
single-maintainer review, label it self-reviewed; no independent human review
is claimed. The later CAT-REV-002 review must satisfy its own independence and
entry criteria rather than borrowing that label from this proposal.

### 3.3 Complete governed-repository matrix

All names below come from the authoritative inventory. The wave order is
proposed; the table assigns required work, not a completed assessment. Each
row inherits every applicable family in section 1.4.

| Repository | Proposed wave | Repository-specific work and evidence |
|---|---|---|
| dlworrell/Catylist | Foundation | Desired-state/classification contract, decision traceability, current inventory and claim-relative rollout report |
| dlworrell/AES | Foundation | Manifest/requirement metadata, compatibility, explicit adopted status, applicability and waiver authority |
| dlworrell/AEMS | Foundation | Evidence guard, trusted evaluator, scoped conformance, CodeQL qualification, drift correctness, fitment source timing |
| dlworrell/repo_templates | Generation | Thin signed-PR callers, manifest/ADR pointers, rights declarations, provenance and versioned golden fixtures |
| dlworrell/P0 | Generation | Scope-aware census, clean bootstrap, history-preserving remediation and honest recovery classifications |
| dlworrell/code-noodling | Pilot | Existing crypto/election scopes plus Prime/dice and remainder; scoped CI, provenance, rights, and security evidence |
| dlworrell/engineering-docs-toolkit | Shared services | Source-to-publication reproducibility, declared rights, artifact provenance and downstream contract compatibility |
| dlworrell/EWT | Shared services | Reconcile its own identity/applicability; consume closure reports without manufacturing a compliance verdict |
| dlworrell/evo | Products | Project-owned manifests and applicable profiles; preserve distinct REA recovery/relationship acceptance records |
| dlworrell/atarix | Products | Supported host/target extraction matrix and complementary assembly/65C816/CUDA assessment; retain missing hardware evidence as open |
| dlworrell/herkules-1934-english | Products | Source/third-party rights, reproducible publication, provenance and restoration evidence |
| dlworrell/JAG | Products | Confirm its local role and actual languages before selecting profiles; validate publication and recovery boundaries |
| dlworrell/openCUDA | Experiments | Resolve uninstalled-target coverage decision; assess CUDA/compiler surfaces explicitly with complementary target checks |
| dlworrell/Rocket_demo | Experiments | Determine actual supported-language/boundary applicability; apply declared experimental profiles and restore evidence |
| dlworrell/Just-a-Geek-LLC | Organizational | Organizational manifest, rights, signed publication, and explicit native/non-native applicability |
| dlworrell/MayaUSD2017Bridge | Private path | Retain enrolled SEC-001 controls; privately assess persisted cross-language boundaries; qualify private output and provenance |
| dlworrell/audiblebooks | Private path | Private language/data-boundary census, adopted control applicability, private evidence/retention and recovery |

Private-path definition starts during the foundation census. Its qualification
must complete before either private row can be counted covered; it does not
silently expand the public Ring 0 process. Absence from public workflows
remains an explicit gap until the private path is demonstrated.

The eight currently inventoried external references remain excluded from
policy rewriting. Track their pinned revisions, provenance and consumption
boundaries in the owning consumers. New/forked repositories discovered during
the census receive an explicit classification disposition before enrollment.
Do not equate account ownership, a fork flag, or connector visibility with a
Catylist governance decision.

### 3.4 Scope completion in code-noodling

1. Preserve crypto and election scope IDs, rights decisions, existing ledgers,
   and provenance. Election's SEC-001 non-applicability must continue to fail
   visibly if C/C++ or relevant native/build surfaces appear.
2. Add a governed `prime-number-suite/` scope in one bounded migration,
   including its existing dice subtree. Keep scope ownership top-level and
   disjoint under ADR-0004. Independent Prime/dice CI paths may stay separate
   without inventing a nested governed scope.
3. Migrate the Prime/dice security evidence and approved SPDX/REUSE/file
   identity coverage, conserving finding identities and review history.
   Further extraction of dice needs its own reviewed top-level boundary and
   declared dependency; it is not required for this minimal migration.
4. Run the root remainder scan with all declared scopes excluded. Include
   root workflows, scripts and cross-scope relationships in repository-level
   evidence. No migration may create an unowned file or reset a ratchet.
5. Complete provenance per scope, validate exact subjects and artifact
   digests, and retain explicit unsupported/security limitations. Cryptography
   and election modeling remain research claims with their existing limits.

### 3.5 Newly adopted standards, closure, and provenance

For **AES-DEV-001 and AES-BLD-001**, adopted by ADR-0018, collect report-only
pilot evidence and record compatibility, applicability, migration, and
exception rules in AES. Only obligations whose enforcement transition is
approved may be newly promoted to blocking engineering checks. For applicable native code,
qualify the approved CMake/CTest/Clang and independent GNU/GCC build paths,
install/distribution parity, and relevant analysis/sanitizer controls. A
non-native repository receives a justified applicability disposition rather
than meaningless native jobs. Existing local adopted controls continue.

For **CAT-CON-001**, use the existing adopted contract, enforcement-boundary
document, and CAT-IMP-001 identity. AEMS adds semantic uniqueness, reference
resolution, claim/evidence compatibility and authority checks in bounded
increments. P0 emits records without converting inferred intent into adopted
intent. Templates, EDT, EWT, EVO and product consumers adopt reviewed compatible
versions individually. Preserve the bounded E0 closure decision; no schema
pass closes a project or supplies missing E4/E5/E6 evidence.

For **file identity, licensing and attestations**, finish the existing
ADR-0007 pilot and owning AES requirements rather than inventing replacement
formats. Use approved SPDX/REUSE declarations, in-toto Statement v1/DSSE,
GitHub Artifact Attestations/Sigstore, and SLSA provenance in supported trusted
contexts. Agents cannot grant rights. Preserve third-party license terms and
record ambiguous rights for owner disposition. Private fallback capabilities,
audience, retention, and verification need their own proven contract; public
artifacts must never carry private findings or source metadata.

### 3.6 CI scope and operating budget

| Bucket | Runs when | Scope and required evidence |
|---|---|---|
| Fast governance | Every relevant PR subject | Signatures, authority/manifest, coverage plan, changed-path ownership, adopted high-signal checks |
| Project validation | Trusted impact plan identifies an affected scope or shared dependency | Only affected build/unit/integration jobs; shared changes use explicit consumers, not uncontrolled whole-ecosystem fan-out |
| Qualification | Evaluator/profile/toolchain change, wave entry, or approved release/coverage need | CodeQL extraction, macOS where actually needed, sanitizers/fuzzing, parity, provenance negatives and recovery |

The aggregate result is bound to the exact subject and accounts for each
required job. No-impact decisions are explicit outputs from trusted selection;
skipped required work is indeterminate. Do not reuse a previous subject's
passing report as proof about changed code. An unchanged qualified evaluator
can be reused, but new subject evidence must still identify its actual inputs.

Record baseline and after-change workflow count, compute minutes, queue time,
source-check latency, false findings, retries and manual reviewer minutes.
Set a numeric operating budget from observed pilot data before portfolio
expansion; this plan supplies no fabricated savings or timing guarantees.
At most one implementation work order is active. Run independent read-only
checks concurrently only when they do not create overlapping work or extra
unnecessary CI runs. Manual fallback remains repository-scoped and attributed;
it never substitutes for owner approval or missing required evidence.

### 3.7 File mutation manifest

The complete file delta proposed by **PR #66** was:

| Change | Path | Responsibility |
|---|---|---|
| NEW | `tasks/plan.md` | Source-linked rollout design, scope, acceptance and recovery |
| NEW | `tasks/todo.md` | Proposed sequential work orders linked to existing execution issues |
| MODIFY | `README.md` | Navigation link to this proposed plan |

No other file is authorized by this planning change. Future file maps are
listed in the work-order index as proposed ownership boundaries; inspect the
actual base and split each into reviewable PRs before implementation.

## 4. Validation and acceptance

### 4.1 Validate the planning PR (#66)

- Verify the diff is exactly the three Markdown files in section 3.7; check
  local links, whitespace, repository roster, source SHAs, and dependency order.
- Verify every introduced commit's GitHub signature, exact parent/tree, and
  attributable message before handing the PR to Donovan. Use the maintained
  [signed publication runbook](https://github.com/dlworrell/AEMS/blob/52282326291fe52c3d7d435c6f9dc78abb3efe9b/docs/engineering/SIGNED-PR-PUBLISHING.md);
  raw connector-created commits are staging until independently verified.
- Observe the ordinary hosted documentation/manifest, AES and applicable
  schema checks on the published candidate. Record the actual subject and
  conclusion. A pending, absent, skipped, failed or inaccessible check is not
  reported as passing. No new implementation tests are added for a
  documentation-only plan, and no rollout qualification is claimed here.

### 4.2 Mandatory qualification cases

| Test family | Acceptance evidence |
|---|---|
| Upload boundary | Setup/scope failures and cancellation do not upload; success uploads only confined reports; strict scan failure preserves diagnostics and a failed result |
| Census/coverage | Every tracked governed file has exactly one owner; unknown repository, missing manifest, overlapping/nested scope, and wrong applicability are reported explicitly |
| Scope migration | Before/after finding and disposition conservation; changed or unmatched source cannot inherit an approval; remainder findings stay enforced |
| CodeQL | Every CQL-G01 through G10 item linked to exact repository/profile evidence, including real fork isolation, evaluator substitution and wrong subject/artifact/producer/event cases |
| Closure semantics | Duplicate identity, dangling reference, evidence mismatch, insufficient evidence and unauthorized closure are rejected; valid records round-trip without loss |
| Adoption-to-enforcement transition | AES decision and compatibility fixtures precede a new mandatory gate; reviewed non-applicability is rechecked when the surface changes |
| Provenance/private path | Exact commit, tree and digest verify; tampering or wrong producer fails; mixed/private findings cannot reach public sinks |
| Fitment | Both promotion directions get source checks on returned actual heads; failure, retry, moved head and dry-run cases preserved; naturally eligible same-cycle run observed |
| Rules and drift | Required producer/name observed; controlled failure blocks and corrected subject passes; partial/empty audit cannot change global closure; full clean audit remains supported |
| Bootstrap/recovery | Same versioned clean inputs generate equivalent output; inconsistent legacy fixture preserves ambiguity; signed rollback restores service without rewriting history |

### 4.3 Repository adoption record

Each repository/profile PR must retain:

1. Inventory revision, local manifest/classification, scope/remainder map, and
   applicable/excluded control profiles with rationale.
2. Exact subject/tree, parent, evaluator/policy/standard/toolchain revisions,
   test commands, run/check/artifact identifiers, and actual outcomes.
3. Dispositions, suppressions, waivers, complementary evidence and unassessed
   surfaces; no missing or inaccessible item converted to pass.
4. Previous and new pins/configuration, actual required check/producer,
   migration window if needed, owner decision and tested recovery path.
5. Documentation start-to-finish: what changed, why, verification, limitations,
   next action and responsible owner. Update the existing tracker with source
   evidence; do not close it from a chat summary.

### 4.4 Ecosystem completion criteria

The rollout is complete only when:

- The inventory census is reconciled with current discovery and every new
  candidate has an attributable disposition. All governed rows and every
  scope/remainder are in the denominator; external references remain explicit.
- Each applicable adopted control is qualified and enforced where its approved
  transition requires it. Each non-applicable control has a reviewed rationale.
  Unavailable/private/unsupported work is zero hidden gaps: it is resolved or
  remains an explicit blocker to the corresponding completion claim.
- Each newly adopted control has completed its owning rollout decision, or is explicitly deferred by that authority. A deferral narrows
  the completion claim and cannot be advertised as full deployment of it.
- End-to-end governance, bootstrap, legacy remediation, propagation,
  publication, release/restore and workstream-continuity evidence satisfies the
  existing [CAT-REV-002 entry and review criteria](../docs/reviews/CAT-REV-002-Post-P0-Functional-Closure-Review-Plan.md).
- A fresh reviewer can reconstruct coverage, exact deployed revisions, owner
  decisions, active gaps, recovery steps and operating cost without chat history.

Rollout completion and product production readiness are separate claims. The
existing [production-readiness matrix](../docs/reviews/CAT-REV-001-Production-Readiness-Matrix-and-Ordered-Punch-List.md)
continues to govern production declarations and unresolved hardware evidence.

## 5. Rollback, containment and next handoff

### 5.1 Recovery by change type

| Change | Recovery action | Evidence retained |
|---|---|---|
| This plan (PR #66, merged) | Revert the documentation by normal signed PR | Review, original plan commit and decision history |
| Reusable workflow/evaluator | Restore prior known-good full-SHA pin through signed PR; preserve indeterminate/failure evidence while correction is reviewed | Old/new pins, failed run, reviewed revert and requalification |
| Scope/manifest migration | Revert manifest and ledgers together; restore file ownership and conserved dispositions; re-run full coverage | Mapping, counts, prior ledgers, before/after coverage |
| Contract/schema update | Use the documented compatible reader/version; preserve original records and migration fixtures | Source/target versions, loss/compatibility report and rollback test |
| Newly promoted blocking profile | Stop expansion; report indeterminate; use the approved repository-specific recovery decision | Exact transition, failing subject, prior profile, owner decision and restored checks |
| Publication/private boundary | Stop affected publication; retain restricted diagnostics; correct output selection/retention before resuming | Confined incident evidence and proof public outputs exclude private material |

Rollback is scoped to the changed component. It never rewrites protected
history, removes established signature protection, disables an existing
required check to make a failing candidate green, or treats a missing scan as
success. Any exceptional temporary relaxation requires the existing
attributable owner decision, expiry and recovery rules; this plan supplies no
blanket bypass. Measure recovery time in the pilot instead of promising an
unverified instant rollback.

### 5.2 First work order after approval

Activate **WO-01 / EVID-01** under the existing security rollout record and
Catylist #14; preserve the original finding identity. Re-read AEMS's current
`dev-daily`, `fitment`, and `main` plus both downstream caller pins. Locate the
prepared upload-guard package; compare it with the actual source, preserving
any already delivered correction. If that package is unavailable or stale,
reconstruct the smallest guard from the documented failure, not from an
assumed test result.

Produce one AEMS implementation PR with hosted positive/negative evidence for
setup failure, scope failure, skipped scan, cancellation, confined successful
reports, and strict-scan failure. Do not update downstream pins until the
guard's reviewed verified revision has been published. If qualification
access is unavailable, retain that exact blocker and the prepared package;
do not label the guard deployed. WO-02 then updates and verifies crypto and
remainder callers against the actual published SHA.

### 5.3 Source navigation

- [Program inventory and ownership](../inventory/repositories.json).
- [Existing umbrella rollout issue](https://github.com/dlworrell/Catylist/issues/14),
  [desired state #18](https://github.com/dlworrell/Catylist/issues/18),
  [conformance #23](https://github.com/dlworrell/Catylist/issues/23),
  [scoped scanning #24](https://github.com/dlworrell/Catylist/issues/24),
  [P0 rollout #27](https://github.com/dlworrell/Catylist/issues/27),
  [scope migration #28](https://github.com/dlworrell/Catylist/issues/28).
- [AEMS implementation limits](https://github.com/dlworrell/AEMS/blob/52282326291fe52c3d7d435c6f9dc78abb3efe9b/docs/engineering/AES-CodeQL.md),
  [scoped scans](https://github.com/dlworrell/AEMS/blob/52282326291fe52c3d7d435c6f9dc78abb3efe9b/docs/engineering/AES-SEC-001-scope-scans.md),
  [upload workflow](https://github.com/dlworrell/AEMS/blob/52282326291fe52c3d7d435c6f9dc78abb3efe9b/.github/workflows/aes-sec-001-distributed.yml),
  [fitment enrollment](https://github.com/dlworrell/AEMS/blob/52282326291fe52c3d7d435c6f9dc78abb3efe9b/config/fitment.json).
- [Current crypto/election manifest](https://github.com/dlworrell/code-noodling/blob/3c3eb27ce26f456174aab3029c2785f98fe9ae0e/aes-manifest.yaml)
  and [pinned governance callers](https://github.com/dlworrell/code-noodling/blob/3c3eb27ce26f456174aab3029c2785f98fe9ae0e/.github/workflows/aes-sec-001-governance.yml).
- [Closure workstream](../docs/workstreams/CAT-IMP-001-workstream-continuity.yaml),
  [enforcement boundary](../docs/contracts/CAT-CON-001-Enforcement-Boundary.md),
  and [ordered production punch list](../docs/reviews/CAT-REV-001-Production-Readiness-Matrix-and-Ordered-Punch-List.md).
