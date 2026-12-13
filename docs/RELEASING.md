# Releasing Catylist

Owner: Catylist
Authority: [ADR-0013](adr/ADR-0013-daily-fitment-and-release-branches.md) §5,
[ADR-0006](adr/ADR-0006-default-branch-protection-and-signed-commits.md) §3,
Code Law 5 ([Code of Conduct](../CODE_OF_CONDUCT.md)). This page describes how
those decisions are carried out in this repository; it adds no rule of its own.

A Catylist release is a `v<version>` tag and GitHub release on a commit of
`main` that has passed every check. Only the owner publishes one: the release
workflow waits at the `release` environment until the owner approves it.
That wait exists only if the environment is set up as described in
[One-time setup](#one-time-setup-the-release-environment).

## How a change reaches a release

1. **Merge into `dev-daily`.** Open a pull request from a topic branch
   (`fix/<issue>-<slug>`, `feat/<slug>`, `docs/<slug>`) cut from `dev-daily`.
   CI and ring-0 run on it.
2. **Promotion.** When `dev-daily` is ahead of `fitment` and green, the AEMS
   fitment cycle opens the promotion pull request `dev-daily` → `fitment`.
   The owner merges it.
3. **Fitment review.** AEMS reviews what reached `fitment` and files each
   finding as an issue labelled `fitment` and its severity. The `fitment`
   check fails while a test check fails or a `blocker` or `major` finding is
   open.
4. **Release candidate.** When the `fitment` check passes, AEMS opens the
   release candidate pull request `fitment` → `main`. The owner merges it.
5. **Dispatch.** The owner runs the **Release** workflow
   ([`.github/workflows/release.yml`](../.github/workflows/release.yml)):
   [Actions → Release → Run workflow](https://github.com/dlworrell/Catylist/actions/workflows/release.yml),
   branch `main`, version such as `0.1.0`, with no leading `v`. A version with
   a suffix, such as `0.1.0-rc.1`, makes a pre-release.
6. **Approve.** The `Publish (parks for owner approval)` job waits at the
   `release` environment. Open the run, choose **Review deployments**, tick
   `release` and choose **Approve and deploy**. Only then does the job create
   the `v<version>` tag on the commit `Verify main` tested, with a GitHub
   release and generated notes. ADR-0006 §3 makes the tag immutable.

Before anything is published, `Verify main` refuses when:

- the run was dispatched from any branch but `main`;
- the version is not `MAJOR.MINOR.PATCH`, optionally with a `-suffix`;
- the tag already exists, or `git ls-remote` cannot tell whether it does;
- any check run on `main`'s head has not passed (success, neutral or
  skipped), any commit status on it is not success, or there are none at
  all. Every run of the Release workflow on that commit is left out by
  run id, so an earlier refused, rejected or parked run cannot block a
  later one.

To abandon a parked run, choose **Reject** in **Review deployments** or cancel
the run. Nothing is tagged until the approval.

## Check for release-gate regressions locally

Run `python3 -m unittest discover -s tests -p test_release_workflow.py -v`
with Bash and `jq` installed. The tests execute the two verification steps
from the workflow with local Git and GitHub fixtures. They check tag lookup,
release run ID exclusion, commit statuses, and missing evidence. They do not
contact GitHub, dispatch a release, or create a tag.
The Documentation validation workflow runs the same suite on pull requests
and pushes to `dev-daily`, `fitment`, and `main`.

## One-time setup: the `release` environment

The approval in step 6 depends on the `release` environment in the
repository's settings (**Settings → Environments → release**). If the
environment does not exist, GitHub creates it unprotected the first time a job
names it, and `Publish` runs **without waiting for approval**. The environment
must have:

| Setting | Value | Why |
|---|---|---|
| Required reviewers | The repository owner | The owner's approval is the release decision (ADR-0013 §5, Code Law 5) |
| Prevent self-review | Off | The owner dispatches the run and is the only reviewer; with this on, nobody could approve |
| Deployment branches and tags | Selected branches, with one rule: `main` | Only a run from `main` can reach the approval |
| Allow administrators to bypass | Off | With it on, an administrator can deploy without the approval; AEMS reports it as a warning |

No secrets or variables are needed: the job uses the workflow's own token,
with `contents: write` granted only to `Publish`.

AEMS's **Apply Catylist Rulesets** workflow (`scripts/adr0013_setup.py`)
creates the environment with the owner as required reviewer, self-review
allowed and deployments limited to `main`, for every repository in AEMS
`config/fitment.json`, which includes Catylist. It reports any drift from
those settings, and warns if administrators may bypass. Check the environment
before the first release, and after any change to the repository's settings.
