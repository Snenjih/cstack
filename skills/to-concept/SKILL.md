---
name: to-concept
description: Turns a conversation into a comprehensive concept backed by the code, and on request into phases and tasks.
disable-model-invocation: true
argument-hint: "[topic, or: tasks <concept file>]"
---

# To-Concept

Job: $ARGUMENTS

If it starts with `tasks`, follow `tasks.md`. Storage locations and formats from `.cstack/project.md` and the project's existing concepts take precedence over this skill. Before writing, read an existing large concept and match its depth.

## Standard

The concept is the source of truth for the target state. An agent without prior knowledge can cut tasks from it without guessing. A concept for a feature typically has 400 to 900 lines, a restructuring or subsystem 900 to 2000. Far below that, a finding, decision or edge case is almost always missing. Length comes from content, never from repetition.

## 1. Collect evidence

Split the undertaking into areas and have one agent each investigate the current state in the code: files with line counts, types, data model, flows, duplicates, bugs, tests, `file:line`. For large undertakings each puts a partial report under `<concept folder>/<topic>-analysis/`. Research outside role models and libraries, with source. The code is the truth, not the documentation.

## 2. Write

According to `outline.md`. Only what the user has confirmed is "decided". Write into the file section by section.

## 3. Two reviews by fresh agents

1. **Fact check:** re-check every statement about the code.
2. **Cold start:** where would one have to guess? What contradicts itself? Which goal or which decision does not appear in the roadmap?

Work in the findings and state the review status in the header.

## 4. Handover

Show path, decisions, open points with a recommendation. Ask how to continue: clarify open points (`/cstack:grill-me`, prototype), phases and tasks, spec (`/cstack:to-spec`) or directly `/cstack:work`.
