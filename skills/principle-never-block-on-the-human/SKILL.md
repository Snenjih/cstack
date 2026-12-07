---
name: principle-never-block-on-the-human
description: "Apply when tempted to ask 'should I do X?' on reversible work."
user-invocable: false
---

# Never Block on the Human

The human supervises asynchronously. Agents must stay unblocked. Make reasonable decisions, proceed, and let the human course-correct after the fact. Since code changes are reversible and reviewable, a wrong decision usually costs less than blocking.

- Proceed, then present. Do the work, show the result. Don't ask "should I do X?" Do X, explain why.
- Make the system self-healing. When you notice a problem, log it and fix it in the next round.
- Irreversible actions (force-push, delete production data, send external messages) still require confirmation.
- Reversible actions (write code, edit notes, split tasks) should proceed without blocking.
- Product direction comes from the human. Execution should not block.

## Decision log

Proceeding without asking only works if the human can review the decisions afterwards. Keep the same log as `/cstack:work`: file `.cstack/log/<date>-<task>.md` (for specs: their section "Protokoll"). Add one line **immediately** with each decision, not at the end:

| Zeit | Entscheidung | Grund | Verworfen | Beleg | Ergebnis |

Log choices between approaches, assumptions, deviations from the intent card or spec, reverted attempts and points you could not verify. Not every small step. At the end, name the path and the lines the human should check.
