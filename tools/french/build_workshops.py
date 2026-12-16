"""Builds course-content-fr.js (the French all-skills workshops and everything made from them) from tools/french/workshops/<id>.json.
The same screens as Lithuanian and Spanish read it: each content file uses window.WordamiCourseContent when it is there.
Run: python tools/french/build_workshops.py   (--check: fail if out of date; --try: fill workshops not written yet with the Spanish
templates, into output/french-try/, to test the app before the writing is done)"""
import json, os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import check_workshop
ROOT = Path(__file__).resolve().parents[2]; HERE = Path(__file__).resolve().parent / 'workshops'; OUT = ROOT / 'course-content-fr.js'
BANDS = ('A1', 'A2', 'B1', 'B2', 'C1', 'C2')
KEYS = {}   # the fields that hold plain ids, never text

def narrow(x, key=''):
    """French typography: a narrow space before ? ! ; : and inside « »."""
    if isinstance(x, dict): return {k: (v if k in ('id', 'band', 'key', 'kind') else narrow(v, k)) for k, v in x.items()}
    if isinstance(x, list): return [narrow(v, key) for v in x]
    if isinstance(x, str): return re.sub(r'« ', '« ', re.sub(r'(?<=\S) (?=[?!;:»])', ' ', x))
    return x

def resolve(u):
    s = u['skills']; w = s['writing']
    for k, v in list(s.items()):
        if isinstance(v, str) and v.startswith('=writing.'): s[k] = w[v[9:]]
    return u

def main():
    trying = '--try' in sys.argv; units, forms, bridges, missing = [], [], {}, []
    joins = HERE.parent / 'joins.json'; joins = json.loads(joins.read_text(encoding='utf-8')) if joins.exists() else {}
    for t in sorted((HERE / 'template').glob('*.json')):
        if t.stem.endswith('-capstone') and t.stem[:2] in joins: bridges[t.stem[:2]] = joins[t.stem[:2]]; continue
        p = HERE / t.name
        if not p.exists() or trying and not json.loads(p.read_text(encoding='utf-8')): missing.append(t.stem); p = t
        u = resolve(json.loads(p.read_text(encoding='utf-8'))); order = list(json.loads(t.read_text(encoding='utf-8')))
        if u['id'].endswith('-capstone'):   # made by the app from two other workshops; only its joining sentence is written
            b = u['skills']['writing']['phrases'][7]; bridges[u['band']] = {'text': b[0], 'meaning': b[1], 'explanation': u['pattern']['explanation']}; continue
        u['level'] = u['id'] in BANDS
        f = u.pop('form', None); u.pop('document', None)
        if f: forms.append([u['id'], f['title'], [[x['key'], x['label'], x['meaning']] for x in f['fields']], f['variants'][0]['values'], f['variants'][1]['values'], f['note']])
        units.append(u)
    if missing and not trying: print('not written yet:', ', '.join(missing)); return 1
    if not trying:
        bad = [x for t in sorted(HERE.glob('*.json')) for x in check_workshop.check(t)]
        if bad: print(*bad[:40], sep='\n'); return 1
    want = [u.stem for u in (HERE / 'template').glob('*.json')]
    rank = json.loads((HERE.parent / 'order.json').read_text()) if (HERE.parent / 'order.json').exists() else want
    units.sort(key=lambda u: rank.index(u['id'])); forms.sort(key=lambda f: rank.index(f[0]))
    data = narrow({'language': 'fr', 'units': units, 'forms': forms, 'bridges': bridges})
    text = ('/* The French all-skills workshops. Built by tools/french/build_workshops.py from tools/french/workshops; do not edit by hand. */\n'
            "if(LANG.code==='fr')globalThis.WordamiCourseContent=" + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
    out = ROOT / 'output/french-try/course-content-fr.js' if trying else OUT; out.parent.mkdir(parents=True, exist_ok=True)
    if '--check' in sys.argv:
        ok = out.exists() and out.read_text(encoding='utf-8') == text; print('up to date' if ok else 'course-content-fr.js is out of date'); return 0 if ok else 1
    new = out.with_suffix('.js.new'); new.write_text(text, encoding='utf-8', newline='\n'); os.replace(new, out)
    print(json.dumps({'workshops': len(units), 'joined': len(bridges), 'forms': len(forms), 'kilobytes': len(text.encode()) // 1024, 'spanish stand-ins': missing})); return 0

if __name__ == '__main__': sys.exit(main())
