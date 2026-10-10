# Recommend a PR disposition

Review evidence and recommend one outcome. This rubric does not authorize a
merge, closure, contributor-branch write, publication or deployment. Follow the
repository's [Git workflow](git-workflow.md#keta-merge-approval) and the user's
specific authority for the next action.

| Recommendation | Use when | Evidence and next step |
| --- | --- | --- |
| Merge | The change is wanted and all applicable gates are satisfied | Identify the full current head SHA, intended base/diff, checks, required reviews, unresolved conversations and deployment effects; request specific merge approval |
| Close | The change is superseded, unwanted, redundant or cannot be accepted | Explain the concrete reason and link the replacement or remaining work; confirm closure authority |
| Fix contributor branch | The intent is sound and a bounded correction can preserve the contributor's branch | Verify explicit write authority and contributor consent where needed; designate one writer, coordinate the fix and rerun affected checks at the new full SHA |
| Take over on a new branch | The intent is sound but branch access, scope or abandoned work makes a separate branch appropriate | Start from the intended base in an isolated checkout; preserve contributor authorship and link the original PR/commits; explain the takeover and leave the original disposition explicit |

Before recommending, distinguish passed, failed, skipped, unavailable and
intentionally inapplicable checks. Missing coverage remains a blocker even when
executed checks pass. Inspect the effective repository rules and compare the
actual head again before the approved action; a changed SHA invalidates stale
evidence. Do not weaken checks, baselines or protection to make a recommendation
green.

One task owns branch writes and merge handling. Another reviewer observes and
reports; it does not start competing fixes. For a takeover, preserve author
metadata when carrying commits forward. Use an accurate `Co-authored-by` trailer
only for actual contribution, with a verified identity; do not invent an email
or claim authorship. Cite the original PR and source commits in the handoff.

A useful recommendation contains the disposition, repository/PR, full head SHA,
reason, covered and missing checks, unresolved findings, proposed writer/branch,
attribution, exact approval needed and next step. Report local preparation
separately from remote delivery.
