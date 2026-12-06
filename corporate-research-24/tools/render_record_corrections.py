"""Coordinator-only: render shared/record_corrections.md from control/record_corrections.json (append-only list).
Usage: python3 tools/render_record_corrections.py
"""
from pathlib import Path
import json, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT

corr = json.loads((ROOT / 'control/record_corrections.json').read_text(encoding='utf-8'))
L = ['# 記録訂正一覧（統括管理）', '',
     '状態：W5〜W7で判明した既存記録の誤り。研究記録は追記専用のため原記録は変更せず、訂正記録（correct_ids）または本一覧で参照する。'
     '報告書・統合・監査は誤記録を単独根拠にしない。', '',
     '| 誤りのある記録 | 問題 | 訂正・正しい記録 | 発見 |', '|---|---|---|---|']
for c in corr:
    ok = ', '.join(c.get('correct_ids') or []) or '（訂正記録なし：本一覧で訂正）'
    L.append(f"| {', '.join(c['ids'])} | {c['problem'].replace('|', '／')} | {ok} | {c.get('found_by', '')} |")
(ROOT / 'shared/record_corrections.md').write_text('\n'.join(L) + '\n', encoding='utf-8')
print(json.dumps({'corrections': len(corr)}))
