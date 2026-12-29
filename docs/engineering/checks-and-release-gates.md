# Code review, security checks, and release gates

Catylist sets governance policy, AES defines engineering obligations, and AEMS implements shared checks and collects evidence. Each governed repository owns its code, test suite, and local workflow configuration. This guide maps the checks to their governing decisions and shows how to trace a fix from check-in to publication. See [ADR-002](../adr/ADR-002-standards-hierarchy.md) and the [Catylist Code of Conduct](../../CODE_OF_CONDUCT.md).

## What each check establishes

| Stage | What to verify | Governing decision |
| --- | --- | --- |
| Check-in and provenance | Check GitHub's signature verification for the commit under review and the required checks for the protected branch. A verified signature establishes commit provenance. CI results establish which checks ran and passed for that revision. | [ADR-0006](../adr/ADR-0006-default-branch-protection-and-signed-commits.md), [ADR-0007](../adr/ADR-0007-governed-check-in-and-shared-automation.md) |
| Code review | AEMS reviews changes on the fitment head for documentation, test coverage, and defects. Findings carry a severity and point to the reviewed range. The gate can fail if the review cannot run, a repository check fails, or a major or blocker finding remains open. Minor findings are follow-ups. | [ADR-0013](../adr/ADR-0013-daily-fitment-and-release-branches.md), [AEMS fitment guide](https://github.com/dlworrell/AEMS/blob/main/docs/engineering/fitment-cycle.md) |
| Security analysis | CodeQL findings are input to authorized review. Profiles start in report-only mode. A profile becomes required through an explicit, evidence-backed decision for that repository and scope. For a required profile, a timeout, incomplete result, or provenance failure is indeterminate and fails closed. | [ADR-0009](../adr/ADR-0009-codeql-assisted-security-review.md), [ADR-0007](../adr/ADR-0007-governed-check-in-and-shared-automation.md) |
| Regression and promotion | Repository CI runs on the relevant revision. AEMS opens an eligible promotion and Ring 0 records `fitment/source` for the exact promotion PR head. A changed head requires fresh evidence. The source check and the repository's regression results answer different questions. | [ADR-0013](../adr/ADR-0013-daily-fitment-and-release-branches.md) |
| Release and distribution | After the release candidate merges, run the release workflow on `main`. It tests the selected commit and waits for owner approval in the configured `release` environment. Publication creates the immutable version tag at the tested commit. AEMS runs `python3 -m unittest discover -s tests -v` at this stage. Check each repository's workflow for its test command. | [ADR-0013 §5](../adr/ADR-0013-daily-fitment-and-release-branches.md), [ADR-0006](../adr/ADR-0006-default-branch-protection-and-signed-commits.md), [release instructions](../RELEASING.md), [AEMS release workflow](https://github.com/dlworrell/AEMS/blob/main/.github/workflows/release.yml) |

## GitHub APIs and evidence

Paths below are relative to the GitHub REST API. Read the actual PR, check run, or release when deciding whether a fix advanced.

| Surface | Calls and evidence |
| --- | --- |
| Repository and commit identity | AEMS reads `GET /repos/{owner}/{repo}/branches/{branch}`, `GET /repos/{owner}/{repo}/commits/{ref}` and `GET /repos/{owner}/{repo}/compare/{base}...{head}` to identify branch heads, inspect commits, and follow ancestry. [Fitment implementation](https://github.com/dlworrell/AEMS/blob/main/scripts/fitment_cycle.py) |
| Pull requests and checks | The board reads `GET /repos/{owner}/{repo}/pulls`, `GET /repos/{owner}/{repo}/pulls/{number}` and `GET /repos/{owner}/{repo}/commits/{ref}/check-runs`. AEMS posts its check results through `POST /repos/{owner}/{repo}/check-runs`. Match the check name, producer, and conclusion to the exact PR head or tested revision. [Pipeline Board implementation](https://github.com/dlworrell/AEMS/blob/main/scripts/pipeline_board.py) · [Fitment implementation](https://github.com/dlworrell/AEMS/blob/main/scripts/fitment_cycle.py) |
| Security alerts | The advisory AEMS workflow reads `GET /repos/{owner}/{repo}/{kind}/alerts` for `dependabot`, `code-scanning`, and `secret-scanning`. It creates or updates a tracking issue through the Issues API. Alert details stay in GitHub's restricted Security view. The advisory issue is distinct from an explicitly required CodeQL profile under ADR-0009. [Security alerts guide](https://github.com/dlworrell/AEMS/blob/main/docs/engineering/security-alerts.md) · [Implementation](https://github.com/dlworrell/AEMS/blob/main/scripts/security_alerts.py) |
| Publication | The release workflow uses `gh release create --target` with the tested SHA after approval. The board reads `GET /repos/{owner}/{repo}/releases` and uses ancestry to determine whether the latest release contains a change. [AEMS release workflow](https://github.com/dlworrell/AEMS/blob/main/.github/workflows/release.yml) · [Pipeline Board guide](https://github.com/dlworrell/AEMS/blob/main/docs/engineering/pipeline-board.md) |

## Trace a fix that has stalled

1. Start with the repository, fix PR, and commit SHA. Follow the change through `dev-daily`, `fitment`, and `main`.
2. At the first stage without a passing result, record the exact check or job, its producer, the tested SHA, and its conclusion. Check whether the result was required, advisory, missing, failed, or cancelled.
3. If the change reached `main`, check whether the release workflow ran for that revision, whether its tests passed, whether approval is pending, and whether the published tag contains the fix.
4. If the Pipeline Board reports exhausted read budget, use the repository's PR, Actions run, and release tag for the missing evidence. [Pipeline Board guide](https://github.com/dlworrell/AEMS/blob/main/docs/engineering/pipeline-board.md)
