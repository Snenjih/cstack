# Regeln pro Sprache

Ausgangspunkt, kein Zwang. Prüfe Optionen gegen die installierte Version. Tauri braucht die Abschnitte Rust und TypeScript.

## TypeScript / Web
- `tsc --noEmit` mit `strict`
- ESLint mit `--max-warnings 0`: `@typescript-eslint/no-explicit-any`, `@typescript-eslint/ban-ts-comment`, `linterOptions.noInlineConfig: true`
- Projekte mit Biome behalten Biome

## Rust
- `cargo fmt --check`
- `cargo clippy --all-targets -- -D warnings`
- Unter `[lints.clippy]`: `unwrap_used`, `todo`, `dbg_macro`, `allow_attributes`, `allow_attributes_without_reason`

## Python
- `ruff check --ignore-noqa`, `ruff format --check`
- Regelgruppen mindestens `E`, `F`, `B`, `BLE`, `S`, `ERA`
- Typprüfung mit dem vorhandenen Werkzeug, sonst `pyright` oder `mypy --strict`

## Swift
- `swiftlint --strict` mit `force_unwrapping`, `force_cast`, `force_try`, `blanket_disable_command`
- Swift-Builds für Apple-Plattformen laufen nicht auf Linux: im Check nur, was lokal läuft, Rest in die CI

## Java
- Compiler mit `-Xlint:all -Werror`, dazu Error Prone
- Über das vorhandene Maven- oder Gradle-Setup

## Architekturgrenzen
Wird eine Schichtung verletzt, erzwinge sie: `eslint-plugin-boundaries` oder `dependency-cruiser`, `import-linter` (Python), Crate-Grenzen (Rust), ArchUnit (Java).

## Kommentare
Die üblichen Linter können nicht alle Code-Kommentare verbieten. Dafür gibt es `comments.py`; was es nicht sieht, prüft der Agent `cstack:verifier`.
