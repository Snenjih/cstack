# Rules per language

A starting point, not a mandate. Check options against the installed version. Tauri needs the Rust and TypeScript sections.

## TypeScript / web
- `tsc --noEmit` with `strict`
- ESLint with `--max-warnings 0`: `@typescript-eslint/no-explicit-any`, `@typescript-eslint/ban-ts-comment`, `linterOptions.noInlineConfig: true`
- Projects with Biome keep Biome

## Rust
- `cargo fmt --check`
- `cargo clippy --all-targets -- -D warnings`
- Under `[lints.clippy]`: `unwrap_used`, `todo`, `dbg_macro`, `allow_attributes`, `allow_attributes_without_reason`

## Python
- `ruff check --ignore-noqa`, `ruff format --check`
- Rule groups at least `E`, `F`, `B`, `BLE`, `S`, `ERA`
- Type checking with the existing tool, otherwise `pyright` or `mypy --strict`

## Swift
- `swiftlint --strict` with `force_unwrapping`, `force_cast`, `force_try`, `blanket_disable_command`
- Swift builds for Apple platforms do not run on Linux: in the check only what runs locally, the rest in CI

## Java
- Compiler with `-Xlint:all -Werror`, plus Error Prone
- Through the existing Maven or Gradle setup

## Architecture boundaries
If a layering gets violated, enforce it: `eslint-plugin-boundaries` or `dependency-cruiser`, `import-linter` (Python), crate boundaries (Rust), ArchUnit (Java).

## Comments
The usual linters cannot forbid all code comments. `comments.py` exists for that; what it does not see is checked by the agent `cstack:verifier`.
