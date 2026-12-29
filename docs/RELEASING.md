# Releasing Catylist

Owner: Catylist
Authority: [ADR-0013](adr/ADR-0013-daily-fitment-and-release-branches.md) §5,
[ADR-0006](adr/ADR-0006-default-branch-protection-and-signed-commits.md) §3,
Code Law 5 ([Code of Conduct](../CODE_OF_CONDUCT.md)). This page describes how
those decisions are carried out in this repository; it adds no rule of its own.

## Authorize the merge and release together

On an eligible `fitment` → `main` release candidate, use **Create a merge commit**.
Replace the generated merge commit title with `Release v<version>`, for example
`Release v0.1.0` or `Release v0.1.0-rc.1`. Choose an unused version and confirm
the merge as repository owner. Use the release title in GitHub's merge dialog.
The pull request title remains the release candidate title.

GitHub starts the [Release workflow](../.github/workflows/release.yml) when the
merge reaches `main`. The workflow verifies your merge, records the release
version and commit, and waits for the documentation regression, AES compliance,
and AES-SEC-001 governance workflows on that commit. It then verifies the
commit's check runs and statuses. After those checks pass, it publishes the
release automatically at that commit. A version with a suffix produces a
prerelease. ADR-0006 makes the tag immutable.

Use a regular merge title to integrate without publishing. If a check fails,
open the Release job summary to locate the failing check and rerun it where
appropriate. You can rerun Release for the same commit and version once the
checks have passed. A code change or version change requires fresh owner
authorization. An existing tag or an unavailable verification API stops the
workflow.

## Check release-gate regressions locally

Run `python3 -m unittest discover -s tests -p test_release_workflow.py -v`
with Bash and `jq` installed. The offline fixtures check tag lookup, release
run exclusions, commit statuses, and missing evidence.
