"""Validate release hashes, manuscript citations, local Markdown paths and protocol data."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def check_hashes():
    manifest = (ROOT / 'SHA256SUMS.txt').read_text(encoding='utf-8')
    entries = {}
    for line in manifest.splitlines():
        digest, path = line.split('  ', 1)
        if path in entries or not re.fullmatch(r'[a-f0-9]{64}', digest):
            raise ValueError(f'Invalid manifest entry: {path}')
        file = (ROOT / path).resolve()
        if not file.is_relative_to(ROOT) or not file.is_file():
            raise ValueError(f'Missing release file: {path}')
        if hashlib.sha256(file.read_bytes()).hexdigest() != digest:
            raise ValueError(f'SHA-256 mismatch: {path}')
        entries[path] = digest
    return entries


def check_links(entries):
    for relative in entries:
        if Path(relative).suffix.lower() != '.md':
            continue
        source = ROOT / relative
        text = re.sub(r'```.*?```', '', source.read_text(encoding='utf-8'), flags=re.S)
        for raw in re.findall(r'\]\((<[^>]+>|[^)\n]+)\)', text):
            target = urlsplit(raw.strip('<>'))
            if target.scheme in ('https', 'http', 'mailto'):
                continue
            if target.scheme or target.netloc:
                raise ValueError(f'{relative}: unexpected link {raw}')
            if target.path:
                local = (source.parent / unquote(target.path)).resolve()
                if not local.is_relative_to(ROOT) or not local.exists():
                    raise ValueError(f'{relative}: missing local link {raw}')


def check_manuscripts():
    sources = {'Preprint': 59, 'Manuscript_EN': 55, 'Manuscript_ZH': 55,
               'Supplementary_Information': 19, 'Synopsis': 9}
    for name, count in sources.items():
        prefix = ROOT / 'paper' / name
        text = prefix.with_suffix('.md').read_text(encoding='utf-8')
        body, bibliography = re.split(r'^## (?:References|参考文献)\s*$', text, maxsplit=1, flags=re.M)
        rows = re.findall(r'^([1-9]\d*)\. .+?\]\(<(https?://[^>]+)>\)$', bibliography, re.M)
        if [int(index) for index, _ in rows] != list(range(1, count+1)):
            raise ValueError(f'{name}: reference numbering differs from the publication')
        prose = re.sub(r'\$\$.*?\$\$|\$[^\n$]*\$', '', body, flags=re.S)
        groups = re.findall(r'\[([1-9]\d*(?:,[1-9]\d*)*)\]', prose)
        cited = {int(value) for group in groups for value in group.split(',')}
        if cited != set(range(1, count+1)) or (name == 'Preprint' and len(groups) != 61):
            raise ValueError(f'{name}: dangling or unused references')
        with ZipFile(prefix.with_suffix('.docx')) as word:
            if word.testzip() is not None:
                raise ValueError(f'{name}: corrupt Word file')
        with prefix.with_suffix('.pdf').open('rb') as pdf:
            if pdf.read(5) != b'%PDF-':
                raise ValueError(f'{name}: missing PDF header')
    return len(sources)


def main():
    entries = check_hashes()
    check_links(entries)
    papers = check_manuscripts()
    data = ROOT / 'data'
    panels = json.loads((data / 'panel-values.json').read_text(encoding='utf-8'))
    expected = {'enum'} | {str(n)+c for n in range(1,4) for c in 'abc'}
    with (data / 'table-1.csv').open(encoding='utf-8', newline='') as stream:
        table = list(csv.DictReader(stream))
    power = json.loads((data / 'protocol_power.json').read_text(encoding='utf-8'))
    if set(panels) != expected or len(table) != 5 or len(power['rows']) != 8:
        raise ValueError('Reference data schema differs from the release')
    print(f'Verified {len(entries)} SHA-256 entries, local file links, and {papers} manuscript editions.')
    print('Reference data: nine panels, fifteen Table 1 values, eight power-design endpoints.')


if __name__ == '__main__':
    main()
