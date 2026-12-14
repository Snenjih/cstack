---
name: to-spec
description: Turns a conversation or concept into an extensive spec that an agent can work through without follow-up questions.
disable-model-invocation: true
argument-hint: "[name or concept file]"
---

# To-Spec

Topic: $ARGUMENTS

A spec is a work order for an agent that does not know this conversation. No new interview.

Storage locations and format from `.cstack/project.md` and `docs/specs/README.md` take precedence over this skill. Before writing, read the project's largest existing spec and match its depth and density.

## Standard

Nothing has to be guessed. A small feature typically has 150 to 250 lines, a module or restructuring 350 to 700, densely written. Split anything larger into several specs with references. Length comes from decisions, never from repetition.

## Procedure

1. **Investigate.** Read the concept and the affected code, for several areas with parallel agents: existing building blocks, real names, build targets, test patterns. For problems, measure instead of guessing.
2. **Open points first.** Name the planned check points and decisions that neither the conversation nor the code answers. If there are many, recommend `/cstack:grill-me`.
3. **Write** according to `template.md`, section by section into `docs/specs/<name-kebab>.md`.
4. **Two reviews by fresh agents:** fact check against the code; cold start ("Where would you have to guess? Which done criterion cannot be verified? Which behavior is missing from the packages?"). Fix the findings.
5. **Approval.** Show path, packages, assumptions and open points. Set the status to `approved` only after the OK and name the start:

       /cstack:work docs/specs/<name>.md
       /cstack:orchestrate docs/specs/<name>.md   (with subagents)
