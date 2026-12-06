"""RUN-RED-E-02: Scope3カテゴリー2（資本財）と連結設備投資の連動検定。入力CSVのみ使用。"""
import csv, json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
R = list(csv.DictReader(open(os.path.join(HERE, 'input_cat2_capex.csv'), encoding='utf-8')))
x = [float(r['capex_mjpy']) for r in R]; y = [float(r['cat2_t']) for r in R]; fy = [int(r['fy']) for r in R]
def pearson(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    sab = sum((i - ma) * (j - mb) for i, j in zip(a, b))
    return sab / math.sqrt(sum((i - ma) ** 2 for i in a) * sum((j - mb) ** 2 for j in b))
def rank(v):
    s = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v)
    for k, i in enumerate(s): r[i] = k + 1
    return r
out = {'n': len(R), 'pearson_levels': round(pearson(x, y), 3), 'spearman_levels': round(pearson(rank(x), rank(y)), 3)}
dx = [math.log(x[i] / x[i - 1]) for i in range(1, len(x))]; dy = [math.log(y[i] / y[i - 1]) for i in range(1, len(y))]
out['pearson_log_changes'] = round(pearson(dx, dy), 3)
out['same_sign_changes'] = sum(1 for a, b in zip(dx, dy) if a * b > 0); out['n_changes'] = len(dx)
out['cat2_per_capex_t_per_mjpy'] = {fy[i]: round(y[i] / x[i], 2) for i in range(len(R))}
loo = {}
for k in range(len(R)):
    xa = [v for i, v in enumerate(x) if i != k]; ya = [v for i, v in enumerate(y) if i != k]
    loo[fy[k]] = round(pearson(xa, ya), 3)
out['leave_one_out_pearson'] = loo
json.dump(out, open(os.path.join(HERE, 'output_summary.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
