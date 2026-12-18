"""Readings at unit ends: which reading of the graded library each unit ends with. A reading goes at the end of the first unit by which
the course has taught at least 95% of its words (counted the way tools/check_course_rules.py counts them, words in its glossary
count as given), one reading a unit at most, so it is made mostly of what the learner has just learned.
Run: python tools/place_readings.py lt [--write]   (--write puts the result in tools/course_rules.json, "readings")"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_course_rules as C
sys.stdout.reconfigure(encoding='utf-8')
LANG = sys.argv[1] if __name__ == '__main__' else None; NEW = 3  # at most this many words the course never teaches (names aside); the reader explains any word on a tap
TEXTS = r"""()=>{wordLvl('');const bare=w=>w.replace(/[«»"()„“”]/g,''),free=w=>!w||/\d/.test(w)||PERS.baseNames.includes(w)||properNoun(w[0].toUpperCase()+w.slice(1)),
 cut=t=>LANG.code==='fr'?String(t).replace(/(^|[^\p{L}])(?:l|d|j|n|s|t|m|c|qu|jusqu|lorsqu|puisqu)['’](?=\p{L})/giu,'$1'):t;
 return WordamiGradedContent.items.filter(i=>i.kind==='read').map(i=>({id:i.id,level:i.level,title:i.title,
   words:(i.lines||[]).flatMap(l=>ltWords(cut(String(l[1]||''))).map(bare)).filter(w=>!free(w)),gloss:(i.glossary||[]).flatMap(g=>ltWords(cut(g[0])).map(bare))}))}"""

def fit(path, texts):
    units = [e for e in path if e['kind'] == 'unit']; met = C.Met()
    for k, e in enumerate(units):
        for l in e['lessons']:
            for i in l['items']:
                for w in i['words']: met.add(w, k)
    out = []
    for t in texts:
        ws = t['words']
        if not ws: continue
        when = {w: (-1 if any(C.same(w, g) for g in t['gloss']) else met.since(w)) for w in set(ws)}
        never = sorted(w for w, k in when.items() if k is None)
        ks = sorted(9e9 if when[w] is None else when[w] for w in ws); k95 = ks[max(0, int(len(ks) * .95) - 1)]
        out.append(dict(id=t['id'], level=t['level'], title=t['title'], words=len(ws), at=None if k95 >= 9e9 else max(0, int(k95)), never=never))
    return units, out

def place(units, fits):
    taken = {}; skip = {e['id'] for e in units if e.get('retire')}
    for f in sorted((f for f in fits if f['at'] is not None and len(f['never']) <= NEW), key=lambda f: (f['at'], f['words'])):
        for k in range(f['at'], min(len(units), f['at'] + 4)):  # the unit it fits, or one of the next three
            if units[k]['id'] not in taken and units[k]['id'] not in skip: taken[units[k]['id']] = f['id']; break
    return taken

if __name__ == '__main__':
    from playwright.sync_api import sync_playwright
    import http.server, threading
    from functools import partial
    path = C.read([LANG])[LANG]
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(C.Quiet, directory=str(C.ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as w:
        p = w.chromium.launch(channel='chrome', headless=True).new_page(); p.goto(f'http://127.0.0.1:{srv.server_port}/?lang={LANG}&preview=1'); p.wait_for_function('window.gintarasReady'); p.wait_for_timeout(600)
        texts = p.evaluate(TEXTS)
    srv.shutdown()
    units, fits = fit(path, texts); taken = place(units, fits); pos = {e['id']: k for k, e in enumerate(units)}; by = {f['id']: f for f in fits}
    for u, r in sorted(taken.items(), key=lambda x: pos[x[0]]):
        f = by[r]; print(f"after unit {pos[u] + 1:3} {u:5} {units[pos[u]]['name'][:26]:27} {r:11} {f['level']} {f['title'][:34]:35} {f['words']:4} words, fits after unit {f['at'] + 1}" + (f"; new: {', '.join(f['never'])}" if f['never'] else ''))
    print(len(taken), 'readings of', len(fits), 'placed;', sum(1 for f in fits if f['at'] is None or len(f['never']) > NEW), 'use words the course never teaches')
    if '--write' in sys.argv:
        p = C.ROOT / 'tools/course_rules.json'; d = json.loads(p.read_text(encoding='utf-8')); d.setdefault('readings', {})[LANG] = {u: taken[u] for u in sorted(taken, key=lambda u: pos[u])}
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8'); print('written to tools/course_rules.json')
        js = '/* Which reading of the graded library each unit ends with (tools/place_readings.py writes this from tools/course_rules.json). */\nwindow.WordamiUnitReadings=' + json.dumps(d['readings'], ensure_ascii=False) + ';\n'
        (C.ROOT / 'unit-readings.js').write_text(js, encoding='utf-8'); print('written to unit-readings.js')
