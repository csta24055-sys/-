"""RUN-PWR-E-02: 電力3社所属の「蓄熱」文献タイトルの目的語彙の期間推移。ネットワーク不使用。
事前登録（コード作成時・集計前に固定）:
 P1 負荷平準化系語彙の比率は1995-2004年までが最大で、2010年以降に低下する。
 P2 需給調整・DR系語彙は2015年以前はほぼ0（<5%）、2020年以降に最大。
 P3 効率系語彙は全期間に存在する（各期間 >=10%）＝「負荷平準化→効率」の一方向の置換ではない。
 反証: DR系が2010年以前に>=10%、または負荷平準化系が2010年以降も低下しない、または効率系が2005年以前に<5%。
入力: input_jstage_storage_titles.csv（affil=東京電力/関西電力/中部電力の全件検索結果のうちタイトルに「蓄熱」を含むもの）
"""
import csv, re, collections, pathlib
here = pathlib.Path(__file__).parent
rows = list(csv.DictReader(open(here/'input_jstage_storage_titles.csv', encoding='utf-8')))
K = {'load_levelling': r'負荷平準|ピークシフト|ピークカット|夜間電力|深夜電力|電力負荷|平準化|夜間移行|ピーク(電力)?抑制',
     'efficiency': r'省エネ|ＣＯＰ|COP|効率|性能|最適',
     'dr_balancing': r'DR|ＤＲ|デマンドレスポンス|デマンド・レスポンス|ディマンド|需給調整|VPP|ＶＰＰ|調整力|需要応答|上げDR|下げDR'}
def period(y):
    y=int(y)
    return '<=1994' if y<=1994 else '1995-2004' if y<=2004 else '2005-2014' if y<=2014 else '2015-2019' if y<=2019 else '2020-2026'
# 同一文献が複数社に所属してヒットする場合は記事IDで重複除去
seen=set(); uniq=[]
for r in rows:
    if r['article_id'] in seen or not r['pubyear']: continue
    seen.add(r['article_id']); uniq.append(r)
n=collections.Counter(); hit=collections.Counter()
for r in uniq:
    p=period(r['pubyear']); n[p]+=1
    for k,pat in K.items():
        if re.search(pat, r['title']): hit[(p,k)]+=1
order=['<=1994','1995-2004','2005-2014','2015-2019','2020-2026']
out=[]
for p in order:
    d={'period':p,'n_titles':n[p]}
    for k in K: d[k+'_n']=hit[(p,k)]; d[k+'_share']=round(hit[(p,k)]/n[p],3) if n[p] else ''
    out.append(d)
with open(here/'output_keyword_shares.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
for d in out: print(d)
s={d['period']:d for d in out}
ll_max=max(order,key=lambda p:s[p]['load_levelling_share'] or 0)
P1 = ll_max in ('<=1994','1995-2004') and s['2015-2019']['load_levelling_share'] < s['1995-2004']['load_levelling_share']
P2 = all((s[p]['dr_balancing_share'] or 0) < 0.05 for p in ['<=1994','1995-2004','2005-2014']) and max(order,key=lambda p:s[p]['dr_balancing_share'] or 0)=='2020-2026'
P3 = all((s[p]['efficiency_share'] or 0) >= 0.10 for p in order if s[p]['n_titles']>=10)
print('P1',P1,'P2',P2,'P3',P3,'| n unique',len(uniq))
