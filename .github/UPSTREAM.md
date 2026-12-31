# Storyella upstream updates

## Installation and scope

The destination is storyella2026/storyella-reels, default branch main. The source is the public main ref at https://github.com/VENKATESH7569/ai-reels-bot.git. There is no common merge base. Storyella's initial tree 5baee9d differs from 2b2cbe35e20e8031c9f7dcdec1b89d303900d4e6 in 16 files after ignoring CR at line endings. The paths used by the renderer match that baseline. The initial installation starts from Storyella b2c2471377ce19057717047d5bd44ceb359649bb and ports only the applicable deltas.

| Source change | Decision |
| --- | --- |
| d78118d, #46 | Port epic rotation, dramatic story direction, stages, discovery, central character metadata and tests |
| 617d541, #47 | Exclude the entire dated Karna reservation, importer, branch condition, credential and install step |
| bd3b88c39ccd75e49de4b04aeaab41effb6c9868, #48 | Port optional reviewed anime shots, motion checks, pause alignment, EPIC_CUT and tests |

The SHA in .github/upstream-main.sha becomes the integrated baseline **only when the installation reaches main**. The private preview branch contains a temporary encrypted render job. Never merge that branch into production.

## Activation

1. Review the installation diff and merge the installation PR through normal branch protection with the required code-owner approval. Do not bypass review. This repository requires an approving code owner. A PR author cannot approve their own PR.
2. In Settings → Actions → General → Workflow permissions, GitHub must allow GitHub Actions to create and approve pull requests for bot-created PRs. This setting currently blocks PR creation. Leave default token permissions read-only. The workflow never submits an approval. A separately approved GitHub App is an alternative if this setting must stay disabled.
3. After approval, use Actions → Review upstream updates → Run workflow on main. Confirm the comparison SHA and that propose, validate and finish are skipped for a no-change run. For the first pending change verify the PR and the upstream/isolated status on its exact head. No activation or bot write is implied by the fixture tests.
4. The hourly schedule runs at minute 17 UTC on a standard hosted Linux runner. GitHub may delay schedules. Checks run even with the laptop off. Proposals wait during a publishing run. Actions permissions, quotas and branch rules still apply. No paid service or billing switch is required.

## Policy

Only the trusted Storyella default branch supplies the policy and test definitions. Native Git fetches the exact trusted SHA without persisted credentials. The comparison uses public main only and no tags. No upstream branch is a push destination. The hourly no-change path reads the advertised main SHA. A temporary bare repository verifies ancestry on changes. A missing baseline or history rewrite stops the run.

The default deny policy compares modes, paths, content, local customizations and tree IDs. It treats renames as delete and add. The code rejects any deletion, executable bit, symlink, unexpected file or conflicting customization. Review the complete comparison before resolving any conflict. A conservative text scan flags common identity, credential and destination patterns. It cannot prove arbitrary source code safe.

* Only plain text in MODEL_COMPARISON.md, docs/upstream/*.txt or assets/credits/*.txt with restricted content can qualify for automatic merging. No active media qualifies. A matching baseline change travels with the same PR. Merge requires successful validation, clean checks, current main and head, branch protection, approval and an idle release window.
* Named renderer modules and their tests may get review-only patches when local content matches the ancestor. Use an explicit human review for any executable change. No automatic merge of code.
* Workflows, scripts outside the list, dependencies, auth, publishing, the sync policy, account data, media and other protected changes produce a draft reconciliation report only. Never merge a report. No proposed baseline advances for a blocked range. Review the comparison, manually port permitted changes on an independent PR and record every omission and rationale with the new baseline in that PR. Close the report when resolved. A pending or closed proposal is never force-updated or silently reopened.
* Preserve posted.json and series.json both on main and on the separate publishing-state branch, publishing_state.py, posting tags, queue, analytics, dashboard, API destinations, variables, secrets, environments, permissions, scheduling, templates and owner customizations. Resolve protected settings manually without importing upstream identities.
* The PR writer uses a disposable index and trusted paths only. It never runs proposed code. Separate validation uses the proposed Git tree, trusted tests and offline unprivileged execution for executable patches. The status job checks the head and parent again. It does not rely on another workflow being triggered by GITHUB_TOKEN. If access is denied, inspect the Actions summary. The deterministic proposal branch can be reused after fixing permissions.

## Recovery

Run `python .github/test_upstream_sync.py` for isolated fixtures and `python -m unittest discover` for the project suite. Resolve failed checks before considering any merge. Disable the sync workflow if repeated failures require investigation. Leave publishing alone.

To roll back, branch from current main, revert the affected squash commit (or use `git revert -m 1` for a true merge commit), inspect the diff and open a revert PR. Restore the previous upstream SHA in the same PR. For the first installation, revert its added baseline and workflow together. Exclude live state files if present. Never revert publishing-state, delete reservations or trigger an upload during rollback. Verify the history backend and run tests before normal approval.
