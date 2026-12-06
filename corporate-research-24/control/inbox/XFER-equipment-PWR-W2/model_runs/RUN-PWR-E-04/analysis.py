"""RUN-PWR-E-04: 電力4社の設備投資・研究開発の送配電（ネットワーク）比率と需要側（小売）研究費比率。ネットワーク不使用。
問い: H-CHUBU-E-02/03 の『送配電への集中（>=60%）』は中部電力固有か、規制ネットワーク事業一般の現象か（競合仮説）。
事前予測（転用前に固定）: 競合仮説『規制料金制度の一般的現象』が正しければ4社とも送配電比率>=50%。
『火力の連結外化（JERA）の帰結』が正しければ、火力を連結内に持つKEPCO・JPOWERでは<40%、JERA移管済のTEPCO・CHUBUでは>=50%。
"""
import csv, pathlib
here=pathlib.Path(__file__).parent
rows=list(csv.DictReader(open(here/'input_alloc.csv',encoding='utf-8')))
out=[{'company':r['company'],'fy':r['fy'],'item':r['item'],'segment':r['segment'],
      'share':round(int(r['value_mjpy'])/int(r['total_basis']),4)} for r in rows]
with open(here/'output_shares.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
for o in out: print(o)
cap={ (o['company'],o['fy']):o['share'] for o in out if o['item']=='capex' and o['segment'] in ('network_PG','network_TD')}
general = all(v>=0.5 for v in cap.values())
jera = all(cap[k]>=0.5 for k in cap if k[0] in ('TEPCO','CHUBU')) and all(cap[k]<0.4 for k in cap if k[0] in ('KEPCO','JPOWER'))
print('competing(general regulated-network) holds:',general,'| JERA-deconsolidation pattern holds:',jera)
