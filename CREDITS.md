# Credits

Übernommene oder angepasste Inhalte, jeweils mit Quelle und Copyright-Vermerk der MIT-Lizenz.

| Baustein | Quelle | Änderungen |
|---|---|---|
| `skills/work`, `agents/verifier.md` | pstack (`poteto-mode`, Playbooks, `architect`, `correct`, Prinzipien) | Gekürzt, auf Deutsch, nativ für Claude Code, eigene Autonomie-Regeln und Intent-Karte |
| `skills/verify-setup` | pstack (`create-verification-skill`, `maintain-verification-skill`) | Zusammengelegt, gekürzt, Tauri und Swift ergänzt |
| `how`, `why`, `architect`, `arena`, `interrogate`, `blast-radius`, `correct`, `bro` | pstack | Gekürzt, auf Deutsch, Claude-Modelle |
| `deslop` | pstack (`comment-sicko`, `no-comments`), cursor-team-kit (`deslop`) | Zusammengelegt |
| `grilling`, `grill-me`, `to-spec` | mattpocock/skills @ b2fb441 | `to-spec` schreibt lokal statt in den Issue-Tracker |
| `to-spec`, `to-concept` (Neufassung) | eigene Formate aus Ciel und Regie-utils | Auf mattpocock `to-spec` aufbauend ersetzt |
| `principle-guard-the-context-window`, `principle-encode-lessons-in-structure` | pstack (Prinzipien) | Auf Deutsch, Guard-Regel aus dünner Vorlage neu ausformuliert |
| `principles`, `in-your-own-words`, `work/playbooks/{investigation,performance,large}.md` | pstack (Prinzipien, `figure-it-out`, `show-me-your-work`) | Siebzehn Prinzipien in einer Datei, gekürzt, auf Deutsch |
| `principle-never-block-on-the-human` | pstack (Prinzipien) | Entscheidungsprotokoll ergänzt |
| `statechart` | pstack (`statechart`) | Nur Darstellungsregeln (Zustandsnamen, Kantenlimit, Regionen, Markierungen) übernommen, TLA+/Lean-Tooling weggelassen, auf Mermaid reduziert, auf Deutsch |
| `reframe` | pstack (`reframe`), eigenes `in-your-own-words` | Auf Englisch, um Wiedergabe in eigenen Worten und Experten-Prompt ergänzt |
| `agents/structure-reviewer.md` | thermos (`thermo-nuclear-code-quality-review`) | Gekürzt, auf Deutsch |
| `handoff`, `reflect`, `work/playbooks/prototype.md`, Regeln in `work` | pstack (Playbooks, `reflect`), dyl-stack (`dyl-mode`) | Gekürzt, auf Deutsch |
| `docs/CLAUDE.md` | pstack (Prinzipien, `poteto-mode`, `no-prose`, `correct`), eigene globale `CLAUDE.md` | Auf Ermessensfragen gekürzt, auf Englisch |
| `audit` (`gate.md`, Verifier-Schritt, Verlauf, Abdeckung, Fehlerpfade in `checklist.md`) | Claude-BugHunter (`triage-validation`, `regression-hunting`, `hunt-exceptional-conditions`, Coverage-Ledger) | Ideen neu formuliert, auf Deutsch, von Security-Funden auf Code-Audit-Funde übertragen |
| `skills/pr` | mattpocock/skills (`pr`), dessen Darstellungsauswahl aus `show-me` von Dex Horthy (Humanlayer); pstack (`make-pr-easy-to-review`) | Zusammengelegt, gekürzt, auf Deutsch, Konfliktprüfung und Freigaberegeln ergänzt |
| `work/playbooks/bugfix.md`, Zusätze in `agents/verifier.md`, `audit`, `to-spec`, `to-concept`, `grill-me`, `reflect/writing.md`, Expand–Contract | mattpocock/skills (`diagnosing-bugs`, `code-review`, `improve-codebase-architecture`, `codebase-design`, `to-spec`, `to-tickets`, `wayfinder`, `domain-modeling`, `implement-spec`, `writing-for-agents`) | Einzelne Ideen, neu formuliert, auf Deutsch |
| Zusätze in `verify-setup` (mit `feature-example.md`), `work/playbooks/performance.md` | pstack (`create-verification-skill`, `maintain-verification-skill`, `benchmark-checklist`) | Gekürzt, auf Deutsch |
| `skills/orchestrate` | mattpocock/skills (`implement-spec`, `chief-of-staff`), pstack (`swarm`, `autopilot-full`, `poteto-mode`) | Einzelne Ideen, neu formuliert, auf Deutsch, ein Branch und Worktree, höchstens drei parallel |
| Regelweise Umstellung in `guard` | cloudflare/oxlint-config (`migrate-oxlint-config`, Apache-2.0) | Nur das Vorgehen, neu formuliert |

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

Code: MIT License, Copyright (c) 2026 Sachin Sharma. Inhalte (Skill-Texte): Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/. Quelle: https://github.com/elementalsouls/Claude-BugHunter. Änderungen: siehe Tabelle oben; nichts wörtlich übernommen, Konzepte angepasst.
