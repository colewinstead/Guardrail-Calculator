# Issue tracker

Use the `gh` CLI for issues and specs in `colewinstead/Guardrail-Calculator`.
From the repository root, check the target with `gh repo view --json nameWithOwner`
before the first write. Use `--repo colewinstead/Guardrail-Calculator` to select
the repository explicitly where supported.

## Issue operations

- Publish a ticket or spec with `gh issue create --title "<title>" --body-file <path>`.
- Fetch a ticket with `gh issue view <number> --json number,title,body,labels,comments`.
- List tickets with `gh issue list --state open`, using `--label` as needed.
- Create a sub-issue with `gh issue create --parent <number>` or link an
  existing one with `gh issue edit <parent> --add-sub-issue <child>`.
- Record a dependency with `gh issue edit <child> --add-blocked-by <blocker>`.
  A ticket is unblocked when all blockers are closed. Check open blockers
  with `gh issue view <number> --json blockedBy --jq '[.blockedBy.nodes[] | select(.state == "OPEN")] | length'`.
- If native issue relationships are unavailable, list children on the parent
  and record `Part of #<parent>` and `Blocked by: #<blocker>` on the child
  as applicable.
- Comment with `gh issue comment <number> --body-file <path>`.
- Change labels with `gh issue edit <number> --add-label <label>` or
  `--remove-label <label>`.
- To close a ticket, post the reason as a comment, then use `gh issue close <number>`.

## Pull request triage

**PRs as a request surface: no.** Change this to `yes` to bring external pull
requests into the triage queue. Use the `gh pr` equivalents for reading,
commenting, labeling, and closing them.

## Wayfinding

Use an issue labeled `wayfinder:map` for the map and sub-issues labeled
`wayfinder:research`, `wayfinder:prototype`, `wayfinder:grilling`, or
`wayfinder:task` for its tickets. For the next ticket, take the first open,
unassigned sub-issue with no open blockers in map order. Claim it with
`gh issue edit <number> --add-assignee @me`. To resolve it, comment with the
result, close the ticket, and link the result in the map's Decisions-so-far.
