---
name: guard
description: Sets up strict lints for the current project and the check script that the cstack stop hook enforces.
disable-model-invocation: true
---

# Guard

1. **Take stock.** Languages, package manager, existing lint, format, type and test commands, CI. Keep existing tools.
2. **Read `languages.md`** and run the proposed rules once to measure the number of existing violations.
3. **Show the plan and wait for an OK:** rules, new dependencies, existing violations, contents of `check.sh`, runtime.
4. **Do not block on existing code.** If there are many old violations, the check may only fail on new ones (the tool's baseline or changed files only). No mass suppressions. If the tool can do neither, switch off the failing rules visibly in the configuration and commit this green state. Then one step per rule: switch it on and fix the findings, or leave it off with a reason next to the configuration. Belongs in the plan from step 3.
5. **Comment block** (default, can be deselected): copy `comments.py` to `.cstack/`, create the baseline with `python3 .cstack/comments.py --baseline` and call in `check.sh`:

       echo "<sha256>  .cstack/comments.py" | sha256sum -c --quiet
       python3 .cstack/comments.py

   The first line with the real hash makes sure a change to the script gets noticed. It counts whole comment lines; doc comments, license headers and `// SAFETY:` are allowed, it does not see comments after code.

6. **Write `.cstack/check.sh`:** starts with `set -euo pipefail`, runs from the project root, changes no files, installs nothing, needs no network and ideally takes under two minutes. Slow tests belong in CI.
7. **Prove that it bites:** temporarily build in a violation, the check must fail, then revert, it must pass.
8. **Approval.** Show the finished script. Only after an explicit OK from the user:

       mkdir -p ~/.claude/cstack && sha256sum "$PWD/.cstack/check.sh" >> ~/.claude/cstack/trusted

   The same applies after every later change to the script. Never approve anything yourself just to calm the hook.
