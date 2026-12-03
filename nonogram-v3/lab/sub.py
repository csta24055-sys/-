#!/usr/bin/env python3
"""Filter a bundle: sub.py <src> <dst> <set_from> <set_to> <idx_from> <idx_to>"""
import sys
src,dst,s0,s1,i0,i1=sys.argv[1:]; L=open(src).read().split('\n'); out=[]; i=0
while i<len(L) and L[i].startswith('P '):
    _,sid,idx,W,H,ls=L[i].split(); n=1+int(W)+2*int(H)
    if int(s0)<=int(sid)<=int(s1) and int(i0)<=int(idx)<=int(i1): out+=L[i:i+n]
    i+=n
open(dst,'w').write('\n'.join(out)+'\n'); print(sum(1 for l in out if l.startswith('P ')),'puzzles')
