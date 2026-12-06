"""RUN-ALL-GF2-02 抽出スクリプト：正本台帳から三機のFY2020〜FY2025の売上・経常利益・連結人員と、期首受注残/売上（RUN-SANKI-GR-01 [1]）を input/sanki_obs.csv に書き出す。
使い方: python3 extract.py [--root <ルート>]
規則: 売上・経常利益は連結の指標ID（FY2020は M-HVC-G-023・M-HVC-E-087、FY2021〜FY2025は M-SANKI-G-001/002/005/006/009/010/013/014/017/018）。
連結人員は FY2020 が M-HVC-G-082、FY2021〜FY2025 が C-SANKI-GR-015 の文言。期首受注残/売上は evidence/model_runs/RUN-SANKI-GR-01/output.txt の [1] の系列。"""
import json, csv, re, argparse, ast
from pathlib import Path
ap = argparse.ArgumentParser(); ap.add_argument('--root'); a = ap.parse_args()
here = Path(__file__).resolve().parent
root = Path(a.root) if a.root else next(p for p in here.parents if (p / 'evidence/metrics.jsonl').is_file())
M = {r['id']: r for r in (json.loads(l) for l in open(root / 'evidence/metrics.jsonl', encoding='utf-8') if l.strip())}
C = {r['id']: r for r in (json.loads(l) for l in open(root / 'evidence/claims.jsonl', encoding='utf-8') if l.strip())}
IDS = {2020: ('M-HVC-G-023', 'M-HVC-E-087'), 2021: ('M-SANKI-G-001', 'M-SANKI-G-002'), 2022: ('M-SANKI-G-005', 'M-SANKI-G-006'),
       2023: ('M-SANKI-G-009', 'M-SANKI-G-010'), 2024: ('M-SANKI-G-013', 'M-SANKI-G-014'), 2025: ('M-SANKI-G-017', 'M-SANKI-G-018')}
st = C['C-SANKI-GR-015']['statement']
emp = {int(y): int(v.replace(',', '')) for y, v in re.findall(r'FY(\d{4}) ([\d,]+)', st.split('提出会社')[0])}
emp_basis = {y: 'C-SANKI-GR-015' for y in emp}
emp[2020] = int(M['M-HVC-G-082']['value']); emp_basis[2020] = 'M-HVC-G-082'
line = next(l for l in open(root / 'evidence/model_runs/RUN-SANKI-GR-01/output.txt', encoding='utf-8') if '期首受注残/売上' in l)
cover = ast.literal_eval(line.split(':', 1)[1].strip())
with open(here / 'input/sanki_obs.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['fy', 'sales', 'sales_id', 'ordinary', 'ordinary_id', 'emp_cons', 'emp_basis', 'backlog_cover_open', 'cover_basis'])
    for y, (s, o) in sorted(IDS.items()):
        w.writerow([y, M[s]['value'], s, M[o]['value'], o, emp[y], emp_basis[y], cover.get(y, ''), 'RUN-SANKI-GR-01 [1]'])
    w.writerow(['mean_FY2011_FY2024', '', '', '', '', '', '', round(sum(cover[y] for y in range(2011, 2025)) / 14, 4), 'RUN-SANKI-GR-01 [1]'])
print('rows', len(IDS))
