"""Reconcile independent identity determinations into companies/<ID>/identity.json.

Inputs: companies/<ID>/identity_candidates/<ID>-general-W1.json (role=proposal) and
        companies/<ID>/identity_candidates/<ID>-equipment-W1.json (role=independent_check),
        plus any later candidates (e.g. coordinator corrections <ID>-identity-fix*.json).
Rule: status=verified only if the proposal has legal_name and source_ids, and an independent check
agrees on legal_name and on corporate_number / securities_code wherever both sides state them.
Otherwise status=disputed (conflict) or unverified (insufficient). companies.json mirrors status.
Usage: python3 tools/reconcile_identity.py [--write]
"""
from pathlib import Path
import json, re, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, load_json, read_jsonl, KINDS


def norm_name(s):
    if not s:
        return ''
    s = re.sub(r'[\s　]', '', str(s))
    # drop annotations such as （英訳名 ...） / (通称 ...) appended by workers
    s = re.sub(r'[（(][^）)]*[）)]', '', s)
    s = re.split(r'[。、，,；;]', s)[0]  # drop trailing explanatory sentences
    s = s.replace('株式会社', '').replace('(株)', '').replace('（株）', '')
    return s


def norm_num(s):
    # first contiguous digit run (workers sometimes append notes containing other IDs)
    if not s:
        return ''
    m = re.search(r'\d{4,13}', str(s))
    return m.group(0) if m else ''


def reconcile(cid, sources):
    d = ROOT / f'companies/{cid}/identity_candidates'
    cands = {p.stem: json.loads(p.read_text(encoding='utf-8')) for p in sorted(d.glob('*.json'))} if d.is_dir() else {}
    fixes = {k: v for k, v in cands.items() if 'identity-fix' in k}
    prop = fixes[sorted(fixes)[-1]] if fixes else cands.get(f'{cid}-general-W1')
    check = cands.get(f'{cid}-equipment-W1')
    cur = json.loads((ROOT / f'companies/{cid}/identity.json').read_text(encoding='utf-8'))
    out = dict(cur)
    issues, compared = [], []
    if not prop:
        out['status'] = 'unverified'
        return out, ['no proposal']
    for k in ('legal_name', 'legal_name_en', 'corporate_number', 'securities_code', 'listed', 'listing_markets', 'established',
              'headquarters', 'parent_or_major_shareholders', 'predecessor_entities', 'boundaries', 'consolidation_notes'):
        if prop.get(k) not in (None, '', []):
            out[k] = prop[k]
    single = []
    if check:
        for k in ('legal_name_en', 'corporate_number', 'securities_code', 'established', 'headquarters'):
            if prop.get(k) in (None, '', []) and check.get(k) not in (None, '', []):
                out[k] = check[k]
                single.append(k)
    # gap-fill supplements (role=supplement, e.g. <ID>-<layer>-W1B) fill fields still missing
    for k2, v2 in sorted(cands.items()):
        if v2.get('role') == 'supplement':
            for k in ('legal_name_en', 'corporate_number', 'securities_code', 'established', 'headquarters'):
                if out.get(k) in (None, '', []) and v2.get(k) not in (None, '', []):
                    out[k] = v2[k]
                    single.append(f'{k} ({k2})')
            if norm_name(v2.get('legal_name')) and norm_name(v2.get('legal_name')) != norm_name(prop.get('legal_name')):
                issues.append(f'legal_name differs (supplement {k2}): {prop.get("legal_name")} / {v2.get("legal_name")}')
            for k in ('corporate_number', 'securities_code'):
                a, b = norm_num(prop.get(k)) or norm_num((check or {}).get(k)), norm_num(v2.get(k))
                if a and b and a != b:
                    issues.append(f'{k} differs (supplement {k2}): {a} / {b}')
    out['single_source_fields'] = single  # stated by only one task; not cross-checked
    srcs = [s for s in (prop.get('source_ids') or []) if s in sources]
    missing = [s for s in (prop.get('source_ids') or []) if s not in sources]
    if missing:
        issues.append(f'unresolved source_ids {missing}')
    if check:
        srcs += [s for s in (check.get('source_ids') or []) if s in sources and s not in srcs]
    for k2, v2 in sorted(cands.items()):
        if v2.get('role') == 'supplement':
            srcs += [x for x in (v2.get('source_ids') or []) if x in sources and x not in srcs]
    out['source_ids'] = srcs
    if not prop.get('legal_name') or not srcs:
        issues.append('proposal lacks legal_name or resolvable sources')
    if not check:
        issues.append('no independent check')
    else:
        if norm_name(prop.get('legal_name')) != norm_name(check.get('legal_name')):
            issues.append(f'legal_name differs: {prop.get("legal_name")} / {check.get("legal_name")}')
        compared.append('legal_name')
        for k in ('corporate_number', 'securities_code'):
            a, b = norm_num(prop.get(k)), norm_num(check.get(k))
            if a and b:
                compared.append(k)
                if a != b:
                    issues.append(f'{k} differs: {a} / {b}')
        if prop.get('listed') is not None and check.get('listed') is not None:
            compared.append('listed')
            if bool(prop['listed']) != bool(check['listed']):
                issues.append('listed differs')
    conflict = any('differs' in i for i in issues)
    out['status'] = 'disputed' if conflict else ('verified' if not issues else 'unverified')
    out['verification'] = [{'task_id': k, 'role': v.get('role'), 'result': 'agree' if not conflict else 'see issues'} for k, v in cands.items()]
    out['verification_compared_fields'] = compared
    out['verification_issues'] = issues
    return out, issues


def main():
    write = '--write' in sys.argv
    sources = {r['id'] for r in read_jsonl(ROOT / KINDS['sources'][0])[0]}
    comps = load_json('config/companies.json')
    for c in comps:
        out, issues = reconcile(c['id'], sources)
        corr_p = ROOT / f'companies/{c["id"]}/identity_corrections.json'
        if corr_p.is_file():
            # coordinator-maintained, evidence-backed corrections found after reconciliation (each needs a claim/source ID)
            for corr in json.loads(corr_p.read_text(encoding='utf-8')):
                if not corr.get('evidence_ids') or any(x not in sources and not x.startswith('C-') for x in corr['evidence_ids']):
                    issues.append(f'correction without resolvable evidence: {corr}')
                    continue
                if corr.get('field') == 'boundaries':
                    for b in out.get('boundaries') or []:
                        if b.get('entity') == corr['entity']:
                            b.update(corr['set'])
                            b['corrected_by'] = corr['evidence_ids']
                else:
                    out[corr['field']] = corr['set']
                out.setdefault('corrections', []).append(corr)
        print(f'{c["id"]:18s} {out["status"]:10s} {out.get("legal_name")} {out.get("corporate_number")} {issues}')
        if write:
            (ROOT / f'companies/{c["id"]}/identity.json').write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
            c['identity_status'] = out['status']
    if write:
        (ROOT / 'config/companies.json').write_text(json.dumps(comps, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
