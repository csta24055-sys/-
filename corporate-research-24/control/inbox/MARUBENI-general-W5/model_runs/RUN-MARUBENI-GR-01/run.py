"""RUN-MARUBENI-GR-01: 丸紅の本体人員弾性（局面別）と持分比率ショック・回復の分解。
入力: input_panel.csv（有報の主要な経営指標等・従業員の状況から手入力）。実行: python3 run.py > output.txt"""
import csv, math, sys, os
rows=[r for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'input_panel.csv'),encoding='utf-8'))]
D={int(r['fy']):r for r in rows}
f=lambda fy,k: float(D[fy][k]) if D.get(fy) and D[fy][k] not in ('',None) else None
print('[A] 局面別の長期差分弾性 ε=Δln本体/Δln連結')
for a,b in [(2005,2010),(2010,2015),(2015,2025),(2010,2025),(2005,2025)]:
    dc=math.log(f(b,'emp_cons')/f(a,'emp_cons')); dp=math.log(f(b,'emp_parent')/f(a,'emp_parent'))
    print(f'  FY{a}->FY{b}: Δln連結={dc:+.3f} Δln本体={dp:+.3f} ε={dp/dc:+.2f}  本体変化={math.exp(dp)-1:+.1%} 連結変化={math.exp(dc)-1:+.1%}')
print('[B] 年次弾性（連続年の対、FY2010以降、FY2015を含む）')
xs=[];ys=[];big=[]
for y in range(2011,2026):
    if f(y,'emp_parent') and f(y-1,'emp_parent'):
        x=math.log(f(y,'emp_cons')/f(y-1,'emp_cons')); yy=math.log(f(y,'emp_parent')/f(y-1,'emp_parent'))
        xs.append(x); ys.append(yy)
        if x>=math.log(1.10): big.append((y,round(x,3),round(yy,3)))
n=len(xs); mx=sum(xs)/n; my=sum(ys)/n
beta=sum((a-mx)*(b-my) for a,b in zip(xs,ys))/sum((a-mx)**2 for a in xs)
print(f'  n={n} 傾き={beta:+.3f}  連結+10%以上の年(FY,Δln連結,Δln本体)={big}')
xs2=[x for x,y in zip(xs,ys)]; 
# 感度: FY2015の対を除いた場合（RUN-TRG-G-01相当）
xs3=[];ys3=[]
for y in range(2011,2026):
    if y in (2015,2016): continue
    if f(y,'emp_parent') and f(y-1,'emp_parent'):
        xs3.append(math.log(f(y,'emp_cons')/f(y-1,'emp_cons'))); ys3.append(math.log(f(y,'emp_parent')/f(y-1,'emp_parent')))
m3=sum(xs3)/len(xs3); n3=sum(ys3)/len(ys3)
b3=sum((a-m3)*(b-n3) for a,b in zip(xs3,ys3))/sum((a-m3)**2 for a in xs3)
print(f'  感度: FY2015を含む2対を除くと n={len(xs3)} 傾き={b3:+.3f}')
print('[C] 出向比率（他社への出向者/提出会社従業員）')
for y in (2005,2014,2015,2020,2025):
    print(f'  FY{y}: {int(f(y,"seconded"))}/{int(f(y,"emp_parent"))} = {f(y,"seconded")/f(y,"emp_parent"):.1%}')
print('[D] 持分比率ショックと回復（同一会計基準内、−1pt以上の低下）')
ys_=sorted(y for y in D if y>=2011)
for y in ys_:
    if f(y-1,'equity_ratio_pct') is None: continue
    d=f(y,'equity_ratio_pct')-f(y-1,'equity_ratio_pct')
    if d<=-1:
        pre=f(y-1,'equity_ratio_pct'); rec=None
        for z in ys_:
            if z>y and f(z,'equity_ratio_pct')>=pre: rec=z; break
        print(f'  FY{y}: {pre:.2f}->{f(y,"equity_ratio_pct"):.2f} ({d:+.2f}pt) 当期利益={f(y,"ni_parent_mn"):,.0f} 包括利益={f(y,"ci_parent_mn"):,.0f} 回復年=FY{rec} ({rec-y}年)')
print('[E] FY2015→FY2016の持分増加の分解（百万円）')
dE=f(2016,'equity_parent_mn')-f(2015,'equity_parent_mn'); ci=f(2016,'ci_parent_mn'); hyb=243589
print(f'  持分増加={dE:,.0f} 包括利益={ci:,.0f}({ci/dE:.0%}) 永久劣後ローン(その他資本性金融商品)={hyb:,.0f}({hyb/dE:.0%}) 残差(配当等)={dE-ci-hyb:,.0f}')
ta=f(2016,'total_assets_mn'); E16=f(2016,'equity_parent_mn')
print(f'  実績比率={E16/ta:.2%}  劣後ローンなし・総資産不変={ (E16-hyb)/ta:.2%}  劣後ローンなし・総資産も同額減={(E16-hyb)/(ta-hyb):.2%}  比較: FY2014 {f(2014,"equity_ratio_pct")}% FY2015 {f(2015,"equity_ratio_pct")}%')
print('[F] FY2019ショック後の回復（FY2019末→FY2022末、百万円）')
dE=f(2022,'equity_parent_mn')-f(2019,'equity_parent_mn'); sci=sum(f(y,'ci_parent_mn') for y in (2020,2021,2022)); sni=sum(f(y,'ni_parent_mn') for y in (2020,2021,2022))
print(f'  持分増加={dE:,.0f}  包括利益累計={sci:,.0f}  当期利益累計={sni:,.0f}  包括利益−持分増加={sci-dE:,.0f}（配当・自己株式・トランシェA弁済等の流出）')
print('[G] 2000年代初頭（米国基準、純資産）')
for y in (2001,2002,2003,2004,2005): print(f'  FY{y}: 自己資本比率={f(y,"equity_ratio_pct")}% 純資産={f(y,"equity_parent_mn"):,.0f} 当期純損益={f(y,"ni_parent_mn"):,.0f}')
ext=75500+30897+30781; dNA=f(2005,'equity_parent_mn')-f(2002,'equity_parent_mn')
print(f'  FY2002末→FY2005末の純資産増加={dNA:,.0f} うち優先株第三者割当75,500＋転換社債転換61,678={ext:,.0f}（{ext/dNA:.0%}）; 当期純利益累計FY2003-05={sum(f(y,"ni_parent_mn") for y in (2003,2004,2005)):,.0f}')
print('[H] FY2015の前年差（億円、税前・非支配持分前、S-MARUBENI-G2-001 p.27の記載差額）')
one=416+736-239; eq=-581; rec=-372-192+56-164; tax=-111
print(f'  識別可能な一過性（固定資産損益+416・有価証券損益+736・その他−239）={one:+}  持分法={eq:+}  経常的（売上総利益−372・販管費−192・利息+56・配当−164）={rec:+}  法人税={tax:+}  合計={one+eq+rec+tax:+}（報告: 当期利益−433）')
print(f'  持分法の全額を一過性とみなしても一過性合計={one+eq:+}（改善）、経常的={rec:+}（悪化）')
