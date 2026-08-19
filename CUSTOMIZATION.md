# Customization Strategy

This fork stays close to [Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) so upstream fixes and improvements remain easy to adopt.

## Branch policy

- `master` mirrors upstream and should not contain product-specific changes.
- `agent/customization-foundation` is the integration branch for our work.
- Feature work should use short-lived branches created from the integration branch.
- Changes should return through pull requests with automated checks.

## First implementation milestone

Build one narrow, measurable workflow before adding general autonomy:

1. Define the operator and end-user problem.
2. Specify allowed tools, data sources, and approval boundaries.
3. Implement a single end-to-end agent workflow.
4. Add evaluation cases for success, failure, cost, and latency.
5. Run it in a non-production environment with human approval for external actions.
6. Promote only after the evaluation criteria pass.

## Architecture guardrails

- Keep custom code isolated from upstream modules where practical.
- Prefer configuration, plugins, blocks, and adapters over changes to core internals.
- Keep secrets in environment variables or a managed secret store; never commit them.
- Require explicit approval for destructive, financial, publishing, or person-directed actions.
- Log tool calls and outcomes without storing unnecessary sensitive data.
- Pin deployment versions and review upstream changes before syncing.

## Upstream sync routine

```bash
git remote add upstream https://github.com/Significant-Gravitas/AutoGPT.git
git fetch upstream
git checkout master
git merge --ff-only upstream/master
git push origin master
```

After syncing `master`, rebase or merge it into the integration branch and run the repository's checks.

## Next decision

Choose the first workflow to implement:

- internal business automation
- customer-facing AI product
- personal research and task execution

The workflow choice determines the connectors, permissions, evaluation suite, and deployment model.
