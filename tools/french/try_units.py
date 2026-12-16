"""Check a draft of units without building anything: python tools/french/try_units.py FILE"""
import re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; f = Path(sys.argv[1]).resolve(); bad = []; seen = {}; ids = {}
def read(p, mine):
    u = l = None; n = 0; tips = 0
    def close():
        if mine and l and tips != -(-n // 5): bad.append(f'{l}: {n} cards need {-(-n // 5)} tips, there are {tips}')
    for k, s in enumerate(p.read_text(encoding='utf-8').split('\n'), 1):
        s = s.strip()
        if not s or s[0] == '#': continue
        c = [x.strip() for x in s.split('|')]
        if s.startswith('== '):
            close(); l = None; u = c[0][3:]
            if u in ids: bad.append(f'{u} is already used in {ids[u]}')
            ids[u] = p.name
            if mine and len(c) != 4: bad.append(f'line {k}: a unit line needs 4 fields')
        elif s.startswith('! '): pass
        elif s.startswith('-- '): close(); l = c[0][3:]; tips = len(c) - 2; n = 0
        else:
            n += 1
            if mine and not 2 <= len(c) <= 4: bad.append(f'line {k}: {len(c)} fields: {s[:60]}'); continue
            if mine and ('’' in c[0] or '—' in s): bad.append(f'line {k}: curly apostrophe in the French, or a long dash: {s[:60]}')
            for kind, v in (('French', c[0].lower()), ('English', c[1].lower())):
                if mine and (kind, v) in seen: bad.append(f'line {k}: the same {kind} as {seen[kind, v]}: {v}')
                if mine or (kind, v) not in seen: seen[kind, v] = f'{p.name} {l}'
    close()
for p in sorted([*HERE.glob('*-units.txt'), *HERE.glob('*-units*.draft')]):
    if p.resolve() != f: read(p, False)
read(f, True); print('\n'.join(bad) or 'no problems'); print(sum(1 for v in ids.values() if v == f.name), 'units')
