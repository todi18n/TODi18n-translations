#!/usr/bin/env python3
"""Structural check of the translation files in submissions/CODE/todi18n-CODE.json (standard library only).

Usage: python3 -I tools/validate_submission.py [DIR]     (DIR defaults to submissions)

The game's own importer and `bake_translations` do the full check (keys against the registry, letters against the language's table);
this one rejects what is plainly not a translation file, so a pull request fails early. The shape is described by
schema/todi18n-translations.schema.json (checked here when the `jsonschema` package is installed).
"""
import json
import sys
from pathlib import Path

try:                                    # optional: CI installs it; without it only the checks below run
    import jsonschema
except ImportError:
    jsonschema = None

SCHEMA = Path(__file__).resolve().parent.parent / "schema" / "todi18n-translations.schema.json"

LANGUAGES = {
    "apc", "ar", "arz", "bn", "de", "en-GB", "en-US", "es", "es-MX", "fa", "fr", "ha", "hi", "it", "ja", "jv", "ka", "ko",
    "mr", "pa", "pt", "pt-BR", "ro", "ru", "ta", "te", "tr", "ur", "vi", "wuu", "yo", "yue", "zh",
}
MAX_BYTES = 4 * 1024 * 1024        # the game's file cap
TOP_LEVEL = {"format", "version", "language", "keys", "translations"}


def check(path: Path, code: str) -> list[str]:
    bad = []
    raw = path.read_bytes()
    if len(raw) > MAX_BYTES:
        return [f"larger than {MAX_BYTES} bytes"]
    if raw.startswith(b"\xef\xbb\xbf"):
        return ["starts with a byte order mark (the export has none)"]
    try:
        root = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as e:
        return [f"not valid UTF-8 JSON: {e}"]
    if not isinstance(root, dict):
        return ["the top level must be an object"]
    if jsonschema:
        validator = jsonschema.Draft202012Validator(json.loads(SCHEMA.read_text(encoding="utf-8")))
        for err in sorted(validator.iter_errors(root), key=lambda e: list(e.absolute_path))[:20]:
            bad.append("schema: " + "/".join(str(x) for x in err.absolute_path) + ": " + err.message[:160])
    if root.get("format") != "todi18n-translations" or root.get("version") != 1:
        bad.append('not a todi18n translations file (format "todi18n-translations", version 1)')
    if root.get("language") != code:
        bad.append(f'"language" is {root.get("language")!r}, the folder says {code!r}')
    for name in root:
        if name not in TOP_LEVEL:
            bad.append(f'unknown key "{name}"')
    tr = root.get("translations")
    if not isinstance(tr, list):
        return bad + ['"translations" must be a list']
    seen = set()
    for i, one in enumerate(tr):
        where = f"translations[{i}]"
        if not isinstance(one, dict):
            bad.append(f"{where} must be an object")
            continue
        key, text = one.get("key"), one.get("text")
        if not isinstance(key, str) or not key:
            bad.append(f'{where} has no "key"')
        elif key in seen:
            bad.append(f'{where}: the key "{key}" appears twice')
        else:
            seen.add(key)
        if not isinstance(text, str) or not text:
            bad.append(f'{where} has no "text"')
    if not tr:
        bad.append("no translations in the file")
    return bad


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "submissions")
    failed = checked = 0
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        if path.name == "README.md" and path.parent == root:
            continue
        rel = path.relative_to(root)
        code = path.parent.name
        problems = []
        if len(rel.parts) != 2 or path.name != f"todi18n-{code}.json":
            problems.append(f"expected {root}/CODE/todi18n-CODE.json")
        elif code not in LANGUAGES:
            problems.append(f'"{code}" is not a language code of the game')
        else:
            problems = check(path, code)
        checked += 1
        for p in problems[:20]:
            print(f"{rel}: {p}")
        failed += bool(problems)
    print(f"{checked} file(s) checked, {failed} with problems")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
