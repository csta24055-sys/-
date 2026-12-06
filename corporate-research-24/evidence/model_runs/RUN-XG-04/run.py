"""RUN-XG-04: 異業種転用の結論の証拠重み感度。
U=非加重（観測1件=1票）、I=独立性加重（資料種別の独立性スコア：有報・適時開示・統合報告=1、統計・公的登録=3）、
F=同一origin_family（同一原典系統）を1票に縮約、X=独立性1の資料（自社開示）を除外。
支持指数 S = Σ(w·direction)/Σw（direction: +1=転用元仮説を支持, −1=反する, 0=文脈）。|S|≥0.33で判定、それ未満は混合。
"""
import csv
from collections import defaultdict
from pathlib import Path
D = Path(__file__).parent / 'input'
IND = {'securities_report': 1, 'timely_disclosure': 1, 'integrated_report': 1, 'statistics': 3, 'public_agency_registry': 3, 'news': 2}
src = {r['id']: r for r in csv.DictReader(open(D/'sources_snapshot.csv', encoding='utf-8'))}
obs = defaultdict(list)
for r in csv.DictReader(open(D/'observations.csv', encoding='utf-8')):
    obs[(r['conclusion'], r['hypothesis_id'])].append(r)
def verdict(s): return 'n/a' if s is None else ('支持' if s >= 0.33 else '反する' if s <= -0.33 else '混合')
def idx(pairs):
    tw = sum(w for w, d in pairs)
    return None if tw == 0 else sum(w*d for w, d in pairs)/tw
print('結論 | U | I | F | X（独立資料のみ）')
for (c, h), rs in obs.items():
    U = idx([(1, int(r['direction'])) for r in rs if int(r['direction']) != 0])
    I_ = idx([(IND.get(src[r['source_id']]['kind'], 1), int(r['direction'])) for r in rs if int(r['direction']) != 0])
    fam = defaultdict(list)
    for r in rs:
        if int(r['direction']) != 0: fam[src[r['source_id']]['origin_family']].append(int(r['direction']))
    F = idx([(1, sum(v)/len(v)) for v in fam.values()])
    Xs = idx([(IND.get(src[r['source_id']]['kind'], 1), int(r['direction'])) for r in rs if int(r['direction']) != 0 and IND.get(src[r['source_id']]['kind'], 1) > 1])
    n_ind = sum(1 for r in rs if IND.get(src[r['source_id']]['kind'], 1) > 1)
    fmt = lambda s: 'n/a' if s is None else f'{s:+.2f}({verdict(s)})'
    print(f'{c} [{h}] n={len(rs)} 系統={len(fam)} 独立資料={n_ind} | U {fmt(U)} | I {fmt(I_)} | F {fmt(F)} | X {fmt(Xs)}')
print('\n注：方向は「転用元仮説（転用先での成立）」に対する向き。T1/T2/T5/T6は−が転用不成立。独立性3の資料（S-XG-001）は局面変数で、方向判定には使っていない（direction=0）。')
