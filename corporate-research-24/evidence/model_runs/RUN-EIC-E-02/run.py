"""RUN-EIC-E-02: アンカー顧客（NTT／東京電力）依存度の推移と、分子（アンカー向け金額）・分母（総売上）要因の分解。
ネットワーク呼出しなし。実行: python3 run.py"""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__))
R = list(csv.DictReader(open(os.path.join(H, 'input_anchor_customers.csv'), encoding='utf-8')))
f = lambda x: float(x) if x not in ('', None) else None
out, rows = [], []
for cid in ('EXEO', 'KANDENKO'):
    prev = None
    out.append(f'# {cid}')
    for r in [x for x in R if x['company_id'] == cid]:
        fy = int(r['fy']); den = f(r['denominator_sales'])
        if cid == 'EXEO':
            ew = f(r['anchor_east_or_tepco']) + (f(r['anchor_west']) or 0)
            num = ew + f(r['anchor_docomo']); num_ed = f(r['anchor_east_or_tepco']) + f(r['anchor_docomo'])
            westknown = r['anchor_west'] != ''
        else:
            num = f(r['anchor_east_or_tepco']); ew = num; num_ed = num; westknown = True
        d = dict(company_id=cid, fy=fy, anchor_amount=num if westknown else None, anchor_share_pct=100*num/den if westknown else None,
                 east_plus_docomo_share_pct=100*num_ed/den if cid == 'EXEO' else None,
                 east_west_share_pct=100*ew/den if (cid == 'EXEO' and westknown) else None, denominator=den)
        if prev and d['anchor_amount'] and prev['anchor_amount']:
            dn = math.log(d['anchor_amount']/prev['anchor_amount']); dd = math.log(den/prev['denominator'])
            d['dln_share'] = dn - dd; d['numerator_effect'] = dn; d['denominator_effect'] = -dd
        rows.append(d); prev = d
        s = f"FY{fy}: " + (f"アンカー計 {d['anchor_amount']:,.0f} / 比率 {d['anchor_share_pct']:.1f}%" if d['anchor_amount'] else 'アンカー計（西日本非開示）') 
        if cid == 'EXEO':
            s += f" / 東日本+ドコモ比率 {d['east_plus_docomo_share_pct']:.1f}%" + (f" / 東西比率 {d['east_west_share_pct']:.1f}%" if d['east_west_share_pct'] else '')
        if 'dln_share' in d: s += f" / Δln比率 {d['dln_share']:+.3f} = 分子 {d['numerator_effect']:+.3f} + 分母 {d['denominator_effect']:+.3f}"
        out.append(s)
    v = [d for d in rows if d['company_id'] == cid and d.get('anchor_amount')]
    a0, a1 = v[0], v[-1]
    out.append(f"期間 FY{a0['fy']}→FY{a1['fy']}: アンカー金額 {a1['anchor_amount']/a0['anchor_amount']-1:+.1%}, 分母 {a1['denominator']/a0['denominator']-1:+.1%}, 比率 {a0['anchor_share_pct']:.1f}%→{a1['anchor_share_pct']:.1f}%")
    sn = sum(d.get('numerator_effect', 0) for d in v[1:]); sd = sum(d.get('denominator_effect', 0) for d in v[1:])
    out.append(f"累積 Δln比率 {sn+sd:+.3f}: 分子寄与 {sn:+.3f}, 分母寄与 {sd:+.3f}")
S = list(csv.DictReader(open(os.path.join(H, 'input_exeo_segment_sales.csv'), encoding='utf-8')))
a, b = S[0], S[1]
out.append('\n# EXEO 区分別売上の増分 FY2021→FY2025（3区分組替後ベース）')
tot = sum(f(b[k]) - f(a[k]) for k in ('carrier_sales', 'urban_sales', 'ss_sales'))
for k, lab in (('carrier_sales', '通信キャリア'), ('urban_sales', '都市インフラ'), ('ss_sales', 'システムソリューション')):
    dlt = f(b[k]) - f(a[k]); out.append(f"{lab}: {dlt:+,.0f}百万円 ({dlt/tot:+.1%} of net増分 {tot:,.0f})")
with open(os.path.join(H, 'output_anchor.csv'), 'w', newline='', encoding='utf-8') as fo:
    keys = ['company_id','fy','anchor_amount','anchor_share_pct','east_plus_docomo_share_pct','east_west_share_pct','denominator','dln_share','numerator_effect','denominator_effect']
    w = csv.writer(fo); w.writerow(keys)
    for d in rows: w.writerow([('' if d.get(k) is None else (round(d[k],4) if isinstance(d.get(k), float) else d[k])) for k in keys])
txt = '\n'.join(out); print(txt); open(os.path.join(H, 'output_summary.txt'), 'w', encoding='utf-8').write(txt + '\n')
