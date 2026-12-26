#!/usr/bin/env python3
"""Validate Catylist's required governance files, local Markdown links, and repository inventory."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md",
    "CODE_OF_CONDUCT.md",
    "aes-manifest.yaml",
    "docs/architecture/catalyst-ecosystem.md",
    "docs/architecture/governance-model.md",
    "docs/architecture/repository-taxonomy.md",
    "docs/architecture/standards-lifecycle.md",
    "docs/architecture/decision-process.md",
    "docs/adr/ADR-0000-catylist-code-of-conduct.md",
    "docs/adr/ADR-000-governance-authority.md",
    "docs/adr/ADR-001-repository-taxonomy.md",
    "docs/adr/ADR-002-standards-hierarchy.md",
    "docs/engineering/AES-DEV-001-development-principles.md",
    "docs/engineering/SECURE-C-CXX.md",
    "docs/engineering/AES-SEC-001-waivers.md",
)
LINK_PATTERN = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

INVENTORY_PATH = "inventory/repositories.json"
TRUST_PATH = "inventory/trusted-contributors.json"
TRUST_SCHEMA = "catylist.trusted-contributors.v1"
AGENT_NAMES = {"claude", "chatgpt", "notion", "copilot"}
INVENTORY_SCHEMA = "catylist.repository-inventory.v1"
# ADR-0006 rule 1: default_branch_policy is derived from ownership.
POLICY_BY_OWNERSHIP = {
    "project-owned": "protected",
    "organizational": "protected",
    "external-reference": "excluded",
    "unclassified": "pending-classification",
}
# ADR-0022: what each protected repository should look like.
RULESET_PROFILES = {
    "protect-default-branch",
    "protect-integration-branches",
    "protect-release-tags",
}
CHECKED_BRANCHES = ("dev-daily", "fitment", "main")
APPLICABILITY = {"applicable", "not-applicable", "undecided"}
STANDARD_ID = re.compile(r"AES-(?:[A-Z]+-)?\d{3}")
# These standards have no common answer, so every entry must give its own.
STANDARDS_PER_REPOSITORY = {"AES-SEC-002"}
DESIRED_STATE_KEYS = {"integration_branches", "required_checks", "standards", "scopes"}
INVENTORY_CLASSES = {
    "authority",
    "control-plane",
    "shared-service",
    "governed-product",
    "organizational",
    "experimental",
    "external-reference",
    "unclassified",
}


def validate_required_files() -> list[str]:
    errors: list[str] = []
    for relative in REQUIRED:
        path = ROOT / relative
        if not path.is_file():
            errors.append(f"missing required file: {relative}")
        elif not path.read_text(encoding="utf-8").strip():
            errors.append(f"required file is empty: {relative}")
    return errors


def validate_manifest() -> list[str]:
    manifest = (ROOT / "aes-manifest.yaml").read_text(encoding="utf-8")
    required_tokens = (
        "schema_version:",
        "full_name: dlworrell/Catylist",
        "role: program-umbrella-and-managing-organization",
        "ownership: project-owned",
        "class: authority",
        "id: AES-DEV-001",
        "id: AES-SEC-001",
    )
    errors = [f"manifest missing declaration: {token}" for token in required_tokens if token not in manifest]
    return errors + validate_manifest_revision(manifest)


def validate_manifest_revision(manifest: str) -> list[str]:
    """ADR-0022: the manifest's inventory revision may be older than the inventory, never newer."""
    declared = re.findall(r"^  inventory_revision:[ \t]*([1-9][0-9]*)[ \t]*(?:#.*)?$", manifest, re.MULTILINE)
    if len(declared) != 1:
        return ["manifest must declare one inventory_revision, a whole number from 1"]
    try:
        current = json.loads((ROOT / INVENTORY_PATH).read_text(encoding="utf-8"))["revision"]
    except (OSError, ValueError, KeyError, TypeError):
        return []  # validate_inventory reports it
    if type(current) is int and int(declared[0]) > current:
        return [f"manifest inventory_revision is {declared[0]}, but the inventory is at {current}"]
    return []


def validate_local_links() -> list[str]:
    errors: list[str] = []
    for markdown in sorted(ROOT.rglob("*.md")):
        if ".git" in markdown.parts:
            continue
        text = markdown.read_text(encoding="utf-8")
        for target in LINK_PATTERN.findall(text):
            target = target.strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean_target = target.split("#", 1)[0]
            if not clean_target:
                continue
            destination = (markdown.parent / clean_target).resolve()
            try:
                destination.relative_to(ROOT)
            except ValueError:
                errors.append(f"{markdown.relative_to(ROOT)}: link escapes repository: {target}")
                continue
            if not destination.exists():
                errors.append(f"{markdown.relative_to(ROOT)}: missing link target: {target}")
    return errors


def _text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _check_names(value: object) -> bool:
    """One list of unique check names for each checked branch, and nothing else."""
    return (
        isinstance(value, dict)
        and set(value) == set(CHECKED_BRANCHES)
        and all(
            isinstance(names, list) and all(map(_text, names)) and len(set(names)) == len(names)
            for names in value.values()
        )
    )


def validate_baseline(baseline: object) -> list[str]:
    """ADR-0022: the state every protected repository shares."""
    label = f"{INVENTORY_PATH}: baseline"
    if not isinstance(baseline, dict):
        return [f"{label} must be an object"]
    errors: list[str] = []
    authority = baseline.get("authority")
    if not _text(authority) or not (ROOT / authority).is_file():
        errors.append(f"{label}: authority must name an existing file")
    profiles = baseline.get("ruleset_profiles")
    if not isinstance(profiles, list) or not profiles or not all(
        _text(profile) and profile in RULESET_PROFILES for profile in profiles
    ):
        errors.append(f"{label}: ruleset_profiles must list known profiles")
    integration = baseline.get("integration_ruleset_profile")
    if not _text(integration) or integration not in RULESET_PROFILES:
        errors.append(f"{label}: integration_ruleset_profile must be a known profile")
    if not _check_names(baseline.get("integration_checks")):
        errors.append(f"{label}: integration_checks must list check names for {', '.join(CHECKED_BRANCHES)}")
    standards = baseline.get("standards")
    if not isinstance(standards, list) or not standards or not all(
        _text(standard) and STANDARD_ID.fullmatch(standard) for standard in standards
    ):
        errors.append(f"{label}: standards must list AES standard identifiers")
    elif len(set(standards)) != len(standards):
        errors.append(f"{label}: standards has a duplicate")
    return errors


def validate_desired_state(state: object, label: str) -> list[str]:
    """ADR-0022: one protected repository's own part of the desired state."""
    label = f"{label}: desired_state"
    if not isinstance(state, dict):
        return [f"{label} must be an object"]
    errors: list[str] = []
    unknown = set(state) - DESIRED_STATE_KEYS - {"unresolved"}
    if unknown:
        errors.append(f"{label}: unknown field {', '.join(sorted(unknown))}")
    if not isinstance(state.get("integration_branches"), bool):
        errors.append(f"{label}: integration_branches must be true or false")

    # A value nobody has confirmed is null and explained, never guessed.
    unresolved = state.get("unresolved", {})
    if not isinstance(unresolved, dict) or not all(map(_text, unresolved.values())):
        errors.append(f"{label}: unresolved must give a reason for each field")
        unresolved = {}
    unset = {key for key in ("required_checks", "scopes") if state.get(key) is None}
    if set(unresolved) != unset:
        errors.append(f"{label}: unresolved must name exactly the fields that are null")

    if "required_checks" not in unset and not _check_names(state["required_checks"]):
        errors.append(f"{label}: required_checks must list check names for {', '.join(CHECKED_BRANCHES)}")
    elif state.get("integration_branches") is False and "required_checks" not in unset:
        unused = [branch for branch in CHECKED_BRANCHES if branch != "main" and state["required_checks"][branch]]
        if unused:
            errors.append(f"{label}: required_checks must be empty for {', '.join(unused)}, which it does not use")

    standards = state.get("standards")
    ids: list[str] = []
    for entry in standards if isinstance(standards, list) else [None]:
        if not isinstance(entry, dict) or not _text(entry.get("id")) or not STANDARD_ID.fullmatch(entry["id"]):
            errors.append(f"{label}: each standard needs an AES identifier")
            continue
        ids.append(entry["id"])
        applicability = entry.get("applicability")
        if not _text(applicability) or applicability not in APPLICABILITY:
            errors.append(f"{label}: {entry['id']}: unknown applicability {applicability!r}")
        elif applicability != "applicable" and not _text(entry.get("reason")):
            errors.append(f"{label}: {entry['id']}: {applicability} needs a reason")
    if len(set(ids)) != len(ids):
        errors.append(f"{label}: a standard is listed twice")
    for missing in sorted(STANDARDS_PER_REPOSITORY - set(ids)):
        errors.append(f"{label}: {missing} needs an entry")

    if "scopes" not in unset:
        errors.extend(_validate_scopes(state["scopes"], label))
    return errors


def _validate_scopes(scopes: object, label: str) -> list[str]:
    """ADR-0004: scopes are top-level directories with unique names and paths."""
    if not isinstance(scopes, list):
        return [f"{label}: scopes must be an array"]
    errors: list[str] = []
    for field, pattern in (("id", r"[a-z0-9]+(?:-[a-z0-9]+)*"), ("path", r"(?!\.\.?/)[A-Za-z0-9._-]+/")):
        values = [scope.get(field) if isinstance(scope, dict) else None for scope in scopes]
        valid = [value for value in values if _text(value) and re.fullmatch(pattern, value)]
        if len(valid) != len(values):
            errors.append(f"{label}: a scope has a missing or invalid {field}")
        if len(set(valid)) != len(valid):
            errors.append(f"{label}: two scopes share the same {field}")
    return errors


def validate_inventory() -> list[str]:
    path = ROOT / INVENTORY_PATH
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"{INVENTORY_PATH}: cannot read inventory: {exc}"]

    errors: list[str] = []
    if document.get("schema") != INVENTORY_SCHEMA:
        errors.append(f"{INVENTORY_PATH}: schema must be {INVENTORY_SCHEMA}")
    revision = document.get("revision")
    if not isinstance(revision, int) or isinstance(revision, bool) or revision < 1:
        errors.append(f"{INVENTORY_PATH}: revision must be a whole number from 1")
    authority = document.get("authority")
    if not isinstance(authority, str) or not (ROOT / authority).is_file():
        errors.append(f"{INVENTORY_PATH}: authority must name an existing file")
    errors.extend(validate_baseline(document.get("baseline")))

    repositories = document.get("repositories")
    if not isinstance(repositories, list) or not repositories:
        return errors + [f"{INVENTORY_PATH}: repositories must be a non-empty array"]

    seen: set[str] = set()
    for index, entry in enumerate(repositories):
        label = f"{INVENTORY_PATH}: repositories[{index}]"
        if not isinstance(entry, dict):
            errors.append(f"{label} must be an object")
            continue
        name = entry.get("full_name")
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", name):
            errors.append(f"{label}: full_name must be owner/name")
            continue
        label = f"{INVENTORY_PATH}: {name}"
        if name.lower() in seen:
            errors.append(f"{label}: duplicate entry")
        seen.add(name.lower())

        ownership = entry.get("ownership")
        if ownership not in POLICY_BY_OWNERSHIP:
            errors.append(f"{label}: unknown ownership {ownership!r}")
        elif entry.get("default_branch_policy") != POLICY_BY_OWNERSHIP[ownership]:
            errors.append(
                f"{label}: default_branch_policy must be "
                f"{POLICY_BY_OWNERSHIP[ownership]!r} for ownership {ownership!r}"
            )
        if entry.get("class") not in INVENTORY_CLASSES:
            errors.append(f"{label}: unknown class {entry.get('class')!r}")
        if (ownership == "unclassified") != (entry.get("class") == "unclassified"):
            errors.append(f"{label}: class and ownership must both be unclassified or neither")

        # Only a protected repository has a desired state.
        if entry.get("default_branch_policy") == "protected":
            errors.extend(validate_desired_state(entry.get("desired_state"), label))
        elif "desired_state" in entry:
            errors.append(f"{label}: only a protected repository may have a desired_state")

        source = entry.get("classification_source")
        if ownership == "unclassified":
            if source is not None:
                errors.append(f"{label}: unclassified entries must have a null classification_source")
        elif not isinstance(source, str) or not (ROOT / source).is_file():
            errors.append(f"{label}: classification_source must name an existing file")
    return errors


def validate_trusted_contributors() -> list[str]:
    """ADR-0011: the trusted-contributor list names verified people and agents."""
    path = ROOT / TRUST_PATH
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"{TRUST_PATH}: cannot read trusted contributors: {exc}"]
    errors: list[str] = []
    if document.get("schema") != TRUST_SCHEMA:
        errors.append(f"{TRUST_PATH}: schema must be {TRUST_SCHEMA}")
    authority = document.get("authority")
    if not isinstance(authority, str) or not (ROOT / authority).is_file():
        errors.append(f"{TRUST_PATH}: authority must name an existing file")
    seen: set[str] = set()
    for index, person in enumerate(document.get("people") or []):
        login = person.get("login") if isinstance(person, dict) else None
        if not isinstance(login, str) or not re.fullmatch(r"[A-Za-z0-9-]+", login):
            errors.append(f"{TRUST_PATH}: people[{index}].login must be a GitHub login")
            continue
        if login.lower() in seen:
            errors.append(f"{TRUST_PATH}: duplicate entry {login}")
        seen.add(login.lower())
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(person.get("verified", ""))):
            errors.append(f"{TRUST_PATH}: {login}: verified must be a date")
    for index, agent in enumerate(document.get("agents") or []):
        name = agent.get("name") if isinstance(agent, dict) else None
        if name not in AGENT_NAMES:
            errors.append(f"{TRUST_PATH}: agents[{index}].name must be one of {sorted(AGENT_NAMES)}")
            continue
        if name in seen:
            errors.append(f"{TRUST_PATH}: duplicate entry {name}")
        seen.add(name)
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(agent.get("verified", ""))):
            errors.append(f"{TRUST_PATH}: {name}: verified must be a date")
    return errors


def main() -> int:
    errors = (
        validate_required_files()
        + validate_manifest()
        + validate_local_links()
        + validate_inventory()
        + validate_trusted_contributors()
    )
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("Catylist repository validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
