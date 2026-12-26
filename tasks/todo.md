# Proposed ecosystem rollout work orders

Status: In progress. On 2026-12-26 the owner asked for every open issue in the
Catalyst repositories to be worked through, so the issues named below are being
done in issue order, not strictly in work-order order. A ticked box links its
evidence; an unticked box claims nothing. The owner merged the plan these
belong to through [PR #66](https://github.com/dlworrell/Catylist/pull/66) at `ab86df2` (see the
[plan's status](plan.md)).

Prepared by: ChatGPT for @dlworrell

Plan: [Catalyst ecosystem rollout](plan.md)

Execution authority: Donovan Worrell

Execution tracker: [Catylist #14](https://github.com/dlworrell/Catylist/issues/14)
and the owning issues linked below

This is the plan's proposed delivery checklist, not a competing issue tracker.
Existing finding IDs, source decisions and issue acceptance criteria remain
authoritative. At activation, attach the bounded work order to its existing
issue; create a child only when no equivalent record exists. Do not bulk-close
old tasks from this checklist. An unchecked item means no completion is
asserted. Only one implementation work order is active at a time.

Every work order includes current-base inspection, start-to-finish
documentation, verified commits, its exact-head PR and real validation
outcomes, owner review and a recovery record. Estimated file counts are
planning limits, not assertions about the uninspected final diff. Split each
repeated or larger increment before activation.

## WO-01 — Qualify the evidence-upload guard (EVID-01)

**Owner:** AEMS maintainer; proposed review/decision: Donovan.

**Tracker:** existing EVID-01 record, linked through Catylist #14.

**Dependencies:** approval of this plan; inspected current AEMS integration base.

**Proposed files:** AEMS `.github/workflows/aes-sec-001-distributed.yml`, focused
workflow/action regression tests, and the existing evidence-publishing runbook
or finding record. Target 3-5 files.

- [ ] Locate/reconcile the prepared guard; preserve the original EVID-01 identity.
- [ ] Setup/scope failure, skipped scan and cancellation produce no upload;
      successful upload selects only confined intended reports.
- [ ] Strict scan failure keeps diagnostics and its failed outcome; retain
      exact-revision hosted positive/negative results and rollback evidence.

**Verification:** focused tests plus hosted workflow cases listed in plan 4.2.
**Exit:** reviewed, qualified, GitHub-verified publication SHA is recorded;
publication and hosted qualification are distinct fields.

## WO-02 — Update both downstream callers

**Owner:** code-noodling maintainer.

**Tracker:** EVID-01 adoption under Catylist #28/#14.

**Dependencies:** WO-01's qualified published SHA.

**Proposed files:** `.github/workflows/aes-sec-001-governance.yml`, applicable
caller regression/fixture, and scoped adoption evidence. Target 2-4 files.

- [ ] The crypto and remainder caller pins use the reviewed compatible revision.
      The coverage job's checkout of the AEMS coverage engine (same SHA) is not
      an EVID-01 caller: it runs AEMS scripts and uploads its own fixed path.
      It is outside WO-02, as in the plan; any change to it needs its own PR.
- [ ] Each caller has its own exact-subject setup-failure and successful-report evidence.
- [ ] Existing strict ratchets and election applicability checks remain effective.

**Verification:** hosted crypto/remainder checks and retained coverage artifact;
wrong or unavailable pin fails visibly. **Recovery:** prior pins in a signed PR.

## WO-03 — Correct partial-audit publication

**Owner:** AEMS maintainer.

**Tracker:** [AEMS #176](https://github.com/dlworrell/AEMS/issues/176).

**Dependencies:** WO-02; before global drift publication/re-enablement.

**Proposed files:** `scripts/ruleset_drift_audit.py`, its focused test module,
and the existing audit documentation. Target 3 files.

- [x] Empty, unmatched, partial-clean, partial-drift and partial-unverified audits
      leave global issue state unchanged
      ([AEMS PR #230](https://github.com/dlworrell/AEMS/pull/230)).
- [x] Full-coverage behavior and explicit exclusions remain distinguishable (same
      pull request).
- [ ] Hosted evidence identifies audit subject, scope and publication behavior.
      Open: the scheduled audit is switched off in AEMS and last ran on
      2026-11-02. Only the owner can switch it on.

**Verification:** focused negative fixtures and a bounded authorized operational
case. **Recovery:** signed revert without weakening coverage semantics.

## WO-04 — Post source checks in the promotion cycle

**Owner:** AEMS maintainer.

**Tracker:** [AEMS #191](https://github.com/dlworrell/AEMS/issues/191).

**Dependencies:** WO-03.

**Proposed files:** `scripts/fitment_cycle.py`, its tests, and existing pipeline
documentation/board evidence. Target 3-5 files.

- [x] Share trusted single-PR validation with successful creation, using the
      returned repository, branch relationship and actual head SHA.
- [x] Cover both directions, retries, malformed/failed creation, moved heads
      and dry runs; preserve producer identity and duplicate suppression.
- [x] Observe a naturally eligible live same-cycle result; retain source-check
      latency and distinguish scheduled delivery, execution and intentional skips
      ([AEMS PR #261](https://github.com/dlworrell/AEMS/pull/261), report
      `fitment-source-latency-191.md`).

**Verification:** regression matrix and actual PR/run/check links. A reviewer
test double is not operational evidence. **Recovery:** signed revert with
existing `fitment/source` and `fitment` protections intact.

## WO-05 — Reconcile the ecosystem census

**Owner:** Catylist/P0, with repository owners.

**Tracker:** Catylist #18/#27; CAT-PL-0001 through 0006 as applicable.

**Dependencies:** WO-04.

**Proposed first files:** one source-linked census report; inventory/decision
changes only in a subsequent bounded classification PR. Target 1-3 files each.

- [ ] Reconcile the 17 governed and 8 external entries with current accessible
      discovery, stable identities, missing/renamed/unclassified repositories
      and repository-local manifests; preserve private detail boundaries.
- [ ] Inventory all tracked scopes/remainders, actual languages, existing
      controls, pins, permissions, runner availability and unknowns.
- [ ] Give every uncovered item an owner/disposition; preserve private and
      uninstalled-target skips as gaps until an approved path qualifies them.

**Verification:** reproducible inventory comparison and explicit denominator.
**Recovery:** retain the original inventory and classification history.

## WO-06 — Settle the desired-state contract

**Owner:** AES then Catylist.

**Tracker:** [AES #3](https://github.com/dlworrell/AES/issues/3), Catylist #18.

**Dependencies:** WO-05.

**Proposed files:** owning manifest/requirement contract, its schema and
valid/invalid compatibility fixtures; then Catylist inventory/validator wiring.
Split authority/implementation changes into separate PRs of at most five files.

- [x] Resolve fields/applicability and old-manifest compatibility with AES authority
      ([AES PR #59](https://github.com/dlworrell/AES/pull/59)).
- [ ] Bind desired state to pinned standards/evaluator revisions, scope coverage
      and observed required-check identities without inventing required names.
      Partly done: the inventory declares scopes and confirmed checks
      ([ADR-0022](../docs/adr/ADR-0022-inventory-desired-state.md)); standard and
      evaluator revisions are not pinned.
- [ ] Reject contradictory identity, unknown applicability and incompatible
      schema versions; retain existing valid manifest compatibility evidence.

**Verification:** schema and compatibility vectors in each owning repository.
**Recovery:** documented prior-reader/version compatibility path.

## WO-07 — Qualify closure semantics in bounded increments

**Owner:** AEMS; Catylist retains contract/decision authority.

**Tracker:** CAT-IMP-001, CAT-PL-0101 through 0106; Catylist #23.

**Dependencies:** WO-06.

**Proposed files:** existing closure/schema reader, focused semantic validator,
positive/negative fixtures and enforcement-boundary evidence. Split uniqueness,
reference, evidence and authority checks into separate 3-5-file increments.

- [ ] Reject duplicate identities and unresolved relationships deterministically.
- [ ] Reject unsupported evidence/authority claims and retain uncertainty;
      valid records round-trip without losing provenance.
- [ ] Preserve the existing bounded E0 closure decision and version compatibility;
      no schema pass is promoted to production readiness.

**Verification:** positive/negative contract vectors and independent repeat runs.
**Recovery:** compatible readers and preserved original records.

## WO-08 — Prove template generation and P0 remediation

**Owner:** repo_templates then P0, assessed by AEMS.

**Tracker:** Catylist #27; CAT-PL-0201 through 0206.

**Dependencies:** WO-07.

**Proposed files:** repository wiring template, golden fixture/test, generator
or remediation component, and owning documentation. Separate clean bootstrap,
legacy recovery and upgrade behavior into their own small PRs.

- [ ] Versioned clean input generates materially equivalent governed output.
      In review for the C templates:
      [repo_templates PR #43](https://github.com/dlworrell/repo_templates/pull/43).
- [ ] AEMS independently assesses the generated fixture and rejects missing controls.
- [ ] Deliberately inconsistent legacy input preserves ambiguous intent, rights,
      history and open gaps; upgrade/revert behavior is demonstrated.

**Verification:** existing CAT-REV-002 fixtures A/B and deterministic reruns.
**Recovery:** generated-source/version map and signed migration reversal.

## WO-09 — Qualify the crypto pilot and adoption decisions

**Owner:** code-noodling/AEMS; AES owns standard adoption.

**Tracker:** ADR-0007 pilot; ADR-0009 CQL-G01 through G10; existing AEMS addendum.

**Dependencies:** WO-08 and qualified WO-01/02 publication path.

**Proposed files:** extraction/profile configuration, thin caller, focused
negative fixtures and scope evidence. Split each qualification family into
reviewable increments; no single omnibus implementation of all ten criteria.

- [ ] Demonstrate local/CI rule agreement, trusted evaluator substitution
      refusal, exact checkout-to-database lineage and artifact verification.
- [ ] Demonstrate actual fork isolation, missing/partial-output refusal,
      wrong subject/artifact/producer/event rejection and complementary coverage.
- [ ] Record actual named check, controlled failure/corrected acceptance,
      accountable disposition, operating budget and owner transition decision.

**Verification:** all CQL-G01 through G10 evidence linked to the actual profile.
Pilot remains report-only until the applicable transition is approved.
**Recovery:** prior known-good pins and separately recorded promotion reversal.

**Owning AES follow-ups:** derive DEV-001/BLD-001 and any outstanding
file-identity/licensing obligations from pilot evidence; propose adoption and
compatibility per standard. These are separate owner-reviewed work orders,
not standards adopted by this plan. No experimental cryptography clearance.

## WO-10 — Complete code-noodling scope migration

**Owner:** code-noodling maintainer/P0.

**Tracker:** [Catylist #28](https://github.com/dlworrell/Catylist/issues/28).

**Dependencies:** WO-09 and applicable AES dispositions.

**Proposed files:** manifest, Prime/dice scope evidence, scoped CI entrypoint,
root caller and migration report. Separate rights/provenance changes if the
first increment would exceed five files.

- [x] Add `prime-number-suite/` as a top-level scope retaining its dice subtree;
      preserve the existing crypto/election scope identities (code-noodling
      [manifest](https://github.com/dlworrell/code-noodling/blob/main/aes-manifest.yaml)).
- [ ] Conserve findings/dispositions across scope and remainder; all tracked
      governed files have exactly one owner and justified applicability.
- [ ] Complete approved rights/file-identity/provenance coverage and prove only
      affected project jobs run, with independent remainder coverage.

**Verification:** ownership plan, re-key conservation, per-scope CI and retained
wrong-subject provenance rejection. **Recovery:** manifest/ledger revert together.

## WO-11 — Qualify the private evidence path

**Owner:** AEMS/P0 and each private repository owner.

**Tracker:** existing private-parity work, Catylist #23/#27.

**Dependencies:** census from WO-05, contracts from WO-07, applicable pilot profiles.

**Proposed files:** private profile/output contract, focused confidentiality
fixtures and private adoption evidence. Keep detailed records in the owning
private repositories; public plan/report gets only permitted status.

- [ ] Define private executor, existing authorization, audience, retention and
      supported attestation/fallback capabilities without credential expansion.
- [ ] Demonstrate private/mixed results cannot reach public sinks; verify exact
      subject/artifact and wrong-producer refusal inside the private boundary.
- [ ] Record resolved applicability or explicit blockers for both inventoried
      private repositories; public skip is never counted as coverage.

**Verification:** controlled confidentiality and provenance cases, private
recovery exercise. **Recovery:** stop affected output and retain restricted evidence.

## WO-12 — Enroll one portfolio row at a time

**Owner:** P0 plus the owning repository maintainer.

**Tracker:** Catylist #27/#23 and each existing repository issue.

**Dependencies:** applicable WO-09 profile; WO-10 exemplar; WO-11 for private rows.

**Proposed files per increment:** local manifest, thin pinned caller,
profile/evidence record and local ADR pointer as needed. Split larger
remediation; repeat across every row in plan 3.3.

- [ ] Repository/scopes/remainder have exhaustive applicability and file ownership.
- [ ] The exact-subject pinned evaluation emits honest outcomes and dispositions;
      rights, build, security, closure and provenance obligations are accounted for.
- [ ] Repository owner accepts migration/recovery evidence; completion is linked
      to the deployed revision, with remaining gaps still visible.

**Verification:** normal local/hosted checks plus profile-specific negatives;
no copying a pilot pass to another repository. **Recovery:** prior local pins,
manifest and conserved evidence under a signed PR.

## WO-13 — Promote only qualified named checks

**Owner:** each repository maintainer; AEMS supplies evidence.

**Tracker:** Catylist #23 and repository-specific transition record.

**Dependencies:** the relevant WO-12 adoption package and applicable AES adoption.

**Proposed files:** repository transition/evidence record and proposed
ruleset/desired-state delta. Operational application follows its existing
owner-reviewed procedure; it is not done by this plan.

- [ ] Observe actual check name, trusted App/producer, intended branch/scope,
      successful case and controlled rejection before making it required.
- [ ] Missing/failed/skipped assessment is indeterminate; unchanged unrelated
      projects do not cause unnecessary builds; existing gates remain intact.
- [ ] Retain exact-head owner decision, previous configuration, migration window,
      tested recovery and post-transition enforcement evidence.

**Verification:** controlled failure blocks; corrected exact subject succeeds.
For fitment keep the actual required Ring 0 producer, currently App `5474337`,
subject to a fresh identity check. **Recovery:** approved scoped transition
procedure; no standing bypass or agent-approved relaxation.

## WO-14 — Verify ecosystem operation and handoff

**Owner:** Catylist with repository owners; CAT-REV-002 reviewer as authorized.

**Tracker:** Catylist #14, CAT-PL-0401 through 0410, existing CAT-REV-002 record.

**Dependencies:** all applicable repository rows and transitions above.

**Proposed files:** source-derived rollout report, source-linked continuity
updates and owning operational runbooks. Separate report and source corrections.

- [ ] Reproduce governance, bootstrap, legacy remediation, standards propagation,
      publication and release/restore scenarios; test full versus partial drift.
- [ ] Reconstruct all coverage/pins/decisions/gaps from a fresh session; record
      compute cost, reviewer time, queue latency and recovery observations.
- [ ] Apply the existing CAT-REV-002 entry/independence criteria; close only
      supported claims, retaining research limits and absent hardware evidence.

**Verification:** exact-source end-to-end evidence and independent reconstruction.
**Recovery:** stop expansion, preserve failures, and activate the smallest owning
repair before any renewed completion/production declaration.

## Checkpoint record

- [x] Plan decided at its exact published head: Donovan merged [PR #66](https://github.com/dlworrell/Catylist/pull/66)
      at `ab86df2` on 2026-11-30 (merge commit `e565780`).
- [ ] Stage A completed: evidence publication and operational prerequisites qualified.
- [ ] Stages B-D completed: authority, shared contracts and generation/recovery proven.
- [ ] Stages E-F completed: pilot and complete monorepo migration evidenced.
- [ ] Stage G completed: every governed row and scope/remainder accounted for.
- [ ] Stage H completed: named-check transitions, drift and recovery exercised.
- [ ] Final claim has no hidden unsupported, private, unavailable or deferred coverage.

On every handoff retain the active WO, exact PR/head, verified publication
status, observed check outcomes, blockers, owner decision and next smallest
action. A green operational run that skipped review supplies no new review
qualification. A merged plan supplies no implementation completion evidence.
