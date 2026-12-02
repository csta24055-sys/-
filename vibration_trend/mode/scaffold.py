"""Scaffold lower-bound experiment: official size of programs that only read the case and write a constant answer."""
import sys
sys.path.insert(0,'../compact/golf');sys.path.insert(0,'../compact')
import auto
LAB5="'sustained_rise','step_stable','spike_recovery','no_change','insufficient_data'"
V={
'glob+json.dump(dict)':"import json,glob\nfor a in glob.glob('/input/*'):\n t,r=json.load(open(a)).values()\n json.dump(dict(label=L,onset_time=None),open('/output'+a[6:-2]+'out','w'))\n",
'no loop':"import json,glob\na,=glob.glob('/input/*')\nt,r=json.load(open(a)).values()\njson.dump(dict(label=L,onset_time=None),open('/output'+a[6:-2]+'out','w'))\n",
'os.listdir':"import json,os\nfor a in os.listdir('/input'):\n t,r=json.load(open('/input/'+a)).values()\n json.dump(dict(label=L,onset_time=None),open('/output/'+a[:-2]+'out','w'))\n",
'pathlib':"import json\nfrom pathlib import*\nfor a in Path('/input').iterdir():\n t,r=json.loads(a.read_text()).values()\n Path('/output',a.stem+'.out').write_text(json.dumps(dict(label=L,onset_time=None)))\n",
'replace(in,out) UNSAFE':"import json,glob\nfor a in glob.glob('/input/*'):\n t,r=json.load(open(a)).values()\n json.dump(dict(label=L,onset_time=None),open(a.replace('in','out'),'w'))\n",
'eval+write':"import glob\nfor a in glob.glob('/input/*'):\n t,r=eval(open(a).read()).values()\n open('/output'+a[6:-2]+'out','w').write('{\"label\":\"%s\",\"onset_time\":null}'%L)\n",
'print file=':"import json,glob\nfor a in glob.glob('/input/*'):\n t,r=json.load(open(a)).values()\n print(json.dumps(dict(label=L,onset_time=None)),file=open('/output'+a[6:-2]+'out','w'))\n",
'natural style':"import glob\nimport json\n\nfor path in glob.glob('/input/*'):\n    data = json.load(open(path))\n    t, r = data.values()\n    result = {'label': L, 'onset_time': None}\n    json.dump(result, open('/output' + path[6:-2] + 'out', 'w'))\n",
'tabs':"import json,glob\nfor a in glob.glob('/input/*'):\n\tt,r=json.load(open(a)).values()\n\tjson.dump(dict(label=L,onset_time=None),open('/output'+a[6:-2]+'out','w'))\n",
'no final newline':"import json,glob\nfor a in glob.glob('/input/*'):\n t,r=json.load(open(a)).values()\n json.dump(dict(label=L,onset_time=None),open('/output'+a[6:-2]+'out','w'))",
}
print('%-26s %8s %8s'%('scaffold','1 label','5 labels'))
for k,s in V.items():
    one=auto.size(s.replace('L',"'no_change'",1) if "'%L" not in s else s.replace("%L","%'no_change'"))
    five=auto.size(s.replace('L',"["+LAB5+"][0]",1) if "'%L" not in s else s.replace("%L","%["+LAB5+"][0]"))
    print('%-26s %8.1f %8.1f'%(k,one,five))
print('LICENSE only + empty main:',auto.size(''))
