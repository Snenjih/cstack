# Schreiben für Agents

- Jeder Satz muss das Verhalten gegenüber dem Standard ändern. Sonst ganz streichen.
- Jeder Fakt steht an einer Stelle. Was Code, Konfiguration oder `--help` sagen, nicht wiederholen.
- Jeder Schritt endet mit einer prüfbaren Bedingung ("jede Feature-Datei verglichen" statt "Doku prüfen").
- Das Zielverhalten beschreiben. Verbote nur als harte Leitplanke, mit der Alternative daneben.
- Was nur ein Zweig braucht, in eine eigene Datei mit Verweis, der sagt, wann man sie liest.
- Ein Skill ist nur dann vom Modell aufrufbar, wenn der Agent ihn selbst finden muss. Seine `description` kostet in jeder Session Kontext. Sonst `disable-model-invocation: true`.
