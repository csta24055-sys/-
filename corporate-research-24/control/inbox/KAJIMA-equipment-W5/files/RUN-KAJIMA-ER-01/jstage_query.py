import urllib.request, urllib.parse, re, time, csv, sys, json
qs=[("鹿島建物総合管理",None,"2015","2025"),("鹿島建物総合管理","空調","2015","2025"),("クリマテック",None,"2015","2025"),("クリマテック","空調","2015","2025"),
    ("鹿島建設","空調","2015","2025"),("鹿島建設","BEMS","2015","2025"),("鹿島建設","運用 エネルギー","2015","2025"),
    ("鹿島建設","シンガポール","2015","2026"),("鹿島建設","シーリングファン","2015","2026"),("鹿島建設","天井扇","2015","2026"),("鹿島建設","自然換気","2015","2026"),("鹿島建設","クリーンルーム","2015","2025")]
out=csv.writer(open(sys.argv[1],"w",newline="")); out.writerow(["affil","text","from","to","totalResults","titles_sample"])
for a,t,f,to in qs:
    p={"service":"3","affil":a,"pubyearfrom":f,"pubyearto":to,"count":"30"}
    if t: p["text"]=t
    u="https://api.jstage.jst.go.jp/searchapi/do?"+urllib.parse.urlencode(p)
    try:
        x=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"research-client"}),timeout=60).read().decode()
        n=re.search(r"<opensearch:totalResults>(\d+)<",x); n=n.group(1) if n else "NA"
        ents=re.findall(r"<entry>(.*?)</entry>",x,re.S)
        tl=[]
        for e in ents:
            ti=re.search(r"<article_title>.*?<ja><!\[CDATA\[(.*?)\]\]></ja>",e,re.S) or re.search(r"<article_title>.*?<en><!\[CDATA\[(.*?)\]\]></en>",e,re.S)
            y=re.search(r"<pubyear>(\d+)</pubyear>",e)
            if ti: tl.append((y.group(1) if y else "")+":"+ti.group(1).strip()[:90])
    except Exception as ex: n="ERR:"+str(ex)[:60]; tl=[]
    out.writerow([a,t or "",f,to,n," | ".join(tl)]); print(a,t,n); time.sleep(0.5)
