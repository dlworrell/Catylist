# Catylist

Catylist is the program umbrella and program-governance repository for the
Catalyst engineering ecosystem.

It defines the program-level architecture, project and repository
relationships, governance boundaries, decision process, lifecycle rules, and
bounded engineering-state model that connect Catalyst projects.
Project-specific implementation, standards, automation, and product authority
remain in their owning repositories.

## Responsibilities

Catylist owns:

- the Catalyst ecosystem architecture;
- the program governance model;
- PSZ boundaries, relationships, lifecycle, and lineage;
- repository taxonomy and relationship definitions;
- standards hierarchy and lifecycle integration;
- program-level architectural decision records;
- authoritative descriptions of governed projects and repositories;
- common cross-repository engineering contracts and schema namespaces.

Catylist does not replace project-local authority. The accepted authority chain
is:

```text
Catylist -> AES -> AEMS -> governed repositories
```

AES owns engineering obligations and required evidence. AEMS owns
project-management automation, assessment, reporting, evidence packaging, and
enforcement. Project repositories own their implementations and local
architecture, specifications, ADRs, tests, and operational evidence. The
current repository roles and authority boundaries are maintained in the
[Catalyst ecosystem architecture](docs/architecture/catalyst-ecosystem.md).

EWT remains an intended public, visualization, and administrative surface for
Catylist. Adoption of the common closure contract by EWT and other downstream
repositories is not yet complete.

## Governance entry points

- [Catylist Code of Conduct](CODE_OF_CONDUCT.md): the ring 0 rule that binds every governed repository and contributor ([ADR-0000](docs/adr/ADR-0000-catylist-code-of-conduct.md))
- [CAT-001 — Catalyst System Architecture](docs/architecture/CAT-001-Catalyst-System-Architecture.md)
- [CAT-002 — Engineering Representation, Closure, and Recovery](docs/architecture/CAT-002-Engineering-Representation-Closure-and-Recovery.md)
- [CAT-003 — PSZ Triangle and Recursive Engineering State](docs/architecture/CAT-003-PSZ-Triangle-and-Recursive-Engineering-State.md)
- [CAT-CON-001 — Engineering Closure Metadata Contract](docs/contracts/CAT-CON-001-Engineering-Closure-Metadata-Contract.md)
- [Engineering closure JSON Schema v1](schemas/catalyst/engineering-closure-v1.schema.json)
- [CAT-REV-002 — PSZ Architecture Update](docs/reviews/CAT-REV-002-PSZ-Architecture-Update.md)
- [Catalyst ecosystem architecture](docs/architecture/catalyst-ecosystem.md)
- [Governance model](docs/architecture/governance-model.md)
- [Repository taxonomy](docs/architecture/repository-taxonomy.md)
- [Standards lifecycle](docs/architecture/standards-lifecycle.md)
- [Decision process](docs/architecture/decision-process.md)
- [ADR-0004 — Governed Project Scopes Within a Repository](docs/adr/ADR-0004-governed-project-scopes.md)
- [ADR-0005 — Agent Instruction Files](docs/adr/ADR-0005-agent-instruction-files.md)
- [ADR-0006 — Default-Branch Protection and Signed Commits](docs/adr/ADR-0006-default-branch-protection-and-signed-commits.md)
- [ADR-0007 — Governed Check-In and Shared Automation](docs/adr/ADR-0007-governed-check-in-and-shared-automation.md)
- [Repository inventory](inventory/repositories.json) (machine-readable; authoritative under ADR-0006, with each protected repository's desired state under [ADR-0022](docs/adr/ADR-0022-inventory-desired-state.md))
- [Releasing](docs/RELEASING.md): dispatching and approving a release, and the `release` environment it needs (ADR-0013 §5)
- [Architecture decision records](docs/adr/)
- [Engineering profiles and reports](docs/engineering/)
- [Ecosystem rollout plan](tasks/plan.md) (merged by the owner in PR #66) and [work-order index](tasks/todo.md)
- [Architecture and production reviews](docs/reviews/)

ADR-0007 is accepted for every project-owned or organizational repository in
the authoritative inventory, including governed scopes and the repository-level
remainder. Implementation qualification and repository rollout retain their
own evidence and migration requirements; the decision does not certify those
steps complete.

## Current closure-contract implementation

The repository contains the first reviewable CAT-CON-001 increment:

- the adopted `0.1.0` semantic contract;
- a Draft 2020-12 JSON Schema;
- positive and negative closure fixtures;
- a deterministic Python validator; and
- a dedicated validation workflow.

This is structural `E0` evidence. Schema conformance does not prove engineering
closure or production readiness. The contract's workstream remains
`VERIFYING`, and adoption by AES, AEMS, P0, templates, tools, and governed
projects requires separately reviewed changes in those repositories.

## Engineering standards

This repository inherits:

- `AES-DEV-001: Development Principles and Check-In Discipline`;
- `AES-SEC-001: Secure C and C++ Coding Rules` for any present or future
  native-code surface.

Major governance changes require architecture or specification evidence before
implementation, documentation in the same change series, and an ADR when the
decision changes program authority, project or repository classification,
standards hierarchy, or compatibility expectations.

## Repository manifest

`aes-manifest.yaml` declares this repository's role, authority paths, governing
standards, and relationships to the rest of Catalyst.

## Current maturity

Catylist is active and is evolving from a minimal umbrella repository into the
authoritative program-level governance specification for Catalyst. CAT-001,
CAT-002, and CAT-003 are adopted architecture (ADR-0018). CAT-CON-001 is a
merged implementation increment with Adopted document status (ADR-0018);
adoption by downstream repositories and production-baseline qualification
are still open. Prior review artifacts remain preserved and
addressable as lineage rather than being rewritten out of history.
