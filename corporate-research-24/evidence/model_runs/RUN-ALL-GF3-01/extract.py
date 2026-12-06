"""RUN-ALL-GF3-01 抽出スクリプト（RUN-ALL-GF-02の抽出に total_assets_usgaap を追加）。元の説明：RUN-ALL-GF-02 抽出スクリプト（RUN-ALL-GF-01と同一の規則）：正本台帳 evidence/metrics.jsonl から input/metrics_snapshot.csv と input/companies.csv を再生成する。
使い方: python3 extract.py [--root <リポジトリのルート>] [--extra <追加のmetrics.jsonl>...]
  既定のルートは本ファイルから上位へ evidence/metrics.jsonl を探して決める。
  --extra は統括のマージ前の受け箱（control/inbox/ALL-general-W7FIX/metrics.jsonl、M-ALL-GF-001）を読むためのもの。マージ後は不要（同一IDは重複除去）。
規則: 総合層の指標（IDの名前空間が -G- / -G2- / -GR- / -GF- を含むもの、M-CORE-、M-XG-）のうち、metric名が下表の同義語に一致するものを変数 var に割り当てる。
  RUN-ALL-G-01 の同義語（OLD）に、監査（AUD-ALL-GEN-02）で取りこぼしが判明した名前（ADD）を加えた。設備層（-E-/-E2-/-ER-/-EF-）は使わない。"""
import json, csv, re, sys, argparse
from pathlib import Path
OLD = {
 'mdd': ['share_price_max_drawdown_monthly'], 'px_cagr': ['share_price_cagr_ex_dividend'],
 'revenue': ['net_sales', 'revenue', 'consolidated_net_sales', 'consolidated_revenue', 'net_sales_consolidated', 'completed_works_or_net_sales', 'operating_revenue_consolidated', 'revenue_consolidated', 'operating_revenue'],
 'profit': ['ordinary_income', 'consolidated_ordinary_profit', 'ordinary_profit', 'ordinary_profit_consolidated', 'consolidated_ordinary_income', 'ordinary_income_consolidated'],
 'net_income': ['net_income_attributable', 'net_income_attributable_to_owners', 'net_income', 'net_income_attributable_to_parent', 'net_income_parent', 'net_income_attributable_consolidated', 'profit_attributable_to_owners'],
 'op_profit': ['consolidated_operating_income', 'operating_income', 'operating_income_consolidated'],
 'total_assets': ['total_assets', 'total_assets_consolidated'],
 'equity_ratio': ['equity_ratio', 'equity_ratio_consolidated', 'equity_ratio_attributable_to_owners', 'shareholders_equity_ratio_usgaap', 'equity_ratio_parent', 'equity_ratio_owners'],
 'roe': ['roe'],
 'emp_cons': ['employees_consolidated', 'employees', 'employee_count_consolidated'],
 'emp_parent': ['employees_parent', 'employees_standalone', 'employees_parent_working_headcount', 'employees_parent_company', 'employees_company', 'employees_nonconsolidated', 'employees_filing_company', 'employees_unconsolidated', 'employee_count_nonconsolidated'],
 'avg_age': ['average_age', 'average_age_parent', 'average_age_standalone'],
 'avg_tenure': ['average_tenure', 'average_tenure_parent', 'average_tenure_years'],
 'avg_salary': ['average_annual_salary', 'average_annual_salary_parent', 'average_annual_salary_standalone'],
 'opcf': ['operating_cash_flow', 'operating_cf'], 'rd': ['rd_expense'], 'female_mgr': ['female_manager_ratio'],
 'male_leave': ['male_childcare_leave_rate'], 'invcf': ['investing_cash_flow'], 'margin_direct': ['ordinary_margin_consolidated_calc'],
}
ADD = {
 'roe': ['roe_parent', 'roe_owners', 'roe_attributable_to_owners', 'roe_consolidated'],
 'avg_salary': ['average_annual_salary_non_consolidated', 'avg_annual_salary', 'avg_annual_salary_holding_company'],
 'emp_parent': ['employees_non_consolidated', 'employees_holding_company'],
 'female_mgr': ['female_management_ratio', 'female_manager_ratio_parent', 'female_manager_ratio_standalone', 'female_manager_ratio_holding_company'],
 'avg_age': ['average_age_company', 'average_age_non_consolidated', 'avg_age', 'avg_age_holding_company'],
 'avg_tenure': ['average_tenure_company', 'average_tenure_non_consolidated', 'average_tenure_standalone', 'avg_tenure', 'avg_tenure_holding_company'],
 'male_leave': ['male_childcare_leave_rate_parent', 'male_parental_leave_rate'],
 'total_assets': ['total_assets_usgaap'],  # RUN-ALL-GF3-01で追加（AUD-FIN-GEN-02：住友商事FY2006 M-SUMITOMO_CORP-GR-035の取りこぼし）
}
CLUSTER = {'TEPCO': 'PWR', 'KEPCO': 'PWR', 'CHUBU': 'PWR', 'JPOWER': 'PWR', 'SOJITZ': 'TRG', 'MARUBENI': 'TRG', 'KANEMATSU': 'TRS', 'TOYOTA_TSUSHO': 'TRG',
 'SUMITOMO_CORP': 'TRG', 'ITOCHU': 'TRG', 'MISI': 'TRS', 'TOBU_REAL_ESTATE': 'RED', 'MEC': 'RED', 'MJD': 'RED', 'SHIMIZU': 'GCN', 'KAJIMA': 'GCN',
 'TAISEI': 'GCN', 'OBAYASHI': 'GCN', 'TAKENAKA': 'GCN', 'TAKASAGO': 'HVC', 'SHINRYO': 'HVC', 'SANKI': 'HVC', 'KANDENKO': 'EIC', 'EXEO': 'EIC'}
IDNS = re.compile(r'^M-(CORE|XG)-|-(G|G2|GR|GF)-\d+$')
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--root'); ap.add_argument('--extra', nargs='*', default=[])
    a = ap.parse_args()
    here = Path(__file__).resolve().parent
    root = Path(a.root) if a.root else next(p for p in here.parents if (p / 'evidence/metrics.jsonl').is_file())
    m2v = {}
    for d in (OLD, ADD):
        for v, names in d.items():
            for n in names: m2v[n] = v
    files = [root / 'evidence/metrics.jsonl'] + [Path(x) for x in a.extra]
    seen, out = set(), []
    for fp in files:
        if not fp.is_file(): continue
        for line in fp.open(encoding='utf-8'):
            if not line.strip(): continue
            r = json.loads(line)
            if r['id'] in seen or r.get('company_id') not in CLUSTER or not IDNS.search(r['id']): continue
            v = m2v.get(r.get('metric'))
            if not v: continue
            seen.add(r['id'])
            out.append({'var': v, 'id': r['id'], 'company_id': r['company_id'], 'metric': r['metric'], 'period': r.get('period') or '', 'value': r.get('value'),
                        'unit': r.get('unit') or '', 'scope': r.get('scope') or '', 'source_id': r.get('source_id') or '', 'location': r.get('location') or ''})
    (here / 'input').mkdir(exist_ok=True)
    with open(here / 'input/metrics_snapshot.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    with open(here / 'input/companies.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['company_id', 'cluster']); [w.writerow([c, k]) for c, k in CLUSTER.items()]
    print('rows', len(out), 'from', [str(x) for x in files if x.is_file()])
if __name__ == '__main__': main()
