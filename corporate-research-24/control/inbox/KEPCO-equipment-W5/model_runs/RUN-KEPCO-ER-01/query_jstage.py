"""RUN-KEPCO-ER-01 query: J-STAGE search API (service=3) totalResults by affiliation x full-text term x period,
plus title lists (no author names) for selected affiliation/term pairs. Usage: python3 query_jstage.py OUTDIR"""
import urllib.request, urllib.parse, re, time, csv, sys, html, os
O=sys.argv[1]
TITLES_ONLY=len(sys.argv)>2
orgs=["関西電力","関西電力送配電","関電エネルギーソリューション","関電エネルギー開発","オプテージ","ケイ・オプティコム","関電ファシリティーズ","関電不動産開発","ニュージェック","関電プラント"]
texts={"all":None,"hvac":"空調","dc":"データセンター","storage":"蓄熱","storage_sc":"蓄熱 需給調整","hvac_control":"空調 制御","hvac_measure":"空調 実測"}
periods=[(2015,2025),(2026,2026)]
def q(p):
    u="https://api.jstage.jst.go.jp/searchapi/do?"+urllib.parse.urlencode(p)
    return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"research-client"}),timeout=60).read().decode()
w=csv.writer(open(os.path.join(O,"input_jstage_counts.csv"),"a" if TITLES_ONLY else "w",newline=""))
if TITLES_ONLY: orgs=[]
None if TITLES_ONLY else w.writerow(["affil","query","text","pubyearfrom","pubyearto","totalResults","retrieved_at"])
for o in orgs:
  for k,t in texts.items():
    for a,b in periods:
      p={"service":"3","affil":o,"pubyearfrom":str(a),"pubyearto":str(b),"count":"1"}
      if t: p["text"]=t
      try:
        x=q(p); n=re.search(r"<opensearch:totalResults>(\d+)<",x); n=n.group(1) if n else "0"
      except Exception as e: n="ERR:"+str(e)[:40]
      w.writerow([o,k,t or "",a,b,n,"2026-12-06"]); time.sleep(0.3)
T=[("関西電力","空調",2020,2026),("関電エネルギーソリューション","空調",2015,2026),("関電エネルギーソリューション","蓄熱",2005,2026),("関西電力","データセンター",2015,2026),("オプテージ","データセンター",2015,2026)]
w2=csv.writer(open(os.path.join(O,"input_jstage_titles.csv"),"w",newline=""))
w2.writerow(["affil","text","pubyear","journal","title","link"])
for o,t,a,b in T:
    x=q({"service":"3","affil":o,"text":t,"pubyearfrom":str(a),"pubyearto":str(b),"count":"100"})
    for e in re.findall(r"<entry>(.*?)</entry>",x,re.S):
        g=lambda pat:(re.sub(r"<!\[CDATA\[(.*?)\]\]>",r"\1",re.search(pat,e,re.S).group(1),flags=re.S).strip() if re.search(pat,e,re.S) else "")
        ti=g(r"<article_title>\s*<ja>(.*?)</ja>") or g(r"<article_title>\s*<en>(.*?)</en>")
        jn=g(r"<material_title>\s*<ja>(.*?)</ja>") or g(r"<material_title>\s*<en>(.*?)</en>")
        w2.writerow([o,t,g(r"<pubyear>(\d+)</pubyear>"),html.unescape(re.sub(r"<.*?>","",jn)),html.unescape(re.sub(r"<.*?>","",ti)),g(r"<link[^>]*href=\"(.*?)\"")])
    time.sleep(0.3)
