#!/usr/bin/env python3
"""Generate deterministic world manifest; no contest execution or solver implementation."""
import argparse, itertools, json, random
from pathlib import Path

def generate(axes, count=1024, seed=20261203):
    n=len(axes); levels=[range(len(a['values'])) for a in axes]; rng=random.Random(seed)
    rows=[]; seen=set()
    def add(r):
        r=tuple(r)
        if r not in seen: seen.add(r); rows.append(r)
    add([0]*n)
    for i in range(n):
        for v in list(levels[i])[1:]:
            r=[0]*n; r[i]=v; add(r)
    # All pair states must be covered. Greedy randomized candidates plus direct completion.
    pairs=list(itertools.combinations(range(n),2))
    missing={(i,j,a,b) for i,j in pairs for a in levels[i] for b in levels[j]}
    def cover(r): return {(i,j,r[i],r[j]) for i,j in pairs}
    for r in rows: missing.difference_update(cover(r))
    while missing:
        candidates=[tuple(rng.choice(l) for l in levels) for _ in range(32)]
        i,j,a,b=min(missing); r=[rng.choice(l) for l in levels]; r[i]=a;r[j]=b;candidates.append(tuple(r))
        r=max(candidates,key=lambda x:len(cover(x)&missing));add(r);missing.difference_update(cover(r))
    if count<len(rows): raise ValueError(f'count must be at least {len(rows)} for coverage')
    while len(rows)<count:
        # Sample both sparse changes and dense structural changes.
        r=[0]*n
        for i in rng.sample(range(n),rng.randint(2,n)):r[i]=rng.choice(list(levels[i])[1:])
        add(r)
    return [{'world_id':f'W{k:04d}','parent_id':None,'depth':0,'axes':{a['id']:a['values'][v] for a,v in zip(axes,r)},'level_indices':list(r),'status':'PLANNED'} for k,r in enumerate(rows)]

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--count',type=int,default=1024);p.add_argument('--seed',type=int,default=20261203);p.add_argument('--output',default='WORLDS_1024.jsonl');args=p.parse_args()
    axes=json.loads(Path(__file__).with_name('WORLD_AXES.json').read_text(encoding='utf-8'))['axes']
    if args.count>4**len(axes):p.error('count exceeds search space')
    worlds=generate(axes,args.count,args.seed)
    Path(args.output).write_text(''.join(json.dumps(w,ensure_ascii=False)+'\n' for w in worlds),encoding='utf-8')
    print(f'{len(worlds)} planned worlds; pairwise coverage verified by construction. No experimental scores.')
