"""RUN-HVC-G-04: 資本配分仮説（H-TAKASAGO-G-02, H-SANKI-G-02, H-SHINRYO-G-02）の検証計算。ネットワーク呼び出しなし。"""
import csv, os
here=os.path.dirname(os.path.abspath(__file__))
D={}
for r in csv.DictReader(open(os.path.join(here,'input_capital.csv'),encoding='utf-8')):
    D[(r['company'],r['period'],r['item'])]=float(r['value'])
g=lambda c,p,i: D.get((c,p,i))
out=['== TAKASAGO 株主還元 vs 設備投資+研究開発費（+M&A）']
cum_inv=0
for fy in range(2021,2026):
    p=f'FY{fy}'; inv=g('TAKASAGO',p,'capex')+g('TAKASAGO',p,'rd'); ma=g('TAKASAGO',p,'ma_subsidiary_acq') or 0; ret=g('TAKASAGO',p,'returns')
    if fy>=2023: cum_inv+=inv+ma
    out.append(f'  {p}: 投資(設備+研究){inv:.0f} +M&A{ma:.0f} / 還元{ret:.0f} -> {"還元>投資" if ret>inv+ma else "投資>還元"}')
out.append(f'  MTP2026(FY2023-2026) 成長投資枠900億円に対するFY2023-2025の設備+研究+子会社取得累計: {cum_inv:.0f}百万円 = {cum_inv/g("TAKASAGO","MTP2026","growth_plan")*100:.0f}%（定義差に注意：人的資本・投資有価証券等を含むか不明）')
h=('TAKASAGO','H1FY2026')
out.append(f'  H1FY2026: 設備投資CF{g(*h,"capex_cf"):.0f} / 配当{g(*h,"dividends_cf"):.0f} / 自社株{g(*h,"buyback_cf"):.0f} / 有利子負債返済{g(*h,"debt_repay_cf"):.0f}')
roe0,roe1=g('TAKASAGO','FY2022','roe'),g('TAKASAGO','FY2025','roe'); ni0,ni1=g('TAKASAGO','FY2022','net_income'),g('TAKASAGO','FY2025','net_income')
eq0,eq1=ni0/(roe0/100),ni1/(roe1/100)
# 反実仮想: FY2025の還元20636が無ければ平均自己資本はその半分程度（期中平均）大きい
eq1_cf=eq1+g('TAKASAGO','FY2025','returns')/2
out.append(f'  ROE分解: 平均自己資本(逆算) {eq0:.0f}->{eq1:.0f} (x{eq1/eq0:.2f}), 純利益 x{ni1/ni0:.2f}; ROE {roe0}->{roe1}')
out.append(f'  反実仮想（FY2025還元なし、期中平均で半額効果）ROE={ni1/eq1_cf*100:.1f}% -> 還元の寄与 約{roe1-ni1/eq1_cf*100:.1f}pt / ROE上昇{roe1-roe0:.1f}pt のうち {100*(roe1-ni1/eq1_cf*100)/(roe1-roe0):.0f}%')
out.append('== SANKI 中計の計画対実績')
out.append(f'  Phase3 成長投資 {g("SANKI","Phase3","growth_actual_cum"):.0f}/{g("SANKI","Phase3","growth_plan"):.0f} = {g("SANKI","Phase3","growth_actual_cum")/g("SANKI","Phase3","growth_plan")*100:.0f}%; 自己株式 {g("SANKI","Phase3","buyback_actual_shares")/g("SANKI","Phase3","buyback_plan_shares")*100:.0f}%; 配当性向 実績 {g("SANKI","FY2022","payout_actual")}%, {g("SANKI","FY2023","payout_actual")}% (目標50%以上)')
need=40000-g('SANKI','FY2025','growth_actual')-g('SANKI','H1FY2026','investing_cf')
out.append(f'  MTP2027 成長投資 FY2025 {g("SANKI","FY2025","growth_actual"):.0f} + H1FY2026 投資CF {g("SANKI","H1FY2026","investing_cf"):.0f}（上限推計） -> 反証閾値400億円まで残り{need:.0f}百万円を残り1.5年で要する')
out.append('== SHINRYO 利益剰余金からの逆算分配')
re20,re24,re25=g('SHINRYO','FY2020','retained_earnings_end'),g('SHINRYO','FY2024','retained_earnings_end'),g('SHINRYO','FY2025','retained_earnings_end')
ni_21_24=sum(g('SHINRYO',f'FY{y}','net_income') for y in range(2021,2025)); ni25=g('SHINRYO','FY2025','net_income')
d_21_24=re20+ni_21_24-re24; d25=re24+ni25-re25
out.append(f'  FY2021-2024: 純利益累計{ni_21_24:.0f} 剰余金減少要因{d_21_24:.0f} -> 推定分配率{d_21_24/ni_21_24*100:.0f}%')
out.append(f'  FY2025: 純利益{ni25:.0f} 剰余金減少要因{d25:.0f} ({d25/ni25*100:.0f}%); 同年 有形固定資産減少{g("SHINRYO","FY2024","tangible_fixed_assets")-g("SHINRYO","FY2025","tangible_fixed_assets"):.0f}')
out.append(f'  FY2021-2025通算: {(d_21_24+d25)/(ni_21_24+ni25)*100:.0f}%（W1の約99%に対応）; FY2025の一回性要因を除くと約{d_21_24/ni_21_24*100:.0f}%')
open(os.path.join(here,'output.txt'),'w',encoding='utf-8').write('\n'.join(out)+'\n'); print('\n'.join(out))
