---
name: principle-encode-lessons-in-structure
description: "Apply when you catch yourself writing the same instruction a second time, or notice a recurring correction. Encode the rule as a lint, metadata flag, runtime check, or script instead of more text."
user-invocable: false
---

# Encode Lessons in Structure

Wiederholt sich eine Korrektur, ist der Text das Symptom. Lege die Regel dorthin, wo sie erzwungen wird: Lint-Regel, Typ, Metadaten-Flag, Laufzeitprüfung, Test, Hook oder Skript (z. B. `.cstack/check.sh`).

- Frag vor dem zweiten Mal, ob eine Maschine die Regel prüfen kann. Wenn ja, baue die Prüfung und schreibe keinen weiteren Satz.
- Ist die Lösung strukturell, nutze nur die strukturelle. Der Satz daneben veraltet und widerspricht ihr irgendwann.
- Verweise auf die maßgebliche Quelle (Typen, Config, README), statt sie in Prosa zu kopieren.
- Braucht die Lehre Urteilskraft und lässt sich nicht kodieren, mach die Anweisung auffälliger und füge ein Beispiel für den Fehlerfall hinzu.
