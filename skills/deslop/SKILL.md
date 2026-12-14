---
name: deslop
description: Removes AI slop and superfluous comments from the diff without changing behavior.
disable-model-invocation: true
---

Scope: $ARGUMENTS (if none is given: diff against the base branch including the working directory)

- Delete **comments**, except license headers, public API docs, behavior forced by external systems and links to issues that explain a constraint. When in doubt, delete.
- If a comment explains a surprise in your own code, deleting is not enough: rename, extract or type it. Report anything bigger as open.
- If a comment warns ("do not change"), propose a type, test or lint that enforces it.
- Fix defensive checks and `try/catch` on trusted paths, `any` and casts to get around types, lint suppressions, deep nesting, breaks with the surrounding style.

Then run the checks. Report briefly what was removed and what is open.
