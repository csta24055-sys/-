#!/usr/bin/env python3
"""問題データ・仕様・ジェネレータ・アプリを埋め込んだ単一ファイル dist/index.html を生成する。"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf8').read()


def load(p):
    try:
        v = json.loads(rd(p))
        return v if isinstance(v, list) else []
    except (OSError, ValueError):
        return []


data = {'spec': json.loads(rd('docs/exam_spec.json')), 'nonverbal': load('data/nonverbal.json'), 'verbal': load('data/verbal.json')}
safe = lambda s: re.sub(r'</(script)', r'<\\/\1', s, flags=re.I)
html = rd('src/index.template.html')
for key, val in (('/*__CSS__*/', rd('src/style.css')), ('/*__DATA__*/', safe(json.dumps(data, ensure_ascii=False, separators=(',', ':')))),
                 ('/*__GEN__*/', safe(rd('src/generators.js'))), ('/*__APP__*/', safe(rd('src/app.js')))):
    head, tail = html.split(key, 1)
    html = head + val + tail
os.makedirs(os.path.join(ROOT, 'dist'), exist_ok=True)
open(os.path.join(ROOT, 'dist/index.html'), 'w', encoding='utf8').write(html)
print(f"dist/index.html {len(html) // 1024}KB (非言語{len(data['nonverbal'])}問・言語{len(data['verbal'])}問)")
