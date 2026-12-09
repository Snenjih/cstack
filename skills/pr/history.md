# Historie aufräumen

Der Inhalt bleibt gleich, nur der Zuschnitt der Commits ändert sich.

1. Voraussetzungen: sauberer Arbeitsbaum, lokaler Branch gleich `origin/<branch>`. Stammen Commits von anderen, frag zuerst.
2. Stand merken: `git rev-parse HEAD` und `git rev-parse HEAD^{tree}`.
3. `git reset $(git merge-base HEAD origin/<basis>)`, dann in Abhängigkeitsreihenfolge neu committen: Schema und generierte Definitionen, Kernlogik, Verdrahtung, Oberfläche. Tests gehören zu dem Commit, den sie prüfen. Mechanisches getrennt von Logik.
4. `git rev-parse HEAD^{tree}` muss dem gemerkten Tree gleichen. Sonst nicht pushen, sondern `git diff <alter-sha>` erklären oder zurücksetzen.
5. `git push --force-with-lease=<branch>:<alter-sha> origin <branch>`. Nenne dem Nutzer den alten SHA.

Ein Rebase auf die Basis kommt danach, nicht gleichzeitig, sonst beweist der Tree-Vergleich nichts.
