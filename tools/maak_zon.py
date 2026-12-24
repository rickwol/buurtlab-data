"""Zet de RVO-regiobestanden 'Kansrijke daken voor zonnestroom' (rvo.nl, Geschikte daken, overzicht per regio) om naar kleine bestanden per CBS-buurt.
zon/<buurtcode>.json = {"v":1,"bron":...,"p":{pandid:[aantal belemmeringen, bitmasker]}}
Bitmasker: 1 monument, 2 eigendom, 4 parkeren, 8 constructie, 16 asbest, 32 netcongestie (grootverbruik), 64 aansluiting kleinverbruik, 128 kassen.
De buurt volgt uit de ligging van het pand (rdx, rdy) in de CBS-buurten van 2025, want RVO gebruikt een oudere indeling.

Gebruik: python3 tools/maak_zon.py <gemeentecodes met komma's of 'alle'> <regio.xlsx> [regio.xlsx ...]   (pip install polars fastexcel shapely)"""
import collections, json, os, sys, urllib.request
import numpy as np, polars as pl
from shapely import STRtree, points
from shapely.geometry import shape
K = ['monument', 'eigendom', 'parkeren', 'constructie', 'asbest', 'congestie_gv', 'aansluiting_kv', 'kassen']


def buurten(g):
    u, o = f'https://api.pdok.nl/cbs/wijken-en-buurten-2025/ogc/v1/collections/buurten/items?f=json&limit=1000&gemeentecode={g}&crs=http://www.opengis.net/def/crs/EPSG/0/28992', []
    while u:
        d = json.load(urllib.request.urlopen(u, timeout=120)); o += [(f['properties']['buurtcode'], shape(f['geometry'])) for f in d['features']]
        u = next((l['href'] for l in d['links'] if l['rel'] == 'next'), None)
    return o


D = [pl.read_excel(f, engine='calamine', infer_schema_length=2000).filter(pl.col('bron_kolom') == 'identificatie') for f in sys.argv[2:]]
G = sorted({g for d in D for g in d['gmcode'].drop_nulls().unique()}) if sys.argv[1] == 'alle' else sys.argv[1].split(',')
B = [b for g in G for b in buurten(g)]; T = STRtree([b[1] for b in B]); per = collections.defaultdict(dict)
for d in D:
    m = d.select(sum((pl.col(c).fill_null(0) != 0).cast(pl.Int32) * (1 << k) for k, c in enumerate(K)))[:, 0].to_list(); z = d['belemmeringen'].fill_null(0).to_list(); i = d['bron_id'].to_list()
    for a, b in zip(*T.query(points(d['rdx'].cast(float).to_numpy(), d['rdy'].cast(float).to_numpy()), predicate='within')): per[B[b][0]][str(i[a]).zfill(16)] = [int(z[a]), m[a]]
os.makedirs('zon', exist_ok=True)
for bu, p in per.items(): json.dump({'v': 1, 'bron': 'RVO, Kansrijke daken en objecten voor zonnestroom (2024)', 'p': p}, open(f'zon/{bu}.json', 'w'), separators=(',', ':'))
print(len(per), 'buurten,', sum(len(p) for p in per.values()), 'panden')
