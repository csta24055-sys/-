"""Build per company x layer evidence packs for report writers (generated from canonical ledgers).

Writes shared/packs/<CID>_<layer>.md: identity, sources (with locator/access), review limitations,
claims (statement, kind, evidence source@location relation), metrics, hypotheses (all versions and
statuses, incl. rejected/refuted), validations, transfers, counterexamples. Records from the other
layer are excluded (layer from the ID namespace). The pack is a convenience index: the ledgers stay
canonical, and writers cite record IDs, never the pack.
Usage: python3 tools/build_company_pack.py [CID ...]
"""
from pathlib import Path
import json, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, KINDS, read_jsonl, load_json, layer_of_id

led = {k: read_jsonl(ROOT / p)[0] for k, (p, _) in KINDS.items()}
comps = [c['id'] for c in load_json('config/companies.json')]
src = {s['id']: s for s in led['sources']}


def cell(x, n=400):
    return str(x if x is not None else '').replace('|', '／').replace('\n', ' ')[:n]


def ev(e):
    if not isinstance(e, dict):
        return cell(e, 80)
    return f'{e.get("source_id")}@{cell(e.get("location"), 60)}({e.get("relation")})'


def build(cid, layer):
    L = [f'# 証拠パック｜{cid}｜{layer}（正本台帳からの自動生成・引用は各レコードIDで行う）', '']
    ident = json.loads((ROOT / f'companies/{cid}/identity.json').read_text(encoding='utf-8'))
    L += ['## 法人同定', '', '```json', json.dumps({k: ident.get(k) for k in ('status', 'legal_name', 'legal_name_en', 'corporate_number', 'securities_code', 'listed', 'established', 'headquarters', 'boundaries', 'consolidation_notes', 'single_source_fields', 'verification_issues', 'source_ids')}, ensure_ascii=False, indent=1), '```', '']
    claims = [c for c in led['claims'] if c['company_id'] == cid and c['layer'] == layer]
    hyps = [h for h in led['hypotheses'] if cid in (h.get('company_ids') or []) and h['layer'] == layer]
    hid = {h['id'] for h in hyps}
    vals = [v for v in led['validations'] if v['hypothesis_id'] in hid or cid in json.dumps(v.get('data_refs', []))]
    vals = [v for v in vals if layer_of_id(v['id']) == layer]
    xs = [x for x in led['transfers'] if layer_of_id(x['id']) == layer and (cid in (x.get('origin'), x.get('destination')) or x['hypothesis_id'] in hid)]
    ks = [k for k in led['counterexamples'] if layer_of_id(k['id']) == layer and (cid in (k.get('affected_companies') or []) or k.get('hypothesis_id') in hid or k.get('found_in') == cid)]
    mets = [m for m in led['metrics'] if m['company_id'] == cid and layer_of_id(m['id']) in (layer, 'shared')]
    sids = {e['source_id'] for c in claims for e in c['evidence'] if isinstance(e, dict)} | {m['source_id'] for m in mets}
    sids |= {s['id'] for s in led['sources'] if cid in (s.get('company_ids') or []) and layer_of_id(s['id']) in (layer, 'shared')}
    ss = sorted((src[s] for s in sids if s in src), key=lambda s: s['id'])
    L += [f'## 資料（{len(ss)}）', '', '| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |', '|---|---|---|---|---|---|---|---|---|']
    for s in ss:
        L.append(f'| {s["id"]} | {s.get("kind")} | {cell(s.get("publisher"), 40)} | {s.get("published_at")} | {cell(s.get("period"), 40)} | {s.get("access_status")} | {s.get("duplicate_of") or ""} | {cell(s.get("title"), 80)} | {cell(s.get("locator"), 120)} |')
    revs = [r for r in led['reviews'] if r['source_id'] in sids]
    L += ['', f'## 査読記録の範囲と限界（{len(revs)}）', '', '| ID | 資料 | 範囲 | 限界 |', '|---|---|---|---|']
    for r in revs:
        L.append(f'| {r["id"]} | {r["source_id"]} | {r.get("coverage")} | {cell(r.get("limitations"), 200)} |')
    L += ['', f'## 主張（{len(claims)}）', '', '| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |', '|---|---|---|---|---|---|---|']
    for c in claims:
        L.append(f'| {c["id"]} | {c.get("kind")} | {cell(c.get("period"), 30)} | {",".join(c.get("tags") or [])} | {cell(c["statement"], 300)} | {"; ".join(ev(e) for e in c["evidence"])} | {cell(c.get("limitations"), 120)} |')
    L += ['', f'## 数値（{len(mets)}）', '', '| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |', '|---|---|---|---|---|---|---|---|']
    for m in mets:
        L.append(f'| {m["id"]} | {m["metric"]} | {cell(m.get("period"), 40)} | {m.get("value")} | {m.get("unit")} | {cell(m.get("scope"), 30)} | {m.get("source_id")}@{cell(m.get("location"), 50)} | {cell(m.get("basis"), 80)} |')
    L += ['', f'## 仮説（全版・全状態 {len(hyps)}）', '']
    for h in hyps:
        L.append(f'- **{h["id"]}** v{h.get("version")} 状態={h["status"]} 置換元={h.get("supersedes") or "-"} 作成={h.get("provenance_task")} 企業={",".join(h.get("company_ids") or [])}')
        L.append(f'  - 主張：{cell(h["statement"], 600)}')
        L.append(f'  - 予測：{cell("; ".join(map(str, h.get("predictions") or [])), 500)} ／ 反証条件：{cell(h.get("falsifier"), 300)}')
        if h.get('change_reason'):
            L.append(f'  - 改訂理由：{cell(h.get("change_reason"), 300)}')
    L += ['', f'## 検証（{len(vals)}）', '', '| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |', '|---|---|---|---|---|---|---|---|---|']
    for v in vals:
        L.append(f'| {v["id"]} | {v["hypothesis_id"]} | {v.get("verdict")} | {v.get("is_out_of_sample")} | {cell(v.get("data_period"), 30)} | {cell(v.get("independent_reviewer"), 40)} | {cell(v.get("method"), 150)} | {cell(v.get("result"), 300)} | {",".join(v.get("counterexample_ids") or [])} |')
    L += ['', f'## 転用（{len(xs)}）', '', '| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |', '|---|---|---|---|---|---|---|']
    for x in xs:
        L.append(f'| {x["id"]} | {x["hypothesis_id"]} | {x.get("origin")} | {x.get("destination")} | {x.get("status")} | {",".join(x.get("validation_ids") or [])} | {cell(x.get("notes"), 200)} |')
    L += ['', f'## 反例（{len(ks)}）', '', '| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |', '|---|---|---|---|---|---|---|']
    for k in ks:
        L.append(f'| {k["id"]} | {k.get("hypothesis_id")} | {k.get("found_in")} | {",".join(k.get("affected_companies") or [])} | {k.get("status")} | {",".join(k.get("return_tasks") or [])} | {cell(k.get("description"), 300)} |')
    corr_p = ROOT / 'control/record_corrections.json'
    if corr_p.is_file():
        mine = {r['id'] for r in claims} | {r['id'] for r in mets} | {s['id'] for s in ss}
        corr = [c for c in json.loads(corr_p.read_text(encoding='utf-8')) if set(c['ids']) & mine]
        if corr:
            L += ['', f'## 記録訂正（{len(corr)}、shared/record_corrections.md）', '', '| 誤りのある記録 | 問題 | 訂正記録 |', '|---|---|---|']
            for c in corr:
                L.append(f'| {",".join(c["ids"])} | {cell(c["problem"], 300)} | {",".join(c["correct_ids"]) or "—"} |')
    out = ROOT / f'shared/packs/{cid}_{layer}.md'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text('\n'.join(L) + '\n', encoding='utf-8')
    return len(ss), len(claims), len(mets), len(hyps), len(vals), len(ks), out.stat().st_size


if __name__ == '__main__':
    for cid in (sys.argv[1:] or comps):
        for layer in ('general', 'equipment'):
            print(cid, layer, build(cid, layer))
