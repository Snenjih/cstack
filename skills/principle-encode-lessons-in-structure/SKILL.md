---
name: principle-encode-lessons-in-structure
description: "Apply when you catch yourself writing the same instruction a second time, or notice a recurring correction. Encode the rule as a lint, metadata flag, runtime check, or script instead of more text."
user-invocable: false
---

# Encode Lessons in Structure

If a correction repeats, the text is the symptom. Put the rule where it is enforced: lint rule, type, metadata flag, runtime check, test, hook or script (e.g. `.cstack/check.sh`).

- Before the second time, ask whether a machine can check the rule. If so, build the check and write no further sentence.
- If the solution is structural, use only the structural one. The sentence next to it goes stale and eventually contradicts it.
- Point to the authoritative source (types, config, README) instead of copying it into prose.
- If the lesson needs judgment and cannot be encoded, make the instruction more prominent and add an example of the failure case.
