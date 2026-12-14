---
name: audit
description: Deep analysis of the whole project (not only the diff) for architecture, duplicates, modularity, slop, excuses, error handling, tests and guardrails.
disable-model-invocation: true
argument-hint: "[folder or focus]"
---

# Audit

Scope: $ARGUMENTS (if none is given: everything except dependencies, build output and generated code)

Only analyze first. Change no code.

## 1. Map

Read `.cstack/project.md` and `CLAUDE.md`. Collect: modules and their dependencies, lines per file, files per folder, the 20 largest files, the most frequently changed ones (`git log --since=6.months --name-only`), files that are often changed together. Use tools that do not touch the project, such as `jscpd`, `knip`, `madge`, `dependency-cruiser`, `cargo machete`, `cargo tree -d`, `vulture`. Ask before a download. Name what was not measured.

If an earlier `docs/audit/*.md` exists, read its numbers and finding list for the comparison in step 4, plus the rejected suspicions and the restructurings the user turned down. They are only reported again if the evidence has changed, with a note saying so.

Without a given focus, frequently changed areas come first: that is where a restructuring pays off.

Also count the comments, without writing anything into the project: without a baseline, `python3 <folder of these skills>/../guard/comments.py` lists every file with its count.

## 2. Investigate in parallel

One `Explore` agent per perspective from `checklist.md`. Give each one: the map, the scope, its section of the checklist **verbatim**, the "Rules for everyone" and the finding format. For large projects, split by module as well.

## 3. Check

Run every finding through the gate in `gate.md`. What fails there is dropped or downgraded. Merge findings with the same cause: ten symptoms of one missing module are one finding.

Then, for each finding with severity high (at most 15), start a `verifier` agent without your context. Give it only the finding with its evidence and the task to **refute** it: re-read the evidence, trace the call path, look for an explanation that invalidates the finding. Record the outcome as status (confirmed, downgraded, refuted). Refuted findings go into the list of rejected suspicions.

## 4. Report

`docs/audit/<date>.md`:
1. Overall picture in five sentences and the three most important causes
2. Numbers
3. Since the last audit: new, fixed and still open findings, numbers in comparison (lines of the largest files, comments, cycles, duplicates). If there was none: "first audit", the section is omitted
4. Main findings (at most 15), sorted by damage times change frequency, with status
5. Target picture for the affected parts, with a diagram today → target
6. Order: what first because other things build on it; quick wins separately
7. Guardrails that prevent a relapse
8. Further findings as a list, and rejected suspicions
9. Coverage: table of checklist section A–H × module, each cell finding, clean or not checked. The agents report their coverage at the end for this

## 5. Next

Show the short version and ask what gets tackled. If the user turns down a restructuring for a lasting reason, record finding and reason in the report. Work it out with `../grilling/SKILL.md`, record it with `../to-concept/SKILL.md` or `../to-spec/SKILL.md`, fix it with `../work/SKILL.md`, one finding after another, with behavior pinned down beforehand.
