"""Coordinator-only: write a machine-generated independent-audit status block into formal reports.

For each report with an audit record (audit/reviews/<layer>_<CID>.md), the block summarises:
audit task + verdict, issue counts by severity/status (audit/issues.csv), fix task + fixlog, re-check task + verdict,
and lists every issue that is still open (e.g. minor issues left unaddressed under the resource rule, plan §5f).
The block replaces the placeholder line '独立監査：W7で別担当が実施（結果は追記）' or a previous block, else it is
inserted before <!-- AUTO-SOURCES-START --> (or appended). Report bodies are otherwise untouched.
Usage: python3 tools/append_audit_status.py [report_path ...]   (default: all non-placeholder reports)
"""
from pathlib import Path
import collections, csv, json, re, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, csvrows

START, END = '<!-- AUDIT-STATUS-START -->', '<!-- AUDIT-STATUS-END -->'
PLACEHOLDER = re.compile(r'^(?:- )?(?:\*\*)?(?:独立監査|統合監査)(?:\*\*)?：(?:W7で)?別担当が実施（結果は追記）。?[ \t]*$', re.M)
VERD = re.compile(r'\b(pass_with_minor|needs_fix|reject|pass)\b')


def writer_of(dest):
    task = None
    for line in (ROOT / 'control/merge_log.jsonl').read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        m = json.loads(line)
        man = ROOT / 'control/inbox' / m['task_id'] / 'manifest.json'
        if man.is_file() and any(o.get('dest') == dest for o in json.loads(man.read_text(encoding='utf-8')).get('outputs') or []):
            task = m['task_id']
    return task


def verdict(p):
    """the record's own verdict: a '判定' heading or a line starting with 判定/verdict, else the first mention after '判定'"""
    if not p.is_file():
        return None
    t = p.read_text(encoding='utf-8')
    for pat in (r'^#+\s*(?:総合)?判定[^\n]*\n(?:\s*\n)*[^\n]*', r'^\s*[-*]?\s*\**(?:総合)?(?:判定|verdict)\**\s*[：:][^\n]*'):
        for m in re.finditer(pat, t, re.M | re.I):
            v = VERD.search(m.group(0))
            if v:
                return v.group(1)
    i = t.find('判定')
    m = VERD.search(t, i if i >= 0 else 0) or VERD.search(t)
    return m.group(1) if m else '（判定の記載なし）'


def block(layer, cid):
    rid = f'{layer}_{cid}'
    a_p = ROOT / f'audit/reviews/{rid}.md'
    if not a_p.is_file():
        return None
    owners = {f'{cid}-{layer}-W5', f'{cid}-{layer}-W7FIX', f'{cid}-{layer}-W7FIX2', f'{cid}-{layer}-W7FIX3'} if cid != 'ALL' else {f'ALL-{layer}-W7', f'ALL-{layer}-W7FIX'}
    iss = [r for r in csvrows('audit/issues.csv') if r['owner'] in owners and (cid == 'ALL' or not r['owner'].startswith('ALL-'))]
    cnt = collections.Counter((r['severity'], r['status']) for r in iss)
    sev = ['critical', 'major', 'minor']
    sts = sorted({s for _, s in cnt})
    L = [START, '### 独立監査の状況（統括が監査台帳から自動生成）', '',
         f'- 独立監査：{writer_of(f"audit/reviews/{rid}.md") or "（不明）"}／判定 **{verdict(a_p)}**／記録 `audit/reviews/{rid}.md`']
    L.append('- 指摘件数（重大度×状態）：' + '、'.join(f'{s} ' + '・'.join(f'{st} {cnt[(s, st)]}' for st in sts if cnt[(s, st)]) for s in sev if any(cnt[(s, st)] for st in sts)) if iss else '- 指摘件数：0')
    f_p = ROOT / f'audit/findings/{rid}_fixlog.md'
    if f_p.is_file():
        L.append(f'- 修正：{writer_of(f"audit/findings/{rid}_fixlog.md") or "（不明）"}／修正記録 `audit/findings/{rid}_fixlog.md`')
    r_p = ROOT / f'audit/reviews/{rid}_recheck.md'
    if r_p.is_file():
        L.append(f'- 修正の独立再検証：{writer_of(f"audit/reviews/{rid}_recheck.md") or "（不明）"}／判定 **{verdict(r_p)}**／記録 `audit/reviews/{rid}_recheck.md`')
    f2_p = ROOT / f'audit/findings/{rid}_fixlog2.md'
    if f2_p.is_file():
        lab2 = '統合の再検証で見つかった指摘への第2次修正' if cid == 'ALL' else '後継版確認（W7S）の指摘への修正'
        L.append(f'- {lab2}：{writer_of(f"audit/findings/{rid}_fixlog2.md") or "（不明）"}／修正記録 `audit/findings/{rid}_fixlog2.md`')
    r2_p = ROOT / f'audit/reviews/{rid}_recheck2.md'
    if r2_p.is_file():
        L.append(f'- その修正の独立再検証：{writer_of(f"audit/reviews/{rid}_recheck2.md") or "（不明）"}／判定 **{verdict(r2_p)}**／記録 `audit/reviews/{rid}_recheck2.md`')
    fin_p = ROOT / f'audit/reviews/final_{layer}.md'
    if fin_p.is_file():
        fin = [r for r in iss if r['id'].startswith('AUD-FIN-')]
        L.append(f'- 層の最終独立監査：{writer_of(f"audit/reviews/final_{layer}.md") or "（不明）"}／層の判定 **{verdict(fin_p)}**／記録 `audit/reviews/final_{layer}.md`'
                 + (f'／本報告への指摘 {len(fin)} 件' if fin else '／本報告への指摘なし'))
    f3_p = ROOT / f'audit/findings/{rid}_fixlog3.md'
    if f3_p.is_file():
        L.append(f'- 最終独立監査の指摘への修正：{writer_of(f"audit/findings/{rid}_fixlog3.md") or "（不明）"}／修正記録 `audit/findings/{rid}_fixlog3.md`')
    r3_p = ROOT / f'audit/reviews/{rid}_recheck3.md'
    if r3_p.is_file():
        L.append(f'- その修正の独立再検証：{writer_of(f"audit/reviews/{rid}_recheck3.md") or "（不明）"}／判定 **{verdict(r3_p)}**／記録 `audit/reviews/{rid}_recheck3.md`')
    open_ = [r for r in iss if r['status'] == 'open']
    if open_:
        L.append(f'- 未解決の指摘（{len(open_)}件）：' + '、'.join(f'{r["id"]}（{r["severity"]}）' for r in open_)
                 + '。minor のみの指摘は資源規則（control/plan.md §5f）により修正担当を起動していない場合がある。該当箇所は監査記録の指摘とあわせて読むこと。')
    else:
        L.append('- 未解決の指摘：なし')
    ks = returned_ks(layer, cid)
    if ks:
        L.append('- 本報告に関わる反例（影響企業・還元先、状態は反例台帳による）：' + '、'.join(f'{k}（{s}）' for k, s in ks)
                 + '。returned は独立再検証が未了であることを示す（control/plan.md §5g）。')
        ind = independent_k_results([k for k, _ in ks])
        if ind:
            L.append('- 反例の独立再検証（発見元以外による）：' + '；'.join(ind)
                     + '。本文の反例の扱いが発見者の判定に基づく場合は、この独立判定とあわせて読むこと。')
    L += ['', END]
    return '\n'.join(L)


def independent_k_results(kids):
    """V records by independent K re-validators (W7K) or integrators (ALL-*-W7[FIX]) listing the K; W7K genuineness flags"""
    flags = {}
    for f in (ROOT / 'control/inbox').glob('XFER-*-W7K/krev.json'):
        for r in json.loads(f.read_text(encoding='utf-8')):
            flags[r['k_id']] = r
    V = [json.loads(l) for l in (ROOT / 'evidence/validations.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
    KREC = {json.loads(l)['id']: json.loads(l) for l in (ROOT / 'shared/counterexamples.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()}
    out = []
    for k in kids:
        kp = str((KREC.get(k) or {}).get('provenance_task') or '')
        vs = [v for v in V if k in (v.get('counterexample_ids') or []) and
              (str(v.get('provenance_task', '')).endswith('-W7K') or str(v.get('provenance_task', '')).startswith('ALL-'))
              and not (kp and str(v.get('provenance_task', '')).startswith(kp))]  # same task or its lineage is not independent
        if not vs:
            continue
        corr = {}
        for c in json.loads((ROOT / 'control/record_corrections.json').read_text(encoding='utf-8')):
            for i in c.get('ids') or []:
                corr[i] = c.get('correct_ids') or []
        s = f'{k}：' + '・'.join(f'{v["id"]} {v.get("verdict")}' + (f'（訂正済→{"・".join(corr[v["id"]])}）' if v['id'] in corr else '') for v in vs)
        fl = flags.get(k)
        if fl is not None:
            s += ('（真の反例）' if fl.get('genuine') else '（真の反例とは認めず）') + ('' if fl.get('agrees_with_raiser') else '・発見者の判定と不一致')
        out.append(s)
    return out


def returned_ks(layer, cid):
    """counterexamples whose affected companies or return tasks include this company (layer from the challenged hypothesis)"""
    H = {json.loads(l)['id']: json.loads(l) for l in (ROOT / 'evidence/hypotheses.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()}
    out = []
    for l in (ROOT / 'shared/counterexamples.jsonl').read_text(encoding='utf-8').splitlines():
        if not l.strip():
            continue
        k = json.loads(l)
        if (H.get(k.get('hypothesis_id')) or {}).get('layer') != layer:
            continue
        if cid == 'ALL':
            hit = any(str(t).startswith('ALL-') or 'CROSS' in str(t) for t in k.get('return_tasks') or [])
        else:
            hit = cid in (k.get('affected_companies') or []) or any(str(t).startswith(f'{cid}-{layer}') for t in k.get('return_tasks') or [])
        if hit:
            out.append((k['id'], k['status']))
    return out


def status_line(layer, cid):
    """second line of the report, derived from the audit ledger (replaces the writer's provisional status)"""
    rid = f'{layer}_{cid}'
    a = f'監査 {writer_of(f"audit/reviews/{rid}.md") or "（不明）"}：{verdict(ROOT / f"audit/reviews/{rid}.md")}'
    rounds = [('', '修正'), ('2', '第2次修正' if cid == 'ALL' else '後継版確認の修正'), ('3', '最終監査の修正')]
    segs, fixed, pending = [a], False, False
    for n, lab in rounds:
        f_p, r_p = ROOT / f'audit/findings/{rid}_fixlog{n}.md', ROOT / f'audit/reviews/{rid}_recheck{n}.md'
        if r_p.is_file():
            if f_p.is_file():
                segs.append(f'{lab} {writer_of(f"audit/findings/{rid}_fixlog{n}.md") or "（不明）"}')
            segs.append(f'再検証 {writer_of(f"audit/reviews/{rid}_recheck{n}.md") or "（不明）"}：{verdict(r_p)}')
            fixed, pending = True, False
        elif f_p.is_file():
            segs.append(f'{lab} {writer_of(f"audit/findings/{rid}_fixlog{n}.md") or "（不明）"}')
            fixed, pending = True, True
    if not fixed:
        return f'状態：独立監査済み（{a}；修正担当は起動せず）・未解決の指摘は末尾「独立監査の状況」'
    if pending:
        return f'状態：W7修正版・修正の独立再検証は未了（{"／".join(segs)}）・末尾「独立監査の状況」参照'
    return f'状態：W7修正版・独立再検証済み（{"／".join(segs)}）・未解決の指摘は末尾「独立監査の状況」'


def apply(path):
    p = ROOT / path
    text = p.read_text(encoding='utf-8')
    if '状態：未開始' in text:
        return 'skip(placeholder)'
    layer = path.split('/')[1]
    cid = Path(path).stem.split('_', 1)[1]
    b = block(layer, cid)
    if b is None:
        return 'skip(no audit)'
    if START in text:
        text = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda _: b, text, count=1, flags=re.S)
    elif PLACEHOLDER.search(text):
        text = PLACEHOLDER.sub(lambda _: b, text, count=1)
    elif '<!-- AUTO-SOURCES-START -->' in text:
        text = text.replace('<!-- AUTO-SOURCES-START -->', b + '\n\n<!-- AUTO-SOURCES-START -->', 1)
    else:
        text = text.rstrip('\n') + '\n\n' + b + '\n'
    lines = text.split('\n')
    if len(lines) > 1 and lines[1].startswith('状態：'):
        lines[1] = status_line(layer, cid)
        text = '\n'.join(lines)
    p.write_text(text, encoding='utf-8')
    return 'ok'


if __name__ == '__main__':
    paths = sys.argv[1:] or [r['path'] for r in csvrows('registry/reports.csv')]
    res = collections.Counter()
    for x in paths:
        res[apply(x)] += 1
    print(json.dumps(res, ensure_ascii=False))
