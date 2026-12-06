"""RUN-HVC-E-05: 新菱冷熱の利益剰余金ブリッジ（H-SHINRYO-E-04のプロセストレーシング）。
暗黙の社外流出 = 前期末利益剰余金 + 当期純利益 − 当期末利益剰余金（配当・分割型分割による減少・その他を合算した残差。内訳は不明）。ネットワーク不使用。"""
import csv, os, json
D=os.path.dirname(os.path.abspath(__file__))
R=[r for r in csv.DictReader(open(os.path.join(D,'input_shinryo_bs.csv')))]
SP=[r for r in csv.DictReader(open(os.path.join(D,'input_special_items.csv')))]
out={}
for sc in ('連結','単体'):
    rs=sorted([r for r in R if r['scope']==sc],key=lambda r:int(r['period_no']))
    rows=[]
    for a,b in zip(rs,rs[1:]):
        outflow=int(a['retained_earnings'])+int(b['net_income'])-int(b['retained_earnings'])
        rows.append({'period':b['period_no'],'net_income':int(b['net_income']),'implied_outflow_from_RE':outflow,
                     'd_tangible_fixed_assets':int(b['tangible_fixed_assets'])-int(a['tangible_fixed_assets']),
                     'tangible_to_total_assets':round(int(b['tangible_fixed_assets'])/int(b['total_assets']),3),
                     'operating_margin':round(int(b['operating_income'])/int(b['sales']),4)})
    typical=[r['implied_outflow_from_RE'] for r in rows if r['period']!='70']
    out[sc]={'bridge':rows,'median_outflow_66_69':sorted(typical)[len(typical)//2],'outflow_70':rows[-1]['implied_outflow_from_RE'],
             'excess_outflow_70_vs_max_prior':rows[-1]['implied_outflow_from_RE']-max(typical)}
out['special_items']=SP
out['reading']='第70期の特別損益は小さく（単体 特別利益304・特別損失20百万円）、有形固定資産の第三者売却（売却益）や減損（特別損失）では説明しにくい。帳簿価額での移転（会社分割等）と整合。'
json.dump(out,open(os.path.join(D,'output.json'),'w'),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False))
