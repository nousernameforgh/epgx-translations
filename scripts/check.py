#!/usr/bin/env python3
"""
Checks every translation file against en.json (the reference).

  ERROR (the file cannot be used):
    - not valid JSON / not an object / a value is not a string
    - placeholders (:date, :count, :minutes ...) differ from en.json
    - the file name is not a language code (de, pt_BR, zh_TW ...)
  WARNING (fine, but worth a look):
    - keys that are not in en.json (removed from the panel - will be ignored)
    - empty values (ignored - English is shown instead)
  INFO: how much is translated (missing keys are shown in English).

The same rules live in the panel (App\\Support\\TranslationCheck) - keep them in sync.
Run locally:  python3 scripts/check.py
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = re.compile(r'^[a-z]{2,3}(_[A-Z]{2})?$')
# ":date" in "until :date", but not "10:30" or "https://"
PLACEHOLDER = re.compile(r'(?<![\w:]):([a-zA-Z][a-zA-Z_]*)', re.ASCII)
GITHUB = os.environ.get('GITHUB_ACTIONS') == 'true'


def placeholders(text):
    return sorted(set(PLACEHOLDER.findall(text)))


def note(kind, file, message):
    """kind: error / warning / notice - shown as an annotation on GitHub"""
    if GITHUB:
        print(f'::{kind} file={file}::{message}')
    else:
        print(f'  {kind.upper()}: {message}')


def main():
    with open(os.path.join(ROOT, 'en.json'), encoding='utf-8') as f:
        reference = json.load(f)

    failed = False
    rows = []
    for path in sorted(glob.glob(os.path.join(ROOT, '*.json'))):
        name = os.path.basename(path)
        code = name[:-5]
        if code == 'en':
            continue
        print(f'{name}:')
        errors = 0

        if not CODE.match(code):
            note('error', name, f'"{code}" is not a language code (expected de, pt_BR, zh_TW ...)')
            failed = True
            continue
        try:
            with open(path, encoding='utf-8') as f:
                data = json.load(f)
        except (ValueError, UnicodeDecodeError) as e:
            note('error', name, f'invalid JSON: {e}')
            failed = True
            continue
        if not isinstance(data, dict):
            note('error', name, 'must be a JSON object {"key": "translation", ...}')
            failed = True
            continue

        extra, empty, done = [], [], 0
        for key, value in data.items():
            if key not in reference:
                extra.append(key)
            elif not isinstance(value, str):
                note('error', name, f'not a string: "{key}"')
                errors += 1
            elif not value.strip():
                empty.append(key)
            elif placeholders(reference[key]) != placeholders(value):
                want = ', '.join(':' + p for p in placeholders(reference[key])) or 'none'
                got = ', '.join(':' + p for p in placeholders(value)) or 'none'
                note('error', name, f'placeholders in "{key}": expected [{want}], found [{got}]')
                errors += 1
            else:
                done += 1

        for key in extra:
            note('warning', name, f'not in en.json (will be ignored): "{key}"')
        for key in empty:
            note('warning', name, f'empty (English will be shown): "{key}"')
        if not str(data.get('language.name', '')).strip():
            note('warning', name, '"language.name" is empty - write the language name in that language (Deutsch, Español ...)')

        missing = [k for k in reference if k not in data]
        percent = done * 100 // len(reference)
        print(f'  translated: {percent}% ({done} of {len(reference)}), missing: {len(missing)}, errors: {errors}')
        rows.append((code, data.get('language.name', ''), percent, len(missing), errors))
        failed = failed or errors > 0

    summary = os.environ.get('GITHUB_STEP_SUMMARY')
    if summary:
        with open(summary, 'a', encoding='utf-8') as f:
            f.write('| Language | Name | Translated | Missing | Errors |\n|---|---|---|---|---|\n')
            for code, title, percent, missing, errors in rows:
                f.write(f'| {code} | {title} | {percent}% | {missing} | {"❌ " + str(errors) if errors else "✅"} |\n')

    print('FAILED - fix the errors above' if failed else 'OK')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
