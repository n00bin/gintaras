"""The readings at unit ends (unit-readings.js, from tools/place_readings.py) still fit the course: each one is a text of the library,
made at least 95% of words the course has taught by the end of its unit, with at most three it never teaches. Fails when the course
or a text changed so that one no longer fits: run tools/place_readings.py <lang> --write again. Run: python tools/check_readings.py"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_course_rules as C, place_readings as R
from playwright.sync_api import sync_playwright
import http.server, threading
from functools import partial
sys.stdout.reconfigure(encoding='utf-8')
js = (C.ROOT / 'unit-readings.js').read_text(encoding='utf-8'); placed = json.loads(js[js.index('=') + 1:js.rindex(';')])
fails = []; n = 0
paths = C.read(list(placed))
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(C.Quiet, directory=str(C.ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as w:
    b = w.chromium.launch(channel='chrome', headless=True)
    for lang, rows in placed.items():
        p = b.new_page(); p.goto(f'http://127.0.0.1:{srv.server_port}/?lang={lang}&preview=1'); p.wait_for_function('window.gintarasReady'); p.wait_for_timeout(600)
        texts = p.evaluate(R.TEXTS); p.close()
        units, fits = R.fit(paths[lang], texts); pos = {e['id']: k for k, e in enumerate(units)}; by = {f['id']: f for f in fits}
        for u, r in rows.items():
            n += 1; f = by.get(r)
            if u not in pos: fails.append(f'{lang} {u}: no such unit on the path'); continue
            if not f: fails.append(f'{lang} {u}: no reading {r} in the library'); continue
            if f['at'] is None or f['at'] > pos[u]: fails.append(f"{lang} {u} ({r} {f['title']}): needs words taught only after unit {'never' if f['at'] is None else f['at'] + 1}, sits after unit {pos[u] + 1}")
            elif len(f['never']) > R.NEW: fails.append(f"{lang} {u} ({r}): {len(f['never'])} words the course never teaches")
    b.close()
srv.shutdown()
for f in fails[:30]: print('FAIL', f)
print(json.dumps({'passed': not fails, 'readings': n, 'fails': len(fails)})); sys.exit(1 if fails else 0)
