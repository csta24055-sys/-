"""RUN-SHIMIZU-ER-01: 清水建設 有報【研究開発活動】の空調・エネルギー主題比率（FY2017-FY2024, 8冊）と
研究開発費・連結経常利益率の関係。入力 input.csv は SHIMIZU-equipment-W5 が pdftotext -layout で抽出し、
RUN-GCN-E-04 と同一の語彙・同一の節切出し規則（最後の【研究開発活動】〜【設備の状況】）で計数した派生値。
FY2022-24 は RUN-GCN-E-04 の計数と一致することを再計算で確認済み。標準ライブラリのみ、ネットワーク不要。"""
import csv, json, statistics as st
rows = list(csv.DictReader(open('input.csv', encoding='utf-8')))
out = []
for r in rows:
    h, m, s = (int(r[k]) for k in ('hvac_energy_env', 'materials_lowcarbon', 'structure_construction'))
    out.append(dict(fy=int(r['fy']), doc=r['doc'], share=round(h / (h + m + s), 3), rd=int(r['rd_consolidated_oku']),
                    rd_parent_ratio=round(int(r['rd_parent_oku']) / int(r['rd_consolidated_oku']), 3),
                    ord_margin=round(int(r['ordinary_income_mil']) / int(r['net_sales_mil']), 4)))
def corr(x, y):
    mx, my = st.mean(x), st.mean(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    den = (sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)) ** 0.5
    return round(num / den, 3) if den else None
fy = [o['fy'] for o in out]; sh = [o['share'] for o in out]; rd = [o['rd'] for o in out]
slope = round(sum((a - st.mean(fy)) * (b - st.mean(sh)) for a, b in zip(fy, sh)) / sum((a - st.mean(fy)) ** 2 for a in fy), 4)
d_rd = [round(rd[i] / rd[i - 1] - 1, 3) for i in range(1, len(rd))]
d_sh = [round(sh[i] - sh[i - 1], 3) for i in range(1, len(sh))]
res = dict(series=out, share_mean=round(st.mean(sh), 3), share_min=min(sh), share_max=max(sh),
           share_mean_fy2017_19=round(st.mean(sh[:3]), 3), share_mean_fy2022_24=round(st.mean(sh[-3:]), 3),
           share_trend_per_year=slope, corr_level_rd_share=corr(rd, sh), corr_growth_rd_vs_dshare=corr(d_rd, d_sh),
           rd_growth=d_rd, share_diff=d_sh, rd_increase_years=sum(1 for x in d_rd if x > 0),
           margin_change_fy2019_fy2023_pt=round((out[6]['ord_margin'] - out[2]['ord_margin']) * 100, 2),
           margin_change_fy2023_fy2024_pt=round((out[7]['ord_margin'] - out[6]['ord_margin']) * 100, 2))
json.dump(res, open('output.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for o in out: print(o)
print({k: v for k, v in res.items() if k != 'series'})
