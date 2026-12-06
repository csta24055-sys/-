"""Coordinator-only: insert the independent successor-version check (W7S) into formal reports.

A report written before a hypothesis it cites was revised (superseded) relies on the older version. W7S, an
independent task, checks each such citation against the successor(s) and writes audit/findings/<layer>_<CID>_successor.md.
This tool places that record, between markers, at the end of the report's hypothesis section
(仮説・検証・反例, or 横断仮説・検証・反例 for 25_ALL). Idempotent: an existing block is replaced. Report bodies are
otherwise untouched.
Usage: python3 tools/insert_successor_check.py [report_path ...]   (default: every report with a W7S record)
"""
from pathlib import Path
import collections, json, re, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, csvrows

START, END = '<!-- SUCCESSOR-CHECK-START -->', '<!-- SUCCESSOR-CHECK-END -->'
SECTIONS = ('## 仮説・検証・反例', '## 横断仮説・検証・反例')


def apply(path):
    p = ROOT / path
    layer = path.split('/')[1]
    cid = Path(path).stem.split('_', 1)[1]
    rec = ROOT / f'audit/findings/{layer}_{cid}_successor.md'
    if not rec.is_file():
        return 'skip(no record)'
    body = rec.read_text(encoding='utf-8').strip()
    body = re.sub(r'^# .*\n+', '', body)  # drop the record's own H1; keep its ### content
    block = f'{START}\n{body}\n{END}'
    text = p.read_text(encoding='utf-8')
    if START in text:
        text = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda _: block, text, count=1, flags=re.S)
    else:
        lines = text.split('\n')
        try:
            i = next(n for n, l in enumerate(lines) if l.strip() in SECTIONS)
        except StopIteration:
            return 'skip(no section)'
        j = next((n for n in range(i + 1, len(lines)) if lines[n].startswith('## ')), len(lines))
        while j > i + 1 and not lines[j - 1].strip():
            j -= 1
        lines[j:j] = ['', block]
        text = '\n'.join(lines)
    p.write_text(text, encoding='utf-8')
    return 'ok'


if __name__ == '__main__':
    paths = sys.argv[1:] or [r['path'] for r in csvrows('registry/reports.csv')]
    res = collections.Counter(apply(x) for x in paths)
    print(json.dumps(res, ensure_ascii=False))
