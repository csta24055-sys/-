import urllib.request, urllib.parse, re, time, csv, sys
orgs=["新菱冷熱","新菱ホールディングス","城口研究所","新菱テクニカルサービス","新菱工業","大栄電気"]
texts={"all":None,"hvac":"空調"}
w=csv.writer(open(sys.argv[1],"w",newline=""))
w.writerow(["affil","query","text","pubyearfrom","pubyearto","totalResults","retrieved_at"])
for o in orgs:
  for k,t in texts.items():
    for (a,b) in [("2015","2025"),("1990","2025")]:
      p={"service":"3","affil":o,"pubyearfrom":a,"pubyearto":b,"count":"1"}
      if t: p["text"]=t
      u="https://api.jstage.jst.go.jp/searchapi/do?"+urllib.parse.urlencode(p)
      try:
        x=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"research-client"}),timeout=60).read().decode()
        n=re.search(r"<opensearch:totalResults>(\d+)<",x); n=n.group(1) if n else "NA"
      except Exception as e: n="ERR:"+str(e)[:40]
      w.writerow([o,k,t or "",a,b,n,"2026-12-06"]); time.sleep(0.4)
