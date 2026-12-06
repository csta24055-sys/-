from pathlib import Path
import argparse,csv,json,sys
ROOT=Path(__file__).resolve().parents[1]

def csvrows(p):
    with (ROOT/p).open(encoding='utf-8',newline='') as f: return list(csv.DictReader(f))
def records(path,keys,errors):
    result=[]
    for n,line in enumerate((ROOT/path).read_text(encoding='utf-8').splitlines(),1):
        if not line.strip(): continue
        try: r=json.loads(line)
        except ValueError: errors.append(f'{path}:{n} invalid JSON'); continue
        if not isinstance(r,dict) or any(k not in r for k in keys): errors.append(f'{path}:{n} missing fields'); continue
        result.append(r)
    return result

def inspect(mode='scaffold'):
    errors=[]
    companies=json.loads((ROOT/'config/companies.json').read_text(encoding='utf-8'))
    ids={x['id'] for x in companies}
    if len(companies)!=24 or len(ids)!=24: errors.append('company count/duplicate')
    areas=json.loads((ROOT/'config/areas.json').read_text(encoding='utf-8'))
    tasks=csvrows('registry/tasks.csv'); reports=csvrows('registry/reports.csv')
    taskids={r['task_id'] for r in tasks}
    if len(taskids)!=len(tasks): errors.append('duplicate task ids')
    expected={(l,i) for l in ('general','equipment') for i in ids|{'ALL'}}
    if len(reports)!=50 or {(r['layer'],r['company_id']) for r in reports}!=expected: errors.append('report coverage/count')
    if len({r['path'] for r in reports})!=50: errors.append('duplicate report paths')
    for r in tasks:
        if not (ROOT/r['artifact']).is_file(): errors.append('missing artifact '+r['artifact'])
        for dep in filter(None,r['dependency'].split(';')):
            if dep not in taskids: errors.append('missing dependency '+r['task_id']+' -> '+dep)
    deps={r['task_id']:set(filter(None,r['dependency'].split(';'))) for r in tasks}
    pending=set(deps)
    while pending:
        ready={t for t in pending if not (deps[t]&pending)}
        if not ready: errors.append('dependency cycle'); break
        pending-=ready
    for i in ids:
        ident=ROOT/f'companies/{i}/identity.json'
        if not ident.is_file(): errors.append('missing identity '+i)
        elif mode=='final' and json.loads(ident.read_text(encoding='utf-8')).get('status')!='verified': errors.append('unverified identity '+i)
        for layer,entries in areas.items():
            for a in entries:
                if f'{i}-{layer}-{a["id"]}' not in taskids: errors.append(f'missing area {i}/{layer}/{a["id"]}')
    contract=json.loads((ROOT/'config/record_contracts.json').read_text(encoding='utf-8'))
    data={k:records(('shared/' if k=='transfers' else 'evidence/')+k+'.jsonl',v,errors) for k,v in contract.items()}
    allids=[r['id'] for rows in data.values() for r in rows]
    if len(set(allids))!=len(allids): errors.append('duplicate record IDs')
    sourceids={r['id'] for r in data['sources']}; claimids={r['id'] for r in data['claims']}; hids={r['id'] for r in data['hypotheses']}; vids={r['id'] for r in data['validations']}
    for r in data['reviews']+data['metrics']:
        if r['source_id'] not in sourceids: errors.append('orphan source '+r['id'])
    for r in data['claims']:
        if not isinstance(r['evidence'],list) or not r['evidence']: errors.append('missing evidence '+r['id']); continue
        for e in r['evidence']:
            if not isinstance(e,dict) or e.get('source_id') not in sourceids or not e.get('location'): errors.append('invalid evidence '+r['id'])
    for r in data['hypotheses']:
        if not isinstance(r['claim_ids'],list) or not r['claim_ids'] or any(x not in claimids for x in r['claim_ids']): errors.append('invalid hypothesis evidence '+r['id'])
    for r in data['validations']+data['transfers']:
        if r['hypothesis_id'] not in hids: errors.append('orphan hypothesis '+r['id'])
    for r in data['transfers']:
        if any(x not in vids for x in r['validation_ids']): errors.append('orphan validation '+r['id'])
    for r in reports:
        path=ROOT/r['path']
        if not path.is_file(): errors.append('missing report '+r['path']); continue
        if mode=='final':
            if r['status']!='done' or not r['reviewer']: errors.append('unfinished/unreviewed '+r['report_id'])
            if '状態：未開始' in path.read_text(encoding='utf-8'): errors.append('placeholder '+r['report_id'])
            refs=[x.strip() for x in r['evidence_ids'].split(';') if x.strip()]
            if not refs or any(x not in set(allids) for x in refs): errors.append('missing/unresolved report evidence '+r['report_id'])
    if mode=='final':
        for cid in ids:
            for layer in ('general','equipment'):
                if not any(r['company_id']==cid and r['layer']==layer for r in data['claims']): errors.append('no claims for '+cid+'/'+layer)
        for r in tasks:
            if r['status']!='done': errors.append('unfinished task '+r['task_id'])
        for r in csvrows('audit/issues.csv'):
            if r['severity'].lower() in ('critical','major') and r['status']!='resolved': errors.append('open major audit '+r['id'])
        for kind in ('sources','reviews','claims','hypotheses','validations'):
            if not data[kind]: errors.append('empty final ledger '+kind)
    return {'mode':mode,'companies':len(companies),'tasks':len(tasks),'reports':len(reports),'record_counts':{k:len(v) for k,v in data.items()},'errors':errors}

def main():
    p=argparse.ArgumentParser();p.add_argument('--mode',choices=['scaffold','final'],default='scaffold');a=p.parse_args();r=inspect(a.mode);print(json.dumps(r,ensure_ascii=False,indent=2));return bool(r['errors'])
if __name__=='__main__': sys.exit(main())
