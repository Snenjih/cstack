---
name: principle-guard-the-context-window
description: "Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summaries in the main thread, not raw payloads."
user-invocable: false
---

# Guard the Context Window

An overfull context degrades thinking, causes compaction errors and stops progress. The main thread holds decisions and results, not raw data.

- **Bulk to subagents.** Large logs, traces, transcripts, broad searches and files you only skim for something are read by a subagent. It returns the reduced result: finding, evidence (`file:line`), open questions.
- **Scope the task tightly.** Give the subagent the question, paths and desired return format. It should deliver a summary, not raw output.
- **Limit phases.** A few files and a clear scope per phase. If the phase no longer fits into the context, split it.
- **Read selectively.** Search first, then read only the needed excerpt. Do not re-read anything that has not changed.
- **Trim your own output.** Filter large command output (`head`, `grep`, counters) instead of printing everything.
- **Responsibility stays with the main thread.** Check the subagents' results before you build on them.
