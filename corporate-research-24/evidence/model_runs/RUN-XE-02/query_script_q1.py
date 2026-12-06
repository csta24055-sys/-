import urllib.request, urllib.parse, re, time, csv, sys
orgs=["東京電力","関西電力","中部電力","電源開発","東京ガス","大阪ガス","東邦ガス","双日","丸紅","豊田通商","住友商事","伊藤忠商事","兼松","伊藤忠丸紅鉄鋼","東武不動産","東武鉄道","三菱地所","三菱地所設計","三井不動産","住友不動産","東急不動産","森ビル","日建設計","清水建設","鹿島建設","大成建設","大林組","竹中工務店","高砂熱学","新菱冷熱","三機工業","関電工","きんでん","トーエネック","九電工","ユアテック","エクシオ","日比谷総合設備","丸の内熱供給"]
texts={"all":None,"hvac":"空調","dc":"データセンター 空調","storage":"蓄熱","storage_dr":"蓄熱 デマンドレスポンス"}
out=csv.writer(open(sys.argv[1],"w",newline=""))
out.writerow(["affil","query","text","pubyearfrom","pubyearto","totalResults","retrieved_at"])
for o in orgs:
  for k,t in texts.items():
    p={"service":"3","affil":o,"pubyearfrom":"2015","pubyearto":"2025","count":"1"}
    if t: p["text"]=t
    u="https://api.jstage.jst.go.jp/searchapi/do?"+urllib.parse.urlencode(p)
    try:
      x=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"research-client"}),timeout=60).read().decode()
      n=re.search(r"<opensearch:totalResults>(\d+)<",x); n=n.group(1) if n else "NA"
    except Exception as e: n="ERR:"+str(e)[:40]
    out.writerow([o,k,t or "",2015,2025,n,"2026-12-06"]); time.sleep(0.4)
