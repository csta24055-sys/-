"""Append (or refresh) an automatically resolved source table to formal reports.

For every evidence ID cited in a report body, resolve claims/metrics to their sources and list
S-ID | title | publisher | published | locator | access. Hypothesis/validation/transfer/counterexample
IDs are listed with status/verdict. The block between AUTO markers is regenerated idempotently, so
writers never hand-type URLs (prevents fabricated or mistyped locators).
Usage: python3 tools/append_source_table.py reports/general/01_TEPCO.md [...] | --all
"""
from pathlib import Path
import re, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, KINDS, TEXT_ID_RE, read_jsonl, csvrows

START, END = '<!-- AUTO-SOURCES-START -->', '<!-- AUTO-SOURCES-END -->'


def clip(s, n):
    """truncate without leaving a partial record ID at the cut (it would be read as an unresolved citation)"""
    if len(s) <= n:
        return s
    cut = s[:n]
    return re.sub(r'[SRCMHVXK]-[A-Z0-9_\-]*$', '', cut) + '…'


def esc(s):
    return str(s if s is not None else '').replace('|', '／').replace('\n', ' ')


def build(text, led):
    cited = list(dict.fromkeys(x for x in TEXT_ID_RE.findall(text.split(START)[0])))
    src_ids, other = [], []
    for i in cited:
        k = i[0]
        if k == 'S':
            src_ids.append(i)
        elif k == 'C' and i in led['claims']:
            src_ids += [e['source_id'] for e in led['claims'][i]['evidence'] if isinstance(e, dict)]
        elif k == 'M' and i in led['metrics']:
            src_ids.append(led['metrics'][i]['source_id'])
        if k in 'HVXK':
            other.append(i)
    src_ids = [s for s in dict.fromkeys(src_ids) if s in led['sources']]
    unresolved = [i for i in cited if not any(i in led[k] for k in led)]
    lines = [START, '', '### 出典表（自動生成：本文の引用IDから正本台帳で解決）', '',
             f'本文引用ID {len(cited)} 件、解決された資料 {len(src_ids)} 件（同一原典は duplicate_of を表示）。', '',
             '| 資料ID | 題名 | 発行者 | 発行日 | 所在（URL/書誌） | 取得状態 | 同一原典 |', '|---|---|---|---|---|---|---|']
    for s in src_ids:
        r = led['sources'][s]
        lines.append(f'| {s} | {esc(r.get("title"))} | {esc(r.get("publisher"))} | {esc(r.get("published_at"))} | {esc(r.get("locator"))} | {esc(r.get("access_status"))} | {esc(r.get("duplicate_of"))} |')
    if other:
        lines += ['', '| 研究記録ID | 種別 | 状態・判定 | 要旨 |', '|---|---|---|---|']
        for i in other:
            k = {'H': 'hypotheses', 'V': 'validations', 'X': 'transfers', 'K': 'counterexamples'}[i[0]]
            r = led[k].get(i)
            if not r:
                continue
            st = r.get('status') or r.get('verdict') or ''
            summ = r.get('statement') or r.get('result') or r.get('description') or r.get('notes') or ''
            lines.append(f'| {i} | {k} | {esc(st)} | {esc(clip(str(summ), 120))} |')
    if unresolved:
        lines += ['', f'**未解決ID（要修正）**: {", ".join(unresolved)}']
    lines += ['', END, '']
    return '\n'.join(lines), unresolved


def main():
    led = {k: {r['id']: r for r in read_jsonl(ROOT / p)[0]} for k, (p, _) in KINDS.items()}
    if '--all' in sys.argv:
        paths = [ROOT / r['path'] for r in csvrows('registry/reports.csv')]
    else:
        paths = [ROOT / p for p in sys.argv[1:]]
    for p in paths:
        t = p.read_text(encoding='utf-8')
        if '状態：未開始' in t:
            continue
        body = t.split(START)[0].rstrip() + '\n\n'
        tail = t.split(END, 1)[1].lstrip('\n') if END in t else ''
        block, unresolved = build(body, led)
        p.write_text(body + block + tail, encoding='utf-8')
        print(f'{p.relative_to(ROOT)}: unresolved={len(unresolved)}')


if __name__ == '__main__':
    main()
