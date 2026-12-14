# PR description

If the repo prescribes a PR template or language, that applies. Use terms from `GLOSSARY.md` if present. The text is readable in under a minute: no introduction, no complete file list, no logs (link them). It describes the actual diff, not the plan.

## Summary

One sentence about the problem, then the smallest representation that shows the core. Usually one is enough.

| What changes | Representation |
|---|---|
| Logic, algorithm | pseudocode |
| Runtime flow | call tree |
| UI structure | component tree with relevant state and module boundaries |
| Files, responsibilities | flat file tree with one keyword per entry |
| Interaction, data flow | Mermaid |

If the structure already exists, show it as a `diff`:

```diff
 submitForm
   createSession
+    expandMention
     launchAgent
```

If most of it is new, show the whole block without `diff`.

## Evidence

**Before** and **after** from real runs: a screenshot for visible changes, otherwise test or command output, ideally the test that failed before and passes now. What could not be verified is listed as "not verified" with a reason. Do not invent evidence, show no secrets.

## Review notes

Only if the diff does not speak for itself:

- **Entry point:** where to start and in which order
- **Mechanical:** generated or renamed parts that can be skimmed
- **Check closely:** risky behavior changes

Link the issue, design doc or dashboard if they explain the intent.

## Merge risk

- **Door:** reversible or not reversible (data, migration, format, published interface)
- **Affected:** what outside the diff can break or behave differently
- **Rollout:** order of migration and deploy, if there is one
