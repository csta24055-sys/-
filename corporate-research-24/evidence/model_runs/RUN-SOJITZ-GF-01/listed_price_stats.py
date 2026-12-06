"""RUN-SOJITZ-GF-01: 2768.T 月次終値（S-CORE-005の原JSON）から、上場（2003年4月）以降の最大下落率と年率（配当抜き）を再計算する。
使い方: python3 -I listed_price_stats.py <path to evidence/raw/market/2768.T.json>"""
import json, sys, datetime
d = json.load(open(sys.argv[1]))
r = d['chart']['result'][0]
rows = [(datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime('%Y-%m'), x)
        for t, x in zip(r['timestamp'], r['indicators']['quote'][0]['close']) if x is not None]
def mdd(rs):
    pk = rs[0]; best = (0.0, None, None)
    for m, x in rs:
        if x > pk[1]: pk = (m, x)
        dd = x / pk[1] - 1
        if dd < best[0]: best = (dd, pk, (m, x))
    return best
print('full series MDD', mdd(rows))
post = [x for x in rows if x[0] >= '2003-04']
print('post-listing MDD (from 2003-04)', mdd(post))
s, e = post[0], rows[-1]
yrs = (datetime.datetime.strptime(e[0], '%Y-%m') - datetime.datetime.strptime(s[0], '%Y-%m')).days / 365.25
print('post-listing start', s, 'end', e, 'years', round(yrs, 2), 'CAGR ex-div', round((e[1] / s[1]) ** (1 / yrs) - 1, 4))
