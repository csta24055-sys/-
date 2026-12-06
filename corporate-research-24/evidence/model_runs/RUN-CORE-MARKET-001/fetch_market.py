"""RUN-CORE-MARKET-001: long-term monthly share prices for listed target companies.

Source: Yahoo Finance chart API (secondary aggregator). Raw JSON is cached under evidence/raw/market/
(not committed, terms of use). Committed outputs are derived: year-end close / adjusted close per year,
summary statistics. Ticker -> company mapping is verified against the API's returned name (meta) and
must also be confirmed by the identity tasks (securities code in 有価証券報告書).
Run from the repository root: python3 evidence/model_runs/RUN-CORE-MARKET-001/fetch_market.py
"""
import csv, datetime, json, math, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
RAW = ROOT / 'evidence/raw/market'
TICKERS = {  # company_id: (ticker, role)
    'TEPCO': ('9501.T', 'self'), 'KEPCO': ('9503.T', 'self'), 'CHUBU': ('9502.T', 'self'), 'JPOWER': ('9513.T', 'self'),
    'SOJITZ': ('2768.T', 'self'), 'MARUBENI': ('8002.T', 'self'), 'KANEMATSU': ('8020.T', 'self'),
    'TOYOTA_TSUSHO': ('8015.T', 'self'), 'SUMITOMO_CORP': ('8053.T', 'self'), 'ITOCHU': ('8001.T', 'self'),
    'MEC': ('8802.T', 'self'), 'SHIMIZU': ('1803.T', 'self'), 'KAJIMA': ('1812.T', 'self'), 'TAISEI': ('1801.T', 'self'),
    'OBAYASHI': ('1802.T', 'self'), 'TAKASAGO': ('1969.T', 'self'), 'SANKI': ('1961.T', 'self'),
    'KANDENKO': ('1942.T', 'self'), 'EXEO': ('1951.T', 'self'),
    'TOBU_REAL_ESTATE': ('9001.T', 'parent_context_only_not_substitute'),
}
UNLISTED = ['MISI', 'TOBU_REAL_ESTATE', 'MJD', 'TAKENAKA', 'SHINRYO']


def fetch(t):
    RAW.mkdir(parents=True, exist_ok=True)
    url = f'https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=max&interval=1mo&events=div,split'
    for attempt in range(4):
        r = subprocess.run(['curl', '-s', '--max-time', '40', '-A', 'Mozilla/5.0', url], capture_output=True, text=True)
        try:
            d = json.loads(r.stdout)
            (RAW / f'{t}.json').write_text(r.stdout, encoding='utf-8')
            return url, d['chart']['result'][0]
        except Exception:
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f'fetch failed {t}')


def main():
    retrieved = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    annual, summary = [], []
    for cid, (t, role) in TICKERS.items():
        url, d = fetch(t)
        meta = d.get('meta', {})
        ts = d['timestamp']
        q = d['indicators']['quote'][0]['close']
        adj = (d['indicators'].get('adjclose') or [{}])[0].get('adjclose') or [None] * len(ts)
        by_year = {}
        for x, c, a in zip(ts, q, adj):
            if c is None:
                continue
            dt = datetime.datetime.fromtimestamp(x, datetime.timezone.utc)
            by_year[dt.year] = (dt.date().isoformat(), c, a)
        for y, (dte, c, a) in sorted(by_year.items()):
            annual.append({'company_id': cid, 'ticker': t, 'role': role, 'year': y, 'last_month': dte,
                           'close': round(c, 2), 'adjclose': round(a, 4) if a else ''})
        closes = [(datetime.datetime.fromtimestamp(x, datetime.timezone.utc).date(), c) for x, c in zip(ts, q) if c]
        peak, mdd, mdd_peak, mdd_trough = -1, 0, None, None
        for dt, c in closes:
            if c > peak:
                peak, pk_dt = c, dt
            dd = c / peak - 1
            if dd < mdd:
                mdd, mdd_peak, mdd_trough = dd, pk_dt, dt
        first, last = closes[0], closes[-1]
        yrs = (last[0] - first[0]).days / 365.25
        summary.append({'company_id': cid, 'ticker': t, 'role': role, 'api_name': meta.get('longName') or meta.get('shortName'),
                        'exchange': meta.get('fullExchangeName') or meta.get('exchangeName'), 'currency': meta.get('currency'),
                        'first_month': first[0].isoformat(), 'first_close': round(first[1], 2),
                        'last_month': last[0].isoformat(), 'last_close': round(last[1], 2),
                        'price_cagr_ex_div': round((last[1] / first[1]) ** (1 / yrs) - 1, 4) if yrs > 0 else '',
                        'max_drawdown': round(mdd, 4), 'mdd_peak': str(mdd_peak), 'mdd_trough': str(mdd_trough),
                        'n_dividend_events': len((d.get('events') or {}).get('dividends') or {}),
                        'n_split_events': len((d.get('events') or {}).get('splits') or {}),
                        'source_url': url, 'retrieved_at': retrieved})
        time.sleep(1)
    with (OUT / 'annual_close.csv').open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(annual[0]), lineterminator='\n'); w.writeheader(); w.writerows(annual)
    with (OUT / 'summary.csv').open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(summary[0]), lineterminator='\n'); w.writeheader(); w.writerows(summary)
    (OUT / 'unlisted.json').write_text(json.dumps({'unlisted_or_not_separately_listed': UNLISTED,
        'rule': '非上場は株価欠測。親会社株価は文脈としてのみ表示し代用しない。'}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False, indent=0)[:6000])


if __name__ == '__main__':
    main()
