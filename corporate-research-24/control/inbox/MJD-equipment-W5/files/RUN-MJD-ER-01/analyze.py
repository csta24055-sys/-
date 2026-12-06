"""RUN-MJD-ER-01: 三菱地所設計の親会社・グループ向け比率の頑健性点検（ネットワーク呼出しなし）。
usage: python3 -I analyze.py input.csv > output.json"""
import csv, json, sys
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
out = {}
for r in rows:
    p = int(r['parent_sales_kyen']); pr = int(r['parent_receivable_kyen']); tr = int(r['total_receivable_kyen'])
    sib = int(r['sibling_sales_kyen'] or 0); seg = int(r['segment_design_revenue_myen']) * 1000
    d = {
        'parent_share_of_segment_design_revenue': round(p / seg, 4),
        'parent_plus_disclosed_sibling_share': round((p + sib) / seg, 4),
        'parent_share_of_total_receivables': round(pr / tr, 4),
        'receivable_share_over_revenue_share': round((pr / tr) / (p / seg), 3),
        # 分母（設計監理営業収益）に当社以外の会社・セグメント間振替が s の割合含まれるとき、比率が35%を超える s の閾値
        's_threshold_for_parent_share_over_35pct': round(1 - (p / seg) / 0.35, 4),
    }
    if r['segment_sales_count']:
        d['segment_revenue_per_sales_count_myen'] = round(seg / 1000 / int(r['segment_sales_count']), 3)
    out[r['fy']] = d
f, l = rows[0], rows[-1]
out['change_FY2016_FY2025'] = {
    'cms_deposit_pct': round(int(l['cms_deposit_kyen']) / int(f['cms_deposit_kyen']) - 1, 4),
    'seconded_bonus_pct': round(int(l['seconded_bonus_kyen']) / int(f['seconded_bonus_kyen']) - 1, 4),
    'parent_receivable_pct': round(int(l['parent_receivable_kyen']) / int(f['parent_receivable_kyen']) - 1, 4),
    'total_receivable_pct': round(int(l['total_receivable_kyen']) / int(f['total_receivable_kyen']) - 1, 4),
    'non_parent_receivable_pct': round((int(l['total_receivable_kyen']) - int(l['parent_receivable_kyen'])) / (int(f['total_receivable_kyen']) - int(f['parent_receivable_kyen'])) - 1, 4),
}
out['unit_price_change_FY2024_FY2025'] = round(out['FY2025']['segment_revenue_per_sales_count_myen'] / out['FY2024']['segment_revenue_per_sales_count_myen'] - 1, 4)
print(json.dumps(out, ensure_ascii=False, indent=1))
