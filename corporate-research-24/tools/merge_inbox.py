"""Merge worker output from control/inbox/<task_id>/ into the canonical ledgers.

Only the coordinator runs this. Workers never edit evidence/, shared/*.jsonl, registry/ or
reports directly. The merge is all-or-nothing per task: if any validation error is found,
nothing is written and the errors are printed.

Inbox layout (see docs/04_parallel_and_quality.md):
  manifest.json                      required
  sources.jsonl ... counterexamples.jsonl   optional, one per record kind (tools/common.KINDS)
  areas/<area_id>.md                 optional area notes (company/layer from manifest)
  independent_snapshot.md            optional; frozen with sha256 in control/freeze_log.csv
  identity.json                      optional identity proposal -> companies/<ID>/identity_candidates/
  issues.csv                         optional audit issues appended to audit/issues.csv
  outputs: [{"src": rel, "dest": rel, "replace": bool}]  files/dirs copied to allowed destinations

Usage: python3 tools/merge_inbox.py <task_id> [<task_id> ...] [--dry-run] [--all]
"""
from pathlib import Path
import argparse, csv, datetime, json, shutil, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (ROOT, KINDS, ID_RE, VOCAB, WEIGHT_KEYS, load_json, read_jsonl, append_jsonl,
                    sha256_file, normalize_locator, csvrows, write_csv, type_errors, SECRET_QUERY_RE)

ALLOWED_DEST = ('reports/', 'companies/', 'shared/industry/', 'shared/models/', 'shared/counterexamples/',
                'shared/dependencies/', 'audit/reviews/', 'audit/findings/', 'evidence/model_runs/')
PLACEHOLDER_MARKERS = ('状態：未開始',)
TASK_FIELDS = ['task_id', 'company_id', 'layer', 'area', 'status', 'dependency', 'artifact', 'notes']
ISSUE_FIELDS = ['id', 'severity', 'target', 'evidence', 'finding', 'owner', 'status', 'resolution', 'recheck']

# tolerant normalisation of frequent synonyms produced by workers
SYN = {
    'access_status': {'partial_text': 'partial', 'fulltext': 'full', 'full_text': 'full', 'metadata': 'metadata_only',
                      'unavailable': 'not_retrieved', 'blocked': 'not_retrieved', 'failed': 'not_retrieved',
                      'not_accessible': 'not_retrieved', 'abstract_only': 'partial', 'excerpt': 'partial'},
    'coverage': {'fulltext': 'full', 'full_text': 'full', 'partial_text': 'partial', 'section': 'partial',
                 'sections': 'partial', 'metadata_only': 'metadata', 'abstract': 'excerpt', 'snippet': 'excerpt'},
    'kind_claim': {'observation': 'fact', 'facts': 'fact', 'analysis': 'inference', 'hypothesis': 'inference',
                   'interpretive': 'interpretation', 'estimation': 'estimate'},
    'relation': {'supports': 'support', 'contradicts': 'contradict', 'refute': 'contradict', 'refutes': 'contradict',
                 'background': 'context', 'neutral': 'context'},
}


def now():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()


def is_placeholder(p):
    if not p.exists():
        return True
    t = p.read_text(encoding='utf-8', errors='ignore')
    return any(m in t for m in PLACEHOLDER_MARKERS) or not t.strip()


def normalise(kind, r):
    if kind == 'sources' and isinstance(r.get('access_status'), str):
        v = r['access_status'].strip().lower()
        r['access_status'] = SYN['access_status'].get(v, v)
    if kind == 'reviews' and isinstance(r.get('coverage'), str):
        v = r['coverage'].strip().lower()
        r['coverage'] = SYN['coverage'].get(v, v)
    if kind == 'claims':
        if isinstance(r.get('kind'), str):
            v = r['kind'].strip().lower()
            r['kind'] = SYN['kind_claim'].get(v, v)
        if isinstance(r.get('evidence'), list):
            for e in r['evidence']:
                if isinstance(e, dict) and isinstance(e.get('relation'), str):
                    v = e['relation'].strip().lower()
                    e['relation'] = SYN['relation'].get(v, v)
    if kind in ('sources',) and isinstance(r.get('company_ids'), str):
        r['company_ids'] = [x.strip() for x in r['company_ids'].replace(';', ',').split(',') if x.strip()]
    if kind == 'hypotheses':
        for k in ('company_ids', 'claim_ids'):
            if isinstance(r.get(k), str):
                r[k] = [x.strip() for x in r[k].replace(';', ',').split(',') if x.strip()]
    if kind == 'transfers' and isinstance(r.get('validation_ids'), str):
        r['validation_ids'] = [x.strip() for x in r['validation_ids'].replace(';', ',').split(',') if x.strip()]
    return r


def validate_record(kind, r, contract, namespaces, company_ids, errors):
    te = type_errors(kind, r)
    if te:
        errors.extend(te)
        return
    rid = r.get('id')
    missing = [k for k in contract[kind] if k not in r]
    if missing:
        errors.append(f'{kind}:{rid} missing {missing}')
    m = ID_RE.match(rid or '')
    if not m or m.group(1) != KINDS[kind][1]:
        errors.append(f'{kind}:{rid} bad id format (expected {KINDS[kind][1]}-<NAMESPACE>-<nnn>)')
    elif m.group(2) not in namespaces:
        errors.append(f'{kind}:{rid} namespace {m.group(2)} not in manifest namespaces {sorted(namespaces)}')
    if kind == 'sources':
        if r.get('access_status') not in VOCAB['access_status']:
            errors.append(f'{rid} access_status {r.get("access_status")!r}')
        if not isinstance(r.get('company_ids'), list) or any(x not in company_ids | {'ALL'} for x in r.get('company_ids') or []):
            errors.append(f'{rid} company_ids invalid {r.get("company_ids")!r}')
        if not r.get('locator'):
            errors.append(f'{rid} empty locator')
        elif SECRET_QUERY_RE.search(r['locator']):
            errors.append(f'{rid} locator carries credential-like query parameter')
        if r.get('storage_permission') not in VOCAB['storage_permission']:
            errors.append(f'{rid} storage_permission {r.get("storage_permission")!r}')
    if kind == 'reviews' and r.get('coverage') not in VOCAB['review_coverage']:
        errors.append(f'{rid} coverage {r.get("coverage")!r}')
    if kind == 'claims':
        if r.get('company_id') not in company_ids | {'ALL'}:
            errors.append(f'{rid} company_id {r.get("company_id")!r}')
        if r.get('layer') not in VOCAB['layer']:
            errors.append(f'{rid} layer {r.get("layer")!r}')
        if r.get('kind') not in VOCAB['claim_kind']:
            errors.append(f'{rid} kind {r.get("kind")!r}')
        ev = r.get('evidence')
        if not isinstance(ev, list) or not ev:
            errors.append(f'{rid} evidence must be non-empty list')
        else:
            for e in ev:
                if not isinstance(e, dict) or not e.get('source_id') or not e.get('location'):
                    errors.append(f'{rid} evidence entry needs source_id and location')
                    continue
                if e.get('relation', 'support') not in VOCAB['relation']:
                    errors.append(f'{rid} relation {e.get("relation")!r}')
                w = e.get('weights')
                if w is not None:
                    if not isinstance(w, dict):
                        errors.append(f'{rid} weights not object')
                    else:
                        for k, v in w.items():
                            if k not in WEIGHT_KEYS or v not in (None, 0, 1, 2, 3):
                                errors.append(f'{rid} weight {k}={v!r}')
    if kind == 'hypotheses':
        if r.get('status') not in VOCAB['hypothesis_status']:
            errors.append(f'{rid} status {r.get("status")!r}')
        if not isinstance(r.get('claim_ids'), list) or not r.get('claim_ids'):
            errors.append(f'{rid} claim_ids must be non-empty list')
        if r.get('layer') not in VOCAB['layer']:
            errors.append(f'{rid} layer {r.get("layer")!r}')
    if kind == 'validations' and r.get('verdict') is not None and r.get('verdict') not in VOCAB['verdict']:
        errors.append(f'{rid} verdict {r.get("verdict")!r}')
    if kind == 'validations' and not r.get('independent_reviewer'):
        errors.append(f'{rid} independent_reviewer empty')
    if kind == 'transfers':
        if r.get('status') not in VOCAB['transfer_status']:
            errors.append(f'{rid} status {r.get("status")!r}')
        if not isinstance(r.get('validation_ids'), list):
            errors.append(f'{rid} validation_ids must be list')
    if kind == 'counterexamples' and r.get('status') not in VOCAB['counterexample_status']:
        errors.append(f'{rid} status {r.get("status")!r}')


def merge(task_id, dry_run=False, contract=None, company_ids=None):
    inbox = ROOT / 'control/inbox' / task_id
    errors, notes = [], []
    if not (inbox / 'manifest.json').is_file():
        return {'task_id': task_id, 'errors': ['manifest.json missing']}
    man = json.loads((inbox / 'manifest.json').read_text(encoding='utf-8'))
    if man.get('task_id') != task_id:
        errors.append(f'manifest task_id {man.get("task_id")!r} != dir {task_id!r}')
    if man.get('complete') is not True:
        errors.append('manifest.complete is not true (worker unfinished or crashed); not merging')
    log, _ = read_jsonl(ROOT / 'control/merge_log.jsonl')
    if any(x.get('task_id') == task_id and x.get('status') == 'merged' for x in log):
        return {'task_id': task_id, 'errors': ['already merged (create a new task_id for a new version)']}
    namespaces = set([man.get('namespace')] + list(man.get('extra_namespaces') or [])) - {None}
    if not namespaces:
        errors.append('manifest namespace missing')

    existing = {k: read_jsonl(ROOT / p)[0] for k, (p, _) in KINDS.items()}
    all_ids = {r.get('id') for rows in existing.values() for r in rows}
    new = {}
    for kind in KINDS:
        recs, errs = read_jsonl(inbox / f'{kind}.jsonl')
        errors += errs
        recs = [normalise(kind, r) for r in recs]
        for r in recs:
            validate_record(kind, r, contract, namespaces, company_ids, errors)
            if r.get('id') in all_ids:
                errors.append(f'duplicate id {r.get("id")}')
            all_ids.add(r.get('id'))
        new[kind] = recs

    # duplicate-original detection for sources
    canon = {}
    for s in existing['sources']:
        key = normalize_locator(s.get('locator'))
        if key and not s.get('duplicate_of'):
            canon.setdefault(key, s['id'])
    for s in new['sources']:
        key = normalize_locator(s.get('locator'))
        if key in canon and not s.get('duplicate_of'):
            s['duplicate_of'] = canon[key]
            notes.append(f'{s["id"]} duplicate_of {canon[key]}')
        elif key:
            canon.setdefault(key, s['id'])

    union = {k: {r.get('id') for r in existing[k] + new[k]} for k in KINDS}
    for r in new['reviews'] + new['metrics']:
        if r.get('source_id') not in union['sources']:
            errors.append(f'{r.get("id")} unknown source_id {r.get("source_id")}')
    for r in new['claims']:
        for e in r.get('evidence') or []:
            if isinstance(e, dict) and e.get('source_id') not in union['sources']:
                errors.append(f'{r.get("id")} unknown evidence source {e.get("source_id")}')
    for r in new['hypotheses']:
        for c in r.get('claim_ids') or []:
            if c not in union['claims']:
                errors.append(f'{r.get("id")} unknown claim {c}')
    for r in new['validations']:
        if r.get('hypothesis_id') not in union['hypotheses']:
            errors.append(f'{r.get("id")} unknown hypothesis {r.get("hypothesis_id")}')
    for r in new['transfers']:
        if r.get('hypothesis_id') not in union['hypotheses']:
            errors.append(f'{r.get("id")} unknown hypothesis {r.get("hypothesis_id")}')
        for v in r.get('validation_ids') or []:
            if v not in union['validations']:
                errors.append(f'{r.get("id")} unknown validation {v}')
    for r in new['counterexamples']:
        if r.get('hypothesis_id') and r.get('hypothesis_id') not in union['hypotheses']:
            errors.append(f'{r.get("id")} unknown hypothesis {r.get("hypothesis_id")}')
        for c in r.get('claim_ids') or []:
            if c not in union['claims']:
                errors.append(f'{r.get("id")} unknown claim {c}')

    # file outputs
    copies = []
    cid, layer = man.get('company_id'), man.get('layer')
    areas_dir = inbox / 'areas'
    if areas_dir.is_dir():
        if cid not in company_ids or layer not in ('general', 'equipment'):
            errors.append('areas/ given but manifest company_id/layer invalid')
        else:
            valid_areas = {a['id'] for a in load_json('config/areas.json')[layer]}
            for f in sorted(areas_dir.glob('*.md')):
                if f.stem not in valid_areas:
                    errors.append(f'unknown area file {f.name}')
                    continue
                dest = ROOT / f'companies/{cid}/{layer}/areas/{f.name}'
                if not is_placeholder(dest):
                    dest = dest.with_name(f'{f.stem}.{task_id}.md')
                copies.append((f, dest, False))
    snap = inbox / 'independent_snapshot.md'
    freeze = None
    if snap.is_file():
        if cid not in company_ids or layer not in ('general', 'equipment'):
            errors.append('snapshot given but manifest company_id/layer invalid')
        else:
            d = ROOT / f'companies/{cid}/{layer}/independent_snapshot'
            v = 1
            while (d / f'snapshot_v{v}.md').exists():
                v += 1
            freeze = (snap, d / f'snapshot_v{v}.md')
            if man.get('read_shared') is not False:
                errors.append('independent snapshot requires manifest read_shared=false (worker must not read shared/, reports/ or other inboxes)')
    ident = inbox / 'identity.json'
    if ident.is_file():
        try:
            json.loads(ident.read_text(encoding='utf-8'))
        except ValueError:
            errors.append('identity.json invalid JSON')
        if cid not in company_ids:
            errors.append('identity.json given but manifest company_id invalid')
        else:
            copies.append((ident, ROOT / f'companies/{cid}/identity_candidates/{task_id}.json', False))
    for o in man.get('outputs') or []:
        src, dest = inbox / o.get('src', ''), o.get('dest', '')
        if not src.exists():
            errors.append(f'output src missing {o.get("src")}')
            continue
        if not dest.startswith(ALLOWED_DEST) or '..' in dest:
            errors.append(f'output dest not allowed {dest}')
            continue
        dp = ROOT / dest
        if dp.exists() and not is_placeholder(dp) and not o.get('replace'):
            errors.append(f'output dest exists and is not a placeholder: {dest} (set replace=true deliberately)')
            continue
        copies.append((src, dp, bool(o.get('replace'))))
    issues = []
    if (inbox / 'issues.csv').is_file():
        with (inbox / 'issues.csv').open(encoding='utf-8', newline='') as f:
            issues = list(csv.DictReader(f))
        have = {r['id'] for r in csvrows('audit/issues.csv')}
        for r in issues:
            if not r.get('id') or r['id'] in have:
                errors.append(f'issue id missing/duplicate {r.get("id")}')
            if (r.get('severity') or '').lower() not in VOCAB['issue_severity']:
                errors.append(f'issue {r.get("id")} severity {r.get("severity")!r}')
            if r.get('status') not in VOCAB['issue_status']:
                errors.append(f'issue {r.get("id")} status {r.get("status")!r}')
            have.add(r.get('id'))
    tasks = csvrows('registry/tasks.csv')
    tids = {t['task_id'] for t in tasks}
    for t in man.get('completes_tasks') or []:
        if t not in tids:
            errors.append(f'completes unknown task {t}')
    st = man.get('task_status_after_merge', 'reviewed')
    if st not in VOCAB['task_status']:
        errors.append(f'task_status_after_merge {st!r}')

    result = {'task_id': task_id, 'counts': {k: len(v) for k, v in new.items() if v}, 'files': len(copies) + (1 if freeze else 0),
              'notes': notes[:50], 'errors': errors}
    if errors or dry_run:
        return result

    stamp = now()
    for kind, recs in new.items():
        for r in recs:
            r['provenance_task'] = task_id
            r['merged_at'] = stamp
        if recs:
            append_jsonl(KINDS[kind][0], recs)
    for src, dest, _ in copies:
        dest.parent.mkdir(parents=True, exist_ok=True)
        if src.is_dir():
            if dest.exists():
                shutil.rmtree(dest)
            shutil.copytree(src, dest)
        else:
            shutil.copyfile(src, dest)
    if freeze:
        freeze[1].parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(freeze[0], freeze[1])
        fl = ROOT / 'control/freeze_log.csv'
        new_file = not fl.exists()
        with fl.open('a', encoding='utf-8', newline='') as f:
            w = csv.writer(f, lineterminator='\n')
            if new_file:
                w.writerow(['task_id', 'path', 'sha256', 'frozen_at'])
            w.writerow([task_id, str(freeze[1].relative_to(ROOT)), sha256_file(freeze[1]), stamp])
    if issues:
        rows = csvrows('audit/issues.csv') + issues
        write_csv('audit/issues.csv', rows, ISSUE_FIELDS)
    if man.get('completes_tasks'):
        done = set(man['completes_tasks'])
        for t in tasks:
            if t['task_id'] in done:
                t['status'] = st
                t['notes'] = (t.get('notes') or '') + (';' if t.get('notes') else '') + f'merged:{task_id}'
        write_csv('registry/tasks.csv', tasks, TASK_FIELDS)
    hashes = {str(p.relative_to(inbox)): sha256_file(p) for p in sorted(inbox.rglob('*')) if p.is_file()}
    append_jsonl('control/merge_log.jsonl', [{'task_id': task_id, 'status': 'merged', 'merged_at': stamp,
                                              'counts': result['counts'], 'inbox_sha256': hashes,
                                              'notes': notes[:200]}])
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('task_ids', nargs='*')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--all', action='store_true', help='merge every unmerged inbox with a manifest')
    a = ap.parse_args()
    contract = load_json('config/record_contracts.json')
    company_ids = {c['id'] for c in load_json('config/companies.json')}
    ids = list(a.task_ids)
    if a.all:
        log, _ = read_jsonl(ROOT / 'control/merge_log.jsonl')
        merged = {x['task_id'] for x in log if x.get('status') == 'merged'}
        ids += sorted(p.name for p in (ROOT / 'control/inbox').iterdir()
                      if p.is_dir() and (p / 'manifest.json').is_file() and p.name not in merged and p.name not in ids)
    bad = False
    for t in ids:
        r = merge(t, a.dry_run, contract, company_ids)
        print(json.dumps(r, ensure_ascii=False))
        bad |= bool(r['errors'])
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
