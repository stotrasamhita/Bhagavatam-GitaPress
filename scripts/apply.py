#!/usr/bin/env python3
"""Apply proofreading rows to TeX/: python3 scripts/apply.py ROWS.tsv
Rows: verse, as printed, set as. Each must be found exactly once in its verse, or nothing is written."""
import sys, re, glob
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
files, where = {}, {}
for f in sorted((ROOT / 'TeX').glob('*/*.tex')):
    files[f] = L = f.read_text(encoding='utf8').split('\n'); start = 0
    for i, l in enumerate(L):
        m = re.search(r'%(\S+)$', l)
        if m: where[m[1]] = (f, start, i + 1); start = i + 1
for r in open(sys.argv[1], encoding='utf8'):
    if r.startswith('#') or not r.strip(): continue
    v, a, b = r.rstrip('\n').split('\t')[:3]; f, s, e = where[v]
    hit = [i for i in range(s, e) if a in files[f][i]]
    assert len(hit) == 1 and files[f][hit[0]].count(a) == 1, (v, a, hit)
    files[f][hit[0]] = files[f][hit[0]].replace(a, b)
for f, L in files.items(): f.write_text('\n'.join(L), encoding='utf8')
