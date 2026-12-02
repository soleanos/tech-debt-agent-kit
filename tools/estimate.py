#!/usr/bin/env python3
"""Calcule des charges de remédiation à partir d'un JSON; Python >= 3.9, sans dépendance."""
import argparse
import json
import math
from pathlib import Path

PHASES = ('analysis', 'implementation', 'tests', 'review', 'coordination')
ONE = (1, 1, 1)
DEFAULT = {
    'none': dict.fromkeys(PHASES, ONE),
    'legacy': dict(zip(PHASES, ((.85,.95,1.15),(.65,.85,1.25),(.70,.90,1.20),ONE,ONE))),
    'recent': dict(zip(PHASES, ((.65,.80,1.10),(.40,.65,1.10),(.50,.75,1.10),ONE,ONE)))
}

def triplet(v):
    if not isinstance(v, (list, tuple)) or len(v) != 3 or any(type(x) not in (int,float) or not math.isfinite(x) or x < 0 for x in v) or list(v) != sorted(v):
        raise ValueError(f'Triplet O/M/P non valide : {v!r}')
    return v

def calculate(data):
    day = data.get('hours_per_day', 7)
    if type(day) not in (int,float) or not math.isfinite(day) or day <= 0:
        raise ValueError('hours_per_day doit être positif')
    lots = data['lots']
    if not isinstance(lots,list) or not lots: raise ValueError('lots doit être une liste non vide')
    ids = [l['id'] for l in lots]
    if any(not isinstance(i,str) or not i.strip() for i in ids) or len(ids) != len(set(ids)):
        raise ValueError('IDs de lots absents ou en double')
    graph = {l['id']:l.get('depends_on',[]) for l in lots}
    for i, deps in graph.items():
        if not isinstance(deps,list) or any(d not in graph for d in deps): raise ValueError(f'Dépendance inconnue : {i}')
    done=set(); active=set()
    def visit(i):
        if i in active: raise ValueError('Cycle dans les dépendances')
        if i in done: return
        active.add(i)
        for d in graph[i]: visit(d)
        active.remove(i); done.add(i)
    for i in ids: visit(i)
    used=set(); results=[]
    totals={k:{s:[0.,0.,0.] for s in DEFAULT} for k in ('correction','spike','total')}
    for lot in lots:
        k=lot['kind']; i=lot['id']; f=lot['findings']; phases=lot['phases']
        if k not in ('correction','spike'): raise ValueError(f'Type inconnu : {k}')
        if not isinstance(f,list) or not f or any(not isinstance(x,str) or not x.strip() for x in f) or len(f)!=len(set(f)): raise ValueError(f'Constats invalides : {i}')
        if k=='correction':
            if used.intersection(f): raise ValueError(f'Constat compté deux fois : {i}')
            used.update(f)
        if set(phases)!=set(PHASES): raise ValueError(f'Phases invalides : {i}')
        if not isinstance(lot.get('reason'),str) or not lot['reason'].strip(): raise ValueError(f'Justification absente : {i}')
        for v in phases.values(): triplet(v)
        overrides=lot.get('factors',{})
        if set(overrides)-{'legacy','recent'}: raise ValueError('Scénario de facteur invalide')
        res={}
        for s, default in DEFAULT.items():
            custom=overrides.get(s,{})
            if set(custom)-set(PHASES): raise ValueError('Phase de facteur inconnue')
            factors={**default,**custom}
            for p,v in factors.items():
                triplet(v)
                if p in ('review','coordination') and min(v)<1: raise ValueError('Phase humaine protégée : facteur >= 1')
            h=[sum(phases[p][b]*factors[p][b] for p in PHASES) for b in range(3)]
            if not all(math.isfinite(x) for x in h): raise ValueError('Charge non finie')
            res[s]=h
            for b in range(3):
                totals[k][s][b]+=h[b]; totals['total'][s][b]+=h[b]
        results.append({'id':i,'kind':k,'scenarios':res})
    def report(scenarios):
        b=scenarios['none'][1]
        return {s:{'hours':[round(x,2) for x in h],'person_days':[round(x/day,2) for x in h], 'likely_saving_percent':round(100*(b-h[1])/b,2) if b else None} for s,h in scenarios.items()}
    return {'hours_per_day':day,'bounds':['optimistic','likely','pessimistic'],'lots':[{**l,'scenarios':report(l['scenarios'])} for l in results], 'totals':{k:report(v) for k,v in totals.items()}}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('input',type=Path); a=p.parse_args()
    try: print(json.dumps(calculate(json.loads(a.input.read_text(encoding='utf-8'))),ensure_ascii=False,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OSError) as exc: p.exit(2,f'Erreur : {exc}\n')
