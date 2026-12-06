"""J-STAGE WebAPI service=3 affiliation counts (2015-2025), same protocol as RUN-XE-02. Writes CSV to argv[1]."""
import sys, urllib.parse, urllib.request, re, csv, time, datetime
orgs=['伊藤忠商事','伊藤忠アーバンコミュニティ','伊藤忠都市開発','伊藤忠テクノソリューションズ','伊藤忠エネクス','東京都市サービス','中設エンジ','中央設備エンジニアリング','大建工業','伊藤忠プランテック','ファミリーマート','西松建設','伊藤忠丸紅鉄鋼']
qs=[('all',''),('hvac','空調'),('vent','換気'),('dhc','地域冷暖房')]
out=csv.writer(open(sys.argv[1],'w',newline=''))
out.writerow(['affil','query','text','pubyearfrom','pubyearto','totalResults','status','retrieved_at'])
for o in orgs:
    for qn,t in qs:
        p={'service':'3','affil':o,'pubyearfrom':'2015','pubyearto':'2025','count':'1'}
        if t: p['text']=t
        u='https://api.jstage.jst.go.jp/searchapi/do?'+urllib.parse.urlencode(p)
        try:
            x=urllib.request.urlopen(u,timeout=40).read().decode('utf-8','replace')
            m=re.search(r'<opensearch:totalResults>(\d+)<',x); s=re.search(r'<status>(\w+)</status>',x)
            n=m.group(1) if m else 'NA'; st=s.group(1) if s else ''
        except Exception as e:
            n='NA'; st='error:'+type(e).__name__
        out.writerow([o,qn,t,2015,2025,n,st,datetime.date.today().isoformat()])
        print(o,qn,n,st,flush=True); time.sleep(0.4)
