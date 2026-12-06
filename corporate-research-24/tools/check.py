"""Mechanical integrity check for the research repository.

  python3 tools/check.py --mode scaffold   structure, ledgers, references, vocabularies, freeze hashes
  python3 tools/check.py --mode final      + completion gates (identity, snapshots, validations, reports)

A passing check does NOT certify research quality; substantive review is recorded in audit/.
"""
from pathlib import Path
import argparse, csv, json, re, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import common
from common import KINDS, ID_RE, TEXT_ID_RE, VOCAB, WEIGHT_KEYS, SECRET_RE, SECRET_QUERY_RE, sha256_file, type_errors, normalize_locator

ROOT = common.ROOT
PER_LAYER_STAGES = ('snapshot', 'hypotheses', 'validation', 'model')
MIN_REPORT_IDS = {'individual': 15, 'ALL': 30}


def csvrows(p):
    with (ROOT / p).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def records(path, keys, errors, kind=None):
    result = []
    p = ROOT / path
    if not p.exists():
        return result
    for n, line in enumerate(p.read_text(encoding='utf-8').splitlines(), 1):
        if not line.strip():
            continue
        try:
            r = json.loads(line)
        except ValueError:
            errors.append(f'{path}:{n} invalid JSON')
            continue
        if not isinstance(r, dict) or any(k not in r for k in keys):
            errors.append(f'{path}:{n} missing fields')
            continue
        te = type_errors(kind, r) if kind else []
        if te:
            errors.extend(f'{path}:{n} {e}' for e in te)
            continue
        result.append(r)
    return result


def check_tasks(tasks, ids, areas, errors):
    taskids = [r['task_id'] for r in tasks]
    if len(set(taskids)) != len(taskids):
        errors.append('duplicate task ids')
    taskids = set(taskids)
    for r in tasks:
        if r['status'] not in VOCAB['task_status']:
            errors.append(f'bad task status {r["task_id"]}={r["status"]!r}')
        if not (ROOT / r['artifact']).is_file():
            errors.append('missing artifact ' + r['artifact'])
        for dep in filter(None, r['dependency'].split(';')):
            if dep not in taskids:
                errors.append('missing dependency ' + r['task_id'] + ' -> ' + dep)
    deps = {r['task_id']: set(filter(None, r['dependency'].split(';'))) for r in tasks}
    pending = set(deps)
    while pending:
        ready = {t for t in pending if not (deps[t] & pending)}
        if not ready:
            errors.append('dependency cycle')
            break
        pending -= ready
    for i in ids:
        if f'{i}-ID' not in taskids:
            errors.append(f'missing identity task {i}')
        for layer, entries in areas.items():
            for a in entries:
                if f'{i}-{layer}-{a["id"]}' not in taskids:
                    errors.append(f'missing area {i}/{layer}/{a["id"]}')
            for s in PER_LAYER_STAGES + ('report',):
                if f'{i}-{layer}-{s}' not in taskids:
                    errors.append(f'missing stage task {i}-{layer}-{s}')


def inspect(mode='scaffold'):
    errors, warnings = [], []
    companies = json.loads((ROOT / 'config/companies.json').read_text(encoding='utf-8'))
    ids = {x['id'] for x in companies}
    if len(companies) != 24 or len(ids) != 24:
        errors.append('company count/duplicate')
    areas = json.loads((ROOT / 'config/areas.json').read_text(encoding='utf-8'))
    tasks = csvrows('registry/tasks.csv')
    reports = csvrows('registry/reports.csv')
    check_tasks(tasks, ids, areas, errors)
    expected = {(l, i) for l in ('general', 'equipment') for i in ids | {'ALL'}}
    if len(reports) != 50 or {(r['layer'], r['company_id']) for r in reports} != expected:
        errors.append('report coverage/count')
    if len({r['path'] for r in reports}) != 50:
        errors.append('duplicate report paths')
    order = {c['id']: n for n, c in enumerate(companies, 1)}
    order['ALL'] = 25
    taskmap = {t['task_id']: t for t in tasks}
    for r in reports:
        if r['status'] not in VOCAB['task_status']:
            errors.append(f'bad report status {r["report_id"]}={r["status"]!r}')
        if r['company_id'] in order:
            want = f'reports/{r["layer"]}/{order[r["company_id"]]:02d}_{r["company_id"]}.md'
            if r['path'] != want or r['report_id'] != f'{r["layer"]}-{r["company_id"]}':
                errors.append(f'report row inconsistent {r["report_id"]} {r["path"]} (expected {want})')
        t = taskmap.get(f'{r["company_id"]}-{r["layer"]}-report')
        if not t or t['artifact'] != r['path']:
            errors.append(f'report task/path mismatch {r["report_id"]}')
        elif mode == 'final' and t['status'] != r['status']:
            errors.append(f'report status differs from task {r["report_id"]}')

    # identity: identity.json is the source of truth; companies.json mirrors status
    for c in companies:
        ident = ROOT / f'companies/{c["id"]}/identity.json'
        if not ident.is_file():
            errors.append('missing identity ' + c['id'])
            continue
        st = json.loads(ident.read_text(encoding='utf-8')).get('status')
        if c.get('identity_status') != st:
            errors.append(f'identity status mismatch {c["id"]}: companies.json={c.get("identity_status")} identity.json={st}')
        if mode == 'final' and st != 'verified':
            errors.append('unverified identity ' + c['id'])

    contract = json.loads((ROOT / 'config/record_contracts.json').read_text(encoding='utf-8'))
    missing_kinds = set(KINDS) - set(contract)
    if missing_kinds:
        errors.append(f'record_contracts missing kinds {sorted(missing_kinds)}')
    data = {k: records(KINDS[k][0], contract.get(k, ['id']), errors, k) for k in KINDS}
    allids = [r['id'] for rows in data.values() for r in rows]
    if len(set(allids)) != len(allids):
        errors.append('duplicate record IDs')
    allidset = set(allids)
    for k, rows in data.items():
        for r in rows:
            m = ID_RE.match(str(r['id']))
            if not m or m.group(1) != KINDS[k][1]:
                errors.append(f'bad id format {k}:{r["id"]}')
    sourceids = {r['id'] for r in data['sources']}
    claimids = {r['id'] for r in data['claims']}
    hids = {r['id'] for r in data['hypotheses']}
    vids = {r['id'] for r in data['validations']}
    for r in data['sources']:
        if r['access_status'] not in VOCAB['access_status']:
            errors.append(f'bad access_status {r["id"]}')
        if not isinstance(r['company_ids'], list) or any(x not in ids | {'ALL'} for x in r['company_ids']):
            errors.append(f'bad company_ids {r["id"]}')
        if r.get('duplicate_of') and r['duplicate_of'] not in sourceids:
            errors.append(f'duplicate_of unresolved {r["id"]}')
    seen_loc = {}
    for r in data['sources']:
        key = normalize_locator(r['locator'])
        if SECRET_QUERY_RE.search(r['locator']):
            errors.append(f'locator contains credential-like query parameter {r["id"]}')
        if r.get('storage_permission') not in VOCAB['storage_permission']:
            errors.append(f'bad storage_permission {r["id"]}')
        if r.get('duplicate_of'):
            continue
        if key in seen_loc:
            errors.append(f'same original registered twice without duplicate_of: {seen_loc[key]} / {r["id"]}')
        seen_loc[key] = r['id']
    for r in data['reviews'] + data['metrics']:
        if r['source_id'] not in sourceids:
            errors.append('orphan source ' + r['id'])
    for r in data['reviews']:
        if r['coverage'] not in VOCAB['review_coverage']:
            errors.append(f'bad coverage {r["id"]}')
    for r in data['claims']:
        if r['company_id'] not in ids | {'ALL'} or r['layer'] not in VOCAB['layer'] or r['kind'] not in VOCAB['claim_kind']:
            errors.append(f'bad claim fields {r["id"]}')
        if not isinstance(r['evidence'], list) or not r['evidence']:
            errors.append('missing evidence ' + r['id'])
            continue
        for e in r['evidence']:
            if not isinstance(e, dict) or e.get('source_id') not in sourceids or not e.get('location'):
                errors.append('invalid evidence ' + r['id'])
                continue
            if e.get('relation', 'support') not in VOCAB['relation']:
                errors.append(f'bad relation {r["id"]}')
            w = e.get('weights') or {}
            if not isinstance(w, dict) or any(k not in WEIGHT_KEYS or v not in (None, 0, 1, 2, 3) for k, v in w.items()):
                errors.append(f'bad weights {r["id"]}')
    for r in data['hypotheses']:
        if not isinstance(r['claim_ids'], list) or not r['claim_ids'] or any(x not in claimids for x in r['claim_ids']):
            errors.append('invalid hypothesis evidence ' + r['id'])
        if r['status'] not in VOCAB['hypothesis_status']:
            errors.append(f'bad hypothesis status {r["id"]}')
    hmap = {h['id']: h for h in data['hypotheses']}
    superseded = set()
    successors = {}
    for r in data['hypotheses']:
        if r.get('supersedes'):
            if r['supersedes'] not in hids:
                errors.append(f'supersedes unresolved {r["id"]}')
            superseded.add(r['supersedes'])
            successors.setdefault(r['supersedes'], set()).add(r['id'])
    for r in data['validations'] + data['transfers']:
        if r['hypothesis_id'] not in hids:
            errors.append('orphan hypothesis ' + r['id'])
    for r in data['validations']:
        if not r.get('independent_reviewer'):
            errors.append(f'validation without independent reviewer {r["id"]}')
        h = hmap.get(r['hypothesis_id'])
        if h and h.get('provenance_task') and h.get('provenance_task') == r.get('provenance_task'):
            errors.append(f'validation produced by the hypothesis author task {r["id"]}')
    for r in data['transfers']:
        if not isinstance(r['validation_ids'], list):
            errors.append(f'validation_ids not a list {r["id"]}')
        elif any(x not in vids for x in r['validation_ids']):
            errors.append('orphan validation ' + r['id'])
        if r['status'] not in VOCAB['transfer_status']:
            errors.append(f'bad transfer status {r["id"]}')
    for r in data['counterexamples']:
        if r.get('hypothesis_id') and r['hypothesis_id'] not in hids:
            errors.append('orphan counterexample ' + r['id'])
        if r['status'] not in VOCAB['counterexample_status']:
            errors.append(f'bad counterexample status {r["id"]}')
        if mode == 'final' and r['status'] == 'open':
            errors.append(f'counterexample not returned to origin {r["id"]}')
        if r['status'] in ('revalidated', 'resolved'):
            # independence (plan §5g/§5i, AUD-FIN-GEN-01): a revalidated K needs a V record from a task other than the
            # raiser, outside the raiser's integration lineage (ALL-<layer>-W7 -> ALL-<layer>-W7FIX*)
            kp = str(r.get('provenance_task') or '')
            indep = [v for v in data['validations'] if r['id'] in (v.get('counterexample_ids') or [])
                     and str(v.get('provenance_task') or '') != kp
                     and not (kp.startswith('ALL-') and str(v.get('provenance_task') or '').startswith(kp))]
            if not indep:
                errors.append(f'counterexample {r["status"]} without an independent V record {r["id"]}')

    # frozen snapshots must be immutable
    fl = ROOT / 'control/freeze_log.csv'
    frozen = set()
    if fl.exists():
        for r in csvrows('control/freeze_log.csv'):
            p = ROOT / r['path']
            if not p.is_file() or sha256_file(p) != r['sha256']:
                errors.append(f'frozen snapshot modified/missing {r["path"]}')
            frozen.add(tuple(r['path'].split('/')[1:3]))

    for r in data['transfers']:
        dest = r.get('destination')
        layer = (hmap.get(r['hypothesis_id']) or {}).get('layer')
        if dest in ids and layer in ('general', 'equipment') and (dest, layer) not in frozen:
            errors.append(f'transfer to {dest}/{layer} before its independent snapshot was frozen {r["id"]}')
    sections = json.loads((ROOT / 'config/report_sections.json').read_text(encoding='utf-8'))['sections']
    issues = csvrows('audit/issues.csv')
    for r in issues:
        if r['severity'].lower() not in VOCAB['issue_severity'] or r['status'] not in VOCAB['issue_status']:
            errors.append(f'bad audit issue vocabulary {r["id"]}')
    for d in ('evidence', 'control', 'reports', 'shared', 'audit', 'companies'):
        for p in (ROOT / d).rglob('*'):
            if p.is_file() and p.suffix in ('.md', '.jsonl', '.json', '.csv', '.txt', '.py') and p.stat().st_size < 5_000_000:
                if SECRET_RE.search(p.read_text(encoding='utf-8', errors='ignore')):
                    errors.append(f'secret-like string in {p.relative_to(ROOT)}')
    for r in reports:
        path = ROOT / r['path']
        if not path.is_file():
            errors.append('missing report ' + r['path'])
            continue
        text = path.read_text(encoding='utf-8')
        cited = set(TEXT_ID_RE.findall(text))
        unresolved = sorted(x for x in cited if x not in allidset)
        if unresolved and r['status'] in ('reviewed', 'verified', 'done'):
            errors.append(f'unresolved IDs in {r["report_id"]}: {unresolved[:10]}')
        if mode == 'final':
            if r['status'] != 'done' or not r['reviewer']:
                errors.append('unfinished/unreviewed ' + r['report_id'])
            if '状態：未開始' in text:
                errors.append('placeholder ' + r['report_id'])
            need = MIN_REPORT_IDS['ALL' if r['company_id'] == 'ALL' else 'individual']
            if len(cited & allidset) < need:
                errors.append(f'too few resolvable evidence IDs in {r["report_id"]} ({len(cited & allidset)}<{need})')
            refs = [x.strip() for x in r['evidence_ids'].split(';') if x.strip()]
            if not refs or any(x not in allidset for x in refs):
                errors.append('missing/unresolved report evidence ' + r['report_id'])
            if any(x[0] not in 'SCM' for x in refs) or not set(refs) <= cited:
                errors.append(f'evidence_ids must be S/C/M IDs cited in the report body {r["report_id"]}')
            key = f'{r["layer"]}_{"ALL" if r["company_id"] == "ALL" else "individual"}'
            body = {}
            cur = None
            for line in text.splitlines():
                if line.startswith('## '):
                    cur = line[3:].strip()
                    body[cur] = ''
                elif cur is not None:
                    body[cur] += line.strip()
            for h in sections[key]:
                if h not in body:
                    errors.append(f'missing heading {r["report_id"]}: {h}')
                elif len(body[h]) < 40:
                    errors.append(f'empty section {r["report_id"]}: {h}')
            if r.get('author') and r['reviewer'] and r['author'] == r['reviewer']:
                errors.append(f'self-review {r["report_id"]}')
            # citing a superseded version is allowed only together with a successor (honest history);
            # citing it alone means the report relies on a stale hypothesis version
            # the machine-generated source table (AUTO-SOURCES) quotes ledger records verbatim; it is not the report's
            # reliance on a hypothesis version, so only the body (and its inserted check blocks) is tested here
            body_cited = set(TEXT_ID_RE.findall(text.split('<!-- AUTO-SOURCES-START -->')[0]))
            stale = sorted(x for x in body_cited if x in superseded and not (successors.get(x, set()) & cited))
            if stale:
                errors.append(f'report cites superseded hypotheses {r["report_id"]}: {stale[:5]}')
    if mode == 'final':
        for cid in ids:
            for layer in ('general', 'equipment'):
                if not any(r['company_id'] == cid and r['layer'] == layer for r in data['claims']):
                    errors.append('no claims for ' + cid + '/' + layer)
                if (cid, layer) not in frozen:
                    errors.append(f'no frozen independent snapshot {cid}/{layer}')
                hs = [h for h in data['hypotheses'] if cid in (h.get('company_ids') or []) and h['layer'] == layer]
                if not hs:
                    errors.append(f'no hypotheses {cid}/{layer}')
                elif not any(v['hypothesis_id'] in {h['id'] for h in hs} for v in data['validations']):
                    errors.append(f'no validations {cid}/{layer}')
        for r in tasks:
            if r['status'] != 'done':
                errors.append('unfinished task ' + r['task_id'])
        for c in companies:
            ident = json.loads((ROOT / f'companies/{c["id"]}/identity.json').read_text(encoding='utf-8'))
            if not ident.get('legal_name') or not ident.get('boundaries') or not ident.get('source_ids') \
                    or any(x not in sourceids for x in ident.get('source_ids') or []):
                errors.append(f'identity incomplete {c["id"]}')
            for layer in ('general', 'equipment'):
                for p in (ROOT / f'companies/{c["id"]}/{layer}/areas').glob('*.md'):
                    if '状態：未開始' in p.read_text(encoding='utf-8'):
                        errors.append(f'placeholder area note {p.relative_to(ROOT)}')
        merged = {x.get('task_id') for x in common.read_jsonl(ROOT / 'control/merge_log.jsonl')[0]}
        for p in (ROOT / 'control/inbox').iterdir():
            if p.is_dir() and p.name not in merged:
                errors.append(f'unmerged inbox {p.name}')
        for r in issues:
            if r['severity'].lower() in ('critical', 'major') and r['status'] != 'resolved':
                errors.append('open major audit ' + r['id'])
        for kind in ('sources', 'reviews', 'claims', 'hypotheses', 'validations'):
            if not data[kind]:
                errors.append('empty final ledger ' + kind)
    # traceability: accessed, non-duplicate sources should have at least one review record (docs/01)
    reviewed = {r.get('source_id') for r in data['reviews']}
    unreviewed = [s['id'] for s in data['sources'] if s['id'] not in reviewed and not s.get('duplicate_of')
                  and not s['id'].startswith('S-CORE-') and s.get('access_status') in ('full', 'partial')]
    if unreviewed:
        warnings.append(f'{len(unreviewed)} accessed sources lack a review record: {unreviewed[:30]}')
    return {'mode': mode, 'companies': len(companies), 'tasks': len(tasks), 'reports': len(reports),
            'record_counts': {k: len(v) for k, v in data.items()}, 'errors': errors, 'warnings': warnings}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--mode', choices=['scaffold', 'final'], default='scaffold')
    p.add_argument('--max-errors', type=int, default=200)
    a = p.parse_args()
    r = inspect(a.mode)
    shown = dict(r)
    if len(r['errors']) > a.max_errors:
        shown['errors'] = r['errors'][:a.max_errors] + [f'... {len(r["errors"]) - a.max_errors} more']
    shown['error_count'] = len(r['errors'])
    print(json.dumps(shown, ensure_ascii=False, indent=2))
    return 1 if r['errors'] else 0


if __name__ == '__main__':
    sys.exit(main())
