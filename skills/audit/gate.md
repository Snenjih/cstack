# Finding gate

Every finding goes through the questions in this order. A wrong answer discards the finding, except at question 6.

1. **Evidence:** Has `file:line` been read together with its surroundings? A search hit alone is not evidence.
2. **Flow:** Can the damage be written down as a concrete call path or concrete input? If not, discard.
3. **Reachable:** Is the code reached in operation, not only in tests and not as dead code?
4. **Own code:** Is the cause not in dependencies or generated code?
5. **Not intended:** Is it not recorded in `CLAUDE.md`, docs, a decision note or the changelog as a deliberate decision?
6. **Damage proven:** Is there evidence from `git log`, a test or a run? If it is missing, **downgrade** instead of discarding: "technically possible" is low until it has been shown.
7. **Not on the discard list:** pure style questions, findings without a line, duplicates where a change would not have to hit all places, findings that only say "one should at some point".

**Error case:** An error or a rejection at one spot does not prove that the check before it is missing. Check in which order the layers run before you report a "missing check".

Result per finding: confirmed, downgraded (with reason) or discarded (with the question it failed on).
