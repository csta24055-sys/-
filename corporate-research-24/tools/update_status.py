"""Coordinator-only status transitions for counterexamples (K) and transfers (X).

Research content is append-only; only the `status` field (and an appended `status_history`) of
K/X records may change, e.g. K open -> returned -> revalidated -> resolved after the origin company's
re-validation (V record) is merged. Every change is logged to control/status_log.jsonl.
Usage: python3 tools/update_status.py K-PWR-G-001 returned --by TEPCO-general-W5 [--ref V-...]
"""
from pathlib import Path
import argparse, datetime, json, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, KINDS, VOCAB, read_jsonl, append_jsonl

ap = argparse.ArgumentParser()
ap.add_argument('record_id'); ap.add_argument('status'); ap.add_argument('--by', required=True); ap.add_argument('--ref', default='')
a = ap.parse_args()
kind = {'K': 'counterexamples', 'X': 'transfers'}[a.record_id[0]]
vocab = VOCAB['counterexample_status' if kind == 'counterexamples' else 'transfer_status']
if a.status not in vocab:
    sys.exit(f'bad status {a.status}')
path = ROOT / KINDS[kind][0]
rows, errs = read_jsonl(path)
hit = [r for r in rows if r['id'] == a.record_id]
if errs or len(hit) != 1:
    sys.exit(f'record not found/ledger error {errs}')
stamp = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()
r = hit[0]
r.setdefault('status_history', []).append({'from': r['status'], 'to': a.status, 'by': a.by, 'ref': a.ref, 'at': stamp})
old, r['status'] = r['status'], a.status
path.write_text(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in rows), encoding='utf-8')
append_jsonl('control/status_log.jsonl', [{'record_id': a.record_id, 'from': old, 'to': a.status, 'by': a.by, 'ref': a.ref, 'at': stamp}])
print(f'{a.record_id}: {old} -> {a.status}')
