"""RUN-ITOCHU-ER-02: ITOCHU group HVAC knowledge locus by legal name (J-STAGE affiliation counts 2015-2025).
Usage: python3 run.py (no network). Input: input_jstage_affil_counts.csv (from query_script.py; NA/ERR_001 = 0)."""
import csv, json, os
D = os.path.dirname(os.path.abspath(__file__))
role = {'伊藤忠商事':'capital_holder','伊藤忠アーバンコミュニティ':'property_manager','伊藤忠都市開発':'developer','伊藤忠テクノソリューションズ':'it_services_dc','伊藤忠エネクス':'energy_trading_holder','東京都市サービス':'heat_supply_operator','中設エンジ':'design_build_contractor','中央設備エンジニアリング':'design_build_contractor(old name)','大建工業':'materials_manufacturer','伊藤忠プランテック':'plant_trading','ファミリーマート':'retail_operator','西松建設':'general_contractor(22%)','伊藤忠丸紅鉄鋼':'steel_trading'}
c = {}
for r in csv.DictReader(open(os.path.join(D, 'input_jstage_affil_counts.csv'), encoding='utf-8')):
    n = int(r['totalResults']) if r['totalResults'].isdigit() else 0
    c.setdefault(r['affil'], {})[r['query']] = n
tab = [dict(affil=a, role=role.get(a), **q) for a, q in c.items()]
parent = c['伊藤忠商事']['hvac']
tech = [t for t in tab if t['role'] in ('heat_supply_operator','materials_manufacturer','design_build_contractor')]
out = {'table': tab, 'parent_hvac': parent,
       'technical_bodies_hvac_sum': sum(t['hvac'] for t in tech),
       'capital_or_management_bodies_hvac_sum': sum(t['hvac'] for t in tab if t['role'] in ('capital_holder','property_manager','developer','plant_trading','energy_trading_holder','steel_trading','retail_operator')),
       'prediction1_parent_below_each_technical_body': all(parent < t['hvac'] for t in tech)}
json.dump(out, open(os.path.join(D, 'output.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in out.items() if k != 'table'}, ensure_ascii=False))
