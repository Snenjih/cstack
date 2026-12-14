---
name: statechart
description: Draws states, flows, architecture or the current state of an area as a concise Mermaid diagram, for planning and understanding.
disable-model-invocation: true
argument-hint: "[topic or area, optional: state | flow | sequence | arch]"
---

Topic: $ARGUMENTS

A diagram replaces a paragraph nobody would read. Read the code or the concept first, never draw from memory.

## 1. Choose the form

| Question | Mermaid |
|---|---|
| Which states exist, how do you switch between them? | `stateDiagram-v2` |
| How does something run step by step, with branching? | `flowchart TD` |
| Who calls whom in which order? | `sequenceDiagram` |
| Which parts exist, who depends on whom? | `flowchart LR` with a `subgraph` per layer |
| Data and its relationships? | `erDiagram` |

One question per diagram. If it needs two forms, draw two diagrams.

## 2. Draw

- **Name states by what the user or reader sees** ("Payment open", "Lease held, write pending"), not by variable or enum names. Edges name the event ("user presses play", "connection fails"), conditions in brackets: `Play [file still loading]`.
- **At most about 20 edges.** Too many: first make the states coarser (merge those that behave the same, drop irrelevant details), then move side paths into a second diagram. Never sacrifice the states on the error path.
- **Independent axes as parallel regions** (`--` in `stateDiagram-v2`) instead of the product of all combinations.
- **Every state is reachable from a start state and has an exit**, or is deliberately a final state (`[*]`). A state without an exit that is not an end is a finding, not a drawing mistake.
- **Mark what is broken, open or risky** with `classDef` (red: breaks a rule, orange: can break, dashed: planned, not built yet). Always state in a legend what the color stands for.
- Never mix current state and target state in one diagram. Label each with "As-is" or "Target".

## 3. Planning with the diagram

Before building, draw the target state and look for gaps in it: unreachable states, missing error edges, states without an owner, two places holding the same state. These gaps belong in the answer, not in the diagram.

## 4. Output

1. The diagram as a ```` ```mermaid ```` block.
2. Below it at most five lines: what it shows, what is deliberately missing, what the gaps are (with `file:line` if from code).
3. If it should be kept, put it where the project keeps concepts (`.cstack/project.md`), otherwise only into the answer. Never create a file unasked.

Render only on request, with the locally available `mmdc`. Install nothing for it.
