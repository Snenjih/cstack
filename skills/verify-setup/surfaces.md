# Oberflächen steuern

- **Web:** Playwright (vorhandenes Setup oder der Playwright-MCP). Rollen, Labels, `data-*` statt Koordinaten. Konsole und Netzwerk mitprüfen.
- **Tauri:** Die Weboberfläche allein deckt Rust-Befehle nicht ab. Für die echte App `tauri-driver` (WebDriver, Linux und Windows; unter Linux zusätzlich `WebKitWebDriver`, headless mit `xvfb-run`). Prüfe das gegen die aktuelle Tauri-Doku. Mocks für `invoke` gelten nicht als Beweis für das Backend.
- **CLI / TUI:** eigene `tmux`-Session, `send-keys` und `capture-pane`; Exit-Code und erzeugte Dateien prüfen.
- **API / Service:** echte HTTP-Aufrufe gegen die gestartete Instanz, Datenbankzustand prüfen.
- **Library:** kleines Skript, das die öffentliche API wie ein Anwender nutzt.
- **Swift / macOS / iOS:** nur auf macOS bedienbar (`uname` prüfen): `xcodebuild test` mit XCUITest, für iOS der Simulator über `xcrun simctl`. Unter Linux nur plattformunabhängige Pakete testen, den Rest als nicht prüfbar ausweisen.
