import urllib.request, urllib.parse, re, time, csv, sys
Q=[("三機工業","all",None,2015,2025),("三機工業","hvac","空調",2015,2025),("三機工業","all",None,2000,2014),("三機工業","hvac","空調",2000,2014),
   ("三機工業","cleanroom","クリーンルーム",2000,2025),("三機工業","stratified","成層",2000,2025),("三機工業","dehumid","除湿",2000,2025),
   ("三機工業","esp","電気集じん",2000,2025),("三機工業","airflow","風量",2000,2025),("三機工業","lca","LCA",2000,2025),("三機工業","water","下水",2000,2025),
   ("三機テクノサポート","all",None,2000,2025),("三機産業設備","all",None,2000,2025),("三機アクアテック","all",None,2000,2025),("三機環境サービス","all",None,2000,2025),("三機グリーンテック","all",None,2000,2025),("三機化工建設","all",None,2000,2025)]
w=csv.writer(open(sys.argv[1],"w",newline="")); w.writerow(["affil","query","text","from","to","totalResults","retrieved_at"])
for a,k,t,f,to in Q:
    p={"service":"3","affil":a,"pubyearfrom":str(f),"pubyearto":str(to),"count":"1"}
    if t: p["text"]=t
    u="https://api.jstage.jst.go.jp/searchapi/do?"+urllib.parse.urlencode(p)
    try:
        x=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"research-client"}),timeout=60).read().decode()
        n=re.search(r"<opensearch:totalResults>(\d+)<",x); n=n.group(1) if n else "NA"
    except Exception as e: n="ERR:"+str(e)[:40]
    w.writerow([a,k,t or "",f,to,n,"2026-12-06"]); print(a,k,f,to,n); time.sleep(0.4)
