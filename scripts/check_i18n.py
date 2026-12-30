#!/usr/bin/env python3
"""Enforces 100% file completeness and structural parity across all 10 languages."""

from pathlib import Path
import re
import sys

DOCS_DIR = Path(__file__).resolve().parent.parent / "docs"
TARGET_LANGS = ["de", "es", "pt-BR", "zh", "ru", "fr", "ja", "ko", "pl"]
ERR_RE = re.compile(r"\[ERR-[A-Z]+-\d+\]")


def structure_signature(text: str) -> tuple[int, int, int, set[str]]:
    headings = sum(1 for line in text.splitlines() if re.match(r"^#{1,3}\s+", line))
    code_fences = text.count("```")
    table_rows = sum(1 for line in text.splitlines() if line.strip().startswith("|"))
    err_codes = set(ERR_RE.findall(text))
    return headings, code_fences, table_rows, err_codes


def main() -> int:
    base_files = sorted(
        p for p in DOCS_DIR.glob("*.md") if len(p.stem.split(".")) == 1
    )
    if not base_files:
        print("ERROR: No base English markdown files found.", file=sys.stderr)
        return 1

    errors: list[str] = []
    for base in base_files:
        base_sig = structure_signature(base.read_text(encoding="utf-8"))
        for lang in TARGET_LANGS:
            trans = DOCS_DIR / f"{base.stem}.{lang}.md"
            if not trans.exists():
                errors.append(f"MISSING: {trans.name}")
                continue
            sig = structure_signature(trans.read_text(encoding="utf-8"))
            if sig[0] != base_sig[0]:
                errors.append(f"HEADINGS mismatch in {trans.name}: {sig[0]} != {base_sig[0]}")
            if sig[1] != base_sig[1]:
                errors.append(f"CODE_BLOCKS mismatch in {trans.name}: {sig[1]} != {base_sig[1]}")
            if sig[2] != base_sig[2]:
                errors.append(f"TABLE_ROWS mismatch in {trans.name}: {sig[2]} != {base_sig[2]}")
            if sig[3] != base_sig[3]:
                missing = sorted(base_sig[3] - sig[3])
                errors.append(f"ERR_CODES mismatch in {trans.name}: missing {missing}")

    if errors:
        print("i18n quality gate FAILED:", file=sys.stderr)
        for err in errors:
            print(f" - {err}", file=sys.stderr)
        return 1

    print(f"i18n quality gate PASSED ({len(base_files)} base pages x {len(TARGET_LANGS) + 1} languages = {len(base_files) * (len(TARGET_LANGS) + 1)} files).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
