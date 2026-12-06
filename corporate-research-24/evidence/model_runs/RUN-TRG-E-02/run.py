"""RUN-TRG-E-02: Scope1+2変動の分解（改訂・事業入替・境界・属性）。入力CSVのみ使用。"""
import csv, json, os
here = os.path.dirname(os.path.abspath(__file__))
R = list(csv.DictReader(open(os.path.join(here, 'input_vintages.csv'), encoding='utf-8')))
def val(c, vint, y, item):
    for r in R:
        if r['company_id']==c and r['source_vintage']==vint and r['target_year']==y and r['item']==item:
            return float(r['value_kt'])
    return None
res = {}
# 1) 双日：同一年度値の版間改訂
rev = []
for y, a, b in [('FY2020','FY2022yuho','FY2024yuho'),('FY2021','FY2022yuho','FY2024yuho'),('FY2022','FY2022yuho','FY2024yuho'),
                ('FY2023','FY2023yuho','FY2024yuho')]:
    x, z = val('SOJITZ',a,y,'s12'), val('SOJITZ',b,y,'s12')
    rev.append({'year': y, 'from': a, 'to': b, 'old_kt': x, 'new_kt': z, 'delta_kt': z-x, 'delta_pct': round(100*(z-x)/x,1)})
# FY2024: 速報(710, CO2のみ) -> 確定(799 location)
old = val('SOJITZ','FY2024yuho','FY2024','s12'); new = val('SOJITZ','ESG2025','FY2024','s12_location')
nonen = val('SOJITZ','ESG2025','FY2024','s1_nonenergy_ghg') + val('SOJITZ','ESG2025','FY2024','s2_nonenergy_ghg')
s2_old = val('SOJITZ','FY2024yuho','FY2024','s2_energy_co2'); s2_loc = val('SOJITZ','FY2025yuho','FY2024','s2_energy_co2_location')
s1_old = val('SOJITZ','FY2024yuho','FY2024','s1_energy_co2'); s1_new = val('SOJITZ','FY2025yuho','FY2024','s1_energy_co2')
decomp = {'total_delta_kt': new-old, 'nonenergy_ghg_added_kt': nonen, 'scope2_energy_co2_basis_or_finalisation_kt': s2_loc-s2_old,
          'scope1_energy_co2_change_kt': s1_new-s1_old,
          'residual_kt_rounding': round((new-old) - nonen - (s2_loc-s2_old) - (s1_new-s1_old),1)}
decomp['definitional_share_pct'] = round(100*(nonen + (s2_loc-s2_old))/(new-old),1)
rev.append({'year':'FY2024','from':'FY2024yuho(速報)','to':'ESG2025(保証)','old_kt':old,'new_kt':new,'delta_kt':new-old,'delta_pct':round(100*(new-old)/old,1)})
# 年度間の段差（ESG2025系列）
ser = {y: val('SOJITZ','ESG2025',y,'s12_location') for y in ['FY2021','FY2022','FY2023','FY2024','FY2025']}
steps = {f'{a}->{b}': ser[b]-ser[a] for a,b in [('FY2021','FY2022'),('FY2022','FY2023'),('FY2023','FY2024'),('FY2024','FY2025')]}
res['SOJITZ'] = {'revisions': rev, 'FY2024_revision_decomposition': decomp, 'yoy_steps_kt_location': steps,
                 'note': 'FY2022->FY2023 の -173kt は米国ガス火力発電事業売却の年度と一致（C-TRG-E-008）。因果は未証明（連結/持分区分未確認）。FY2019->FY2020 の -210kt は事象未特定。'}
# 2) 丸紅：石炭容量 vs Cat15 vs Scope1
c0, c1 = val('MARUBENI','tcfd','FY2019','coal_net_capacity_gw'), val('MARUBENI','tcfd','FY2025','coal_net_capacity_gw')
p0, p1 = val('MARUBENI','env_data_2026','FY2019','cat15_power_mt'), val('MARUBENI','env_data_2026','FY2025','cat15_power_mt')
s10, s11 = val('MARUBENI','env_data_2026','FY2019','s1_energy_co2_actionplan'), val('MARUBENI','env_data_2026','FY2025','s1_energy_co2_actionplan')
s20, s21 = val('MARUBENI','env_data_2026','FY2019','s2_market_actionplan'), val('MARUBENI','env_data_2026','FY2025','s2_market_actionplan')
pct = lambda a,b: round(100*(b-a)/a,1)
res['MARUBENI'] = {'coal_capacity_change_pct': pct(c0,c1), 'cat15_power_change_pct': pct(p0,p1),
   'scope1_energy_co2_change_pct': pct(s10,s11), 'scope2_market_change_pct': pct(s20,s21),
   'scope12_actionplan_delta_kt': round((s11+s21)-(s10+s20),1),
   'share_of_delta_from_scope2_pct': round(100*(s21-s20)/((s11+s21)-(s10+s20)),1),
   'elasticity_cat15_power_vs_coal_capacity': round(pct(p0,p1)/pct(c0,c1),2),
   's1_total_FY2021_to_FY2025_kt': round(val('MARUBENI','env_data_2026','FY2025','s1_total')-val('MARUBENI','env_data_2026','FY2021','s1_total'),1)}
# 3) 住友商事：単一資産
a, b, vp = val('SUMITOMO_CORP','climate_2026','FY2019','s12'), val('SUMITOMO_CORP','climate_2026','FY2024','s12'), val('SUMITOMO_CORP','climate_2026','FY2024','van_phong_attributed_increase')
res['SUMITOMO_CORP'] = {'delta_kt': b-a, 'van_phong_attributed_kt': vp, 'single_asset_share_pct': round(100*vp/(b-a),1)}
json.dump(res, open(os.path.join(here,'output.json'),'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
