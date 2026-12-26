#!/usr/bin/env python3
"""Automatická kontrola dat v data/osoby.json.
Hlídá věk rodičů při narození dítěte, narození po smrti rodiče, smyčky v rodokmenu a možné duplicity.
Použití:  python3 kontrola/kontrola.py   (návratový kód 1 při chybách)"""
import json, os, re, sys
from collections import defaultdict
D = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'data', 'osoby.json'), encoding='utf-8'))
M = {o['id']: o for o in D}
yr = lambda s: int(re.match(r'(\d{4})', str(s)).group(1)) if re.match(r'\d{4}', str(s or '')) else None
err, warn = [], []
for o in D:
    b = yr(o.get('narozen'))
    for role, lo, hi in (('matka', 14, 50), ('otec', 16, 75)):
        p = M.get(o.get(role) or '')
        if o.get(role) and not p: err.append(f"{o['id']}: {role} {o[role]} v datech chybí")
        if not p or not b: continue
        pb, pd = yr(p.get('narozen')), yr(p.get('zemrel'))
        if pb and not lo <= b - pb <= hi: warn.append(f"{o['id']} {o['jmeno']}: {role} {p['jmeno']} měl(a) při narození {b-pb} let")
        if pd and b > pd + (1 if role == 'otec' else 0): err.append(f"{o['id']} {o['jmeno']}: narozen(a) {b}, ale {role} zemřel(a) {pd}")
    d = yr(o.get('zemrel'))
    if b and d and d < b: err.append(f"{o['id']} {o['jmeno']}: úmrtí {d} před narozením {b}")
    if o.get('zijici') and d: err.append(f"{o['id']} {o['jmeno']}: označen(a) jako žijící, ale má datum úmrtí")
def loop(i, seen):
    if i in seen: return True
    o = M.get(i)
    return bool(o) and any(loop(x, seen | {i}) for x in (o.get('otec'), o.get('matka')) if x)
for o in D:
    if loop(o['id'], set()): err.append(f"{o['id']} {o['jmeno']}: smyčka v rodokmenu (je sám sobě předkem)")
dup = defaultdict(list)
for o in D: dup[(o['jmeno'].split(',')[0], yr(o.get('narozen')))].append(o['id'])
for k, v in dup.items():
    if len(v) > 1 and k[1]: warn.append(f"možná duplicita: {k[0]} * {k[1]}: {', '.join(v)}")
print(f"Kontrola: {len(D)} osob, {len(err)} chyb, {len(warn)} upozornění")
for e in err: print('CHYBA  ', e)
for w in warn: print('pozor  ', w)
sys.exit(1 if err else 0)
