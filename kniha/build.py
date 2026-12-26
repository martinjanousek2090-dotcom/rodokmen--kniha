#!/usr/bin/env python3
"""Sestaví knihu rodu (kniha/index.html) z dat ve složce data/.
Použití:  python3 kniha/build.py   → otevři kniha/index.html v prohlížeči a tiskni do PDF (A4, bez okrajů)."""
import json, os, re
D = os.path.join(os.path.dirname(__file__), '..', 'data')
K = os.path.dirname(__file__)
def load(n, default):
    p = os.path.join(D, n)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default
def dt(s):
    """'1850-03-14' → [1850,3,14]; '1850' → None (jen rok)"""
    m = re.match(r'^(\d{4})-(\d{1,2})-(\d{1,2})$', str(s or ''))
    return [int(m[1]), int(m[2]), int(m[3])] if m else None
def yr(s):
    m = re.match(r'^(\d{4})', str(s or ''))
    return int(m[1]) if m else None
O = load('osoby.json', [])
P = []
for o in O:
    P.append({"id": o['id'], "n": o['jmeno'], "s": o.get('pohlavi', 'M'), "f": o.get('otec') or "", "m": o.get('matka') or "",
              "p": o.get('partneri', []), "b": dt(o.get('narozen')), "bp": None, "d": dt(o.get('zemrel')),
              "by": yr(o.get('narozen')), "dy": yr(o.get('zemrel')), "mar": [yr(o['snatek'])] if o.get('snatek') else [],
              "mx": "", "pb": o.get('misto_narozeni'), "pd": o.get('misto_umrti'), "o": o.get('povolani', ''),
              "l": 1 if o.get('zijici') else 0, "st": o.get('stav', 'd'), "root": bool(o.get('hlavni'))})
MAP = [{"v": m['obec'], "la": m['lat'], "lo": m['lon'], "ids": [p['id'] for p in P if p['pb'] == m['obec'] or p['pd'] == m['obec']]} for m in load('mista.json', [])]
H = [{"v": h['obec'], "no": h.get('cislo', ''), "t": h.get('nazev', ''), "ev": h.get('udalosti', [])} for h in load('domy.json', [])]
OKR = load('zajimavosti.json', {"p": {}, "a": []})
Z = {k: [t for t, _ in v] for k, v in OKR.get('p', {}).items()}
J = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
t = open(os.path.join(K, 'tpl.html'), encoding='utf-8').read()
rep = {'/*P*/[]': J(P), '/*MAP*/[]': J(MAP), '/*H*/[]': J(H), '/*Z*/{}': J(Z), '/*X*/{}': '{}', '/*CUR*/{}': '{}',
       '/*OKR*/{}': J(OKR), '/*OKS*/{}': open(os.path.join(K, '..', 'kresby', 'okruhy.json'), encoding='utf-8').read(),
       '/*ETA*/[]': open(os.path.join(K, 'etapy.json'), encoding='utf-8').read(),
       '/*MINI*/{}': open(os.path.join(D, 'mapky.json'), encoding='utf-8').read() if os.path.exists(os.path.join(D, 'mapky.json')) else '{}',
       '/*ZAP*/[]': J(load('zapisy.json', []))}
for a, b in rep.items(): t = t.replace(a, b)
open(os.path.join(K, 'index.html'), 'w', encoding='utf-8').write(t)
print(f'{len(P)} osob, {len(MAP)} obcí, {len(H)} domů → kniha/index.html')
