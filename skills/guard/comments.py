#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

SLASH = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".rs", ".swift", ".java", ".kt"}
HASH = {".py", ".sh"}
BASELINE = Path(".cstack/comment-baseline")
ALLOWED = ("// SAFETY:", "// prettier-ignore", "// swift-tools-version", "/// ")
LEGAL = ("copyright", "spdx-license-identifier", "licensed under")


def count(path):
    lines = path.read_text(errors="replace").splitlines()
    hash_style = path.suffix in HASH
    header = "\n".join(lines[:15]).lower()
    in_header = any(word in header for word in LEGAL)
    total, block = 0, None
    for number, raw in enumerate(lines):
        line = raw.strip()
        comment = False
        if block:
            comment = block == "plain"
            if "*/" in line:
                block = None
        elif hash_style:
            comment = line.startswith("#") and not (number == 0 and line.startswith("#!"))
        elif line.startswith(("/*", "{/*")):
            doc = line.startswith(("/**", "/*!"))
            comment = not doc
            if "*/" not in line:
                block = "doc" if doc else "plain"
        elif line.startswith("//"):
            comment = not (line.startswith(ALLOWED) or line.startswith(("///", "//!")))
        if in_header and comment:
            continue
        if not (hash_style and number == 0):
            in_header = False
        total += comment
    return total


def current():
    listed = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        capture_output=True, check=True, text=True,
    ).stdout.split("\0")
    result = {}
    for name in listed:
        path = Path(name)
        if path.suffix in SLASH | HASH and path.is_file() and not name.startswith(".cstack/"):
            if found := count(path):
                result[name] = found
    return result


def main():
    now = current()
    if sys.argv[1:] == ["--baseline"]:
        BASELINE.parent.mkdir(exist_ok=True)
        BASELINE.write_text("".join(f"{n}\t{name}\n" for name, n in sorted(now.items())))
        print(f"{sum(now.values())} Kommentarzeilen in {len(now)} Dateien als Ausgangsstand")
        return 0
    allowed = {}
    if BASELINE.exists():
        for row in BASELINE.read_text().splitlines():
            n, name = row.split("\t", 1)
            allowed[name] = int(n)
    grown = {name: n for name, n in now.items() if n > allowed.get(name, 0)}
    for name, n in sorted(grown.items()):
        print(f"{name}: {n} Kommentarzeilen, erlaubt {allowed.get(name, 0)}")
    if grown:
        print("Entferne die neuen Kommentare. Erklärt einer etwas Überraschendes: benenne, "
              "typisiere oder teste es. Den Ausgangsstand hebt nur der Nutzer an.")
    return 1 if grown else 0


if __name__ == "__main__":
    sys.exit(main())
