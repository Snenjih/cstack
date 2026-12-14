# Controlling surfaces

- **Web:** Playwright (existing setup or the Playwright MCP). Roles, labels, `data-*` instead of coordinates. Check console and network too.
- **Tauri:** The web UI alone does not cover Rust commands. For the real app `tauri-driver` (WebDriver, Linux and Windows; on Linux additionally `WebKitWebDriver`, headless with `xvfb-run`). Check this against the current Tauri docs. Mocks for `invoke` do not count as proof for the backend.
- **CLI / TUI:** your own `tmux` session, `send-keys` and `capture-pane`; check exit code and created files.
- **API / service:** real HTTP calls against the started instance, check the database state.
- **Library:** small script that uses the public API like a consumer.
- **Swift / macOS / iOS:** operable only on macOS (check `uname`): `xcodebuild test` with XCUITest, for iOS the simulator via `xcrun simctl`. On Linux test only platform-independent packages, mark the rest as not verifiable.
