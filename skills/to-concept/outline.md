# Outline of a concept

Numbered sections with `§` references. Only what really does not apply is left out.

**Header**
- `# <Name>: Concept`
- `> **Status:**` state of decisions and tasks, evidence base, review status, which sections are evidence, binding or open. No change history.
- Table of contents

**§0 Reading guide for agents without prior knowledge:** what it is about (3 sentences), reading order, partial reports per area, working rules and stop conditions, gate commands, relation to ongoing work, ID legend and evidence markers (verified / assumption)

**§1 Mission and vision:** target state in the user's words, observed problem, complete list of goals, non-goals

**§2 Decisions (binding):** tables with IDs: decided by the user (with date), accepted recommendations, derived consequences

**§3 Current findings (verified in the code, with commit state):** numbers at a glance, findings per area with evidence, **corrections to assumptions** of the user or the documentation (assumption, finding, consequence)

**§4 Target architecture:** guiding principles, modules and owners, import rules and how they are enforced, folder structure and mapping today → target, what is deliberately not abstracted, recipes "how to extend it"

**§5 Areas (target):** per area responsibility, types and data model, interfaces, flows with diagram, behavior, edge cases, error cases

**§6 Delete and merge:** evidenced candidates

**§7 Immediate fixes**, independent of the restructuring

**§8 Roadmap:** phases with goal, content, precondition, acceptance; each ends in a runnable state

**§9 Test and safeguard strategy**, including guardrails against relapse

**§10 Open points:** separated into **questions** (can be phrased sharply now, each with a recommendation and a way to the answer: conversation, research, prototype or manual work) and **still unclear** (foreseeable, but not yet expressible as a question; do not break down in advance)

**Afterwards:** risks and countermeasures, rejected variants with reason, glossary, references and doc maintenance, appendices (tables, schemas)
