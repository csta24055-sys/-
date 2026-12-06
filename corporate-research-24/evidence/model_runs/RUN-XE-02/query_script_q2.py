import urllib.request, urllib.parse, re, time, csv, sys
Q=[("協和エクシオ","all",None),("協和エクシオ","hvac","空調"),("エクシオグループ","all",None),
("東京電力","storage_sc","蓄熱 需給調整"),("関西電力","storage_sc","蓄熱 需給調整"),("中部電力","storage_sc","蓄熱 需給調整"),("東京ガス","storage_sc","蓄熱 需給調整"),("大阪ガス","storage_sc","蓄熱 需給調整"),("東邦ガス","storage_sc","蓄熱 需給調整"),
("東京電力","storage_ps","蓄熱 負荷平準化"),("関西電力","storage_ps","蓄熱 負荷平準化"),("中部電力","storage_ps","蓄熱 負荷平準化"),("東京ガス","storage_ps","蓄熱 負荷平準化"),("大阪ガス","storage_ps","蓄熱 負荷平準化"),("東邦ガス","storage_ps","蓄熱 負荷平準化"),
("森ビル","patentlike","空調 実測"),("三菱地所設計","hvac_measure","空調 実測"),("三井不動産","hvac_measure","空調 実測"),
("鹿島建設","dc_check","データセンター"),("高砂熱学","dc_check","データセンター")]
out=csv.writer(open(sys.argv[1],"w",newline=""))
out.writerow(["affil","query","text","pubyearfrom","pubyearto","totalResults","retrieved_at"])
for o,k,t in Q:
    p={"service":"3","affil":o,"pubyearfrom":"2015","pubyearto":"2025","count":"1"}
    if t: p["text"]=t
    x=urllib.request.urlopen(urllib.request.Request("https://api.jstage.jst.go.jp/searchapi/do?"+urllib.parse.urlencode(p),headers={"User-Agent":"research-client"}),timeout=60).read().decode()
    n=re.search(r"<opensearch:totalResults>(\d+)<",x); st=re.search(r"<status>(\d+)<",x)
    out.writerow([o,k,t or "",2015,2025,n.group(1) if n else "0(status%s)"%(st.group(1) if st else "?"),"2026-12-06"]); time.sleep(0.4)
