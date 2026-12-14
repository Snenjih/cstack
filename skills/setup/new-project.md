# New project

Understand first, then create. Write no code and no structure before step 3 is confirmed.

## 1. Interview
Follow `../grilling/SKILL.md`, with genuine interest in the undertaking. Ask in this order, each round with a recommendation:
1. Which problem, for whom, how is it solved today? How do you recognize success?
2. What belongs in the first usable version, what explicitly does not?
3. Throwaway project, own tool or product for others? How much structure is worth it depends on this.
4. Platforms, offline, data (what, where, how sensitive), external services, cost
5. Requirements on language and framework; operation, updates, distribution

## 2. Decide the technology
Per decision (stack, architecture, data storage, module split, test strategy) two options, a recommendation, what makes it hard to change later. Settle open questions with a throwaway prototype instead of opinion. Check current versions in the docs instead of from memory.

## 3. Record and confirm
Show goal, non-goals, architecture with diagram, folder structure and decisions. Wait for an OK.

## 4. Lay the foundation
- `git`, `.gitignore`, `mise.toml` with fixed versions
- Scaffold with the framework's official tool; one end-to-end minimal path that runs (UI through data storage)
- Docs according to `docs.md`, `.cstack/project.md` as in `SKILL.md` step 3
- `../guard/SKILL.md` right away: without legacy code all rules apply strictly, including module boundaries
- First test and `../verify-setup/SKILL.md`
- On request `devcontainer.json`, CI

## 5. Handover
Name the first milestone and the way there: `/cstack:to-concept` or `/cstack:to-spec`.
