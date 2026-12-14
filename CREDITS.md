# Credits

Adopted or adapted content, each with its source and the copyright notice of the MIT license. All content is written in English, except the German README (`README.de.md`).

| Building block | Source | Changes |
|---|---|---|
| `skills/work`, `agents/verifier.md` | pstack (`poteto-mode`, playbooks, `architect`, `correct`, principles) | Shortened, native to Claude Code, own autonomy rules and intent card |
| `skills/verify-setup` | pstack (`create-verification-skill`, `maintain-verification-skill`) | Merged, shortened, Tauri and Swift added |
| `how`, `why`, `architect`, `arena`, `interrogate`, `blast-radius`, `correct`, `bro` | pstack | Shortened, Claude models |
| `deslop` | pstack (`comment-sicko`, `no-comments`), cursor-team-kit (`deslop`) | Merged |
| `grilling`, `grill-me`, `to-spec` | mattpocock/skills @ b2fb441 | `to-spec` writes locally instead of into the issue tracker |
| `to-spec`, `to-concept` (new version) | own formats from Ciel and Regie-utils | Replaced, building on mattpocock `to-spec` |
| `principle-guard-the-context-window`, `principle-encode-lessons-in-structure` | pstack (principles) | Guard rule newly worded from a thin template |
| `principles`, `in-your-own-words`, `work/playbooks/{investigation,performance,large}.md` | pstack (principles, `figure-it-out`, `show-me-your-work`) | Seventeen principles in one file, shortened |
| `principle-never-block-on-the-human` | pstack (principles) | Decision log added |
| `statechart` | pstack (`statechart`) | Only the presentation rules adopted (state names, edge limit, regions, markings), TLA+/Lean tooling left out, reduced to Mermaid |
| `reframe` | pstack (`reframe`), own `in-your-own-words` | Extended with a restatement in own words and an expert prompt |
| `agents/structure-reviewer.md` | thermos (`thermo-nuclear-code-quality-review`) | Shortened |
| `handoff`, `reflect`, `work/playbooks/prototype.md`, rules in `work` | pstack (playbooks, `reflect`), dyl-stack (`dyl-mode`) | Shortened |
| `docs/CLAUDE.md` | pstack (principles, `poteto-mode`, `no-prose`, `correct`), own global `CLAUDE.md` | Shortened to judgment calls |
| `audit` (`gate.md`, verifier step, history, coverage, error paths in `checklist.md`) | Claude-BugHunter (`triage-validation`, `regression-hunting`, `hunt-exceptional-conditions`, coverage ledger) | Ideas newly worded, transferred from security findings to code audit findings |
| `skills/pr` | mattpocock/skills (`pr`), whose choice of representation comes from `show-me` by Dex Horthy (Humanlayer); pstack (`make-pr-easy-to-review`) | Merged, shortened, conflict check and approval rules added |
| `work/playbooks/bugfix.md`, additions in `agents/verifier.md`, `audit`, `to-spec`, `to-concept`, `grill-me`, `reflect/writing.md`, expand–contract | mattpocock/skills (`diagnosing-bugs`, `code-review`, `improve-codebase-architecture`, `codebase-design`, `to-spec`, `to-tickets`, `wayfinder`, `domain-modeling`, `implement-spec`, `writing-for-agents`) | Individual ideas, newly worded |
| Additions in `verify-setup` (with `feature-example.md`), `work/playbooks/performance.md` | pstack (`create-verification-skill`, `maintain-verification-skill`, `benchmark-checklist`) | Shortened |
| `skills/orchestrate` | mattpocock/skills (`implement-spec`, `chief-of-staff`), pstack (`swarm`, `autopilot-full`, `poteto-mode`) | Individual ideas, newly worded, one branch and worktree, at most three in parallel |
| Rule-by-rule migration in `guard` | cloudflare/oxlint-config (`migrate-oxlint-config`, Apache-2.0) | Only the approach, newly worded |

## pstack

MIT License

Copyright (c) 2026 Lauren Tan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## mattpocock/skills

MIT License

Copyright (c) 2026 Matt Pocock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## cursor-team-kit

MIT License

Copyright (c) 2026 Cursor

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## thermos

MIT License

Copyright (c) 2026 Cursor

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## dyl-stack

MIT License

Copyright (c) 2026 Dylan Gattey

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Claude-BugHunter

Code: MIT License, Copyright (c) 2026 Sachin Sharma. Content (skill texts): Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/. Source: https://github.com/elementalsouls/Claude-BugHunter. Changes: see the table above; nothing adopted verbatim, concepts adapted.
