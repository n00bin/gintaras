"""Where each workshop can sit on a language's path: at its own level (spread over the units of that level), but never before its words have been
taught (rule 4 of docs/COURSE-RULES.md). Prints the unit each one follows, ready for course-path.js, and the words that hold it back.
Run: python tools/place_workshops.py es"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_course_rules as C, json, re
lang = sys.argv[1]; path = C.read([lang])[lang]; units = [e for e in path if e['kind'] == 'unit']; met = C.Met()
for k, e in enumerate(units):
    for l in e['lessons']:
        for i in l['items']:
            for w in i['words']: met.add(w, k)
src = (C.ROOT / f'lang/{lang}.js').read_text(encoding='utf-8'); order = re.findall(r"part[\"']?:\s*[\"']([^\"']+)|[\"'](u\d+)[\"']", src[src.index('const PATH='):]); band = 'A1'; of = {}
for part, u in order:
    m = re.match(r'(A1|A2|B1|B2|C1|C2)\b', part or '')
    if m: band = m.group(1)
    if u and u not in of: of[u] = band
zone = {}
for k, e in enumerate(units): zone.setdefault(of.get(e['id'], 'A1'), []).append(k)
FLOOR = json.loads((C.ROOT / 'tools/course_rules.json').read_text(encoding='utf-8')).get('workshops', {}).get(lang, {}); ids = {e['id']: k for k, e in enumerate(units)}; n = {}; out = {}; late = {}
for e in [x for x in path if x['kind'] == 'workshop']:
    u, b = e['id'][7:], e['band']; n[b] = n.get(b, 0) + 1; z = zone.get(b, zone['A1']); floor = ids[FLOOR[u]] if u in FLOOR else z[min(len(z) - 1, round(len(z) * n[b] / 5) - 1)]
    if u.endswith('capstone'): floor = max([floor] + [ids[v] for k, v in out.items() if k == b or k.startswith(b + '-')])
    at = sorted([9e9 if t is None else t for t in (0 if any(C.same(w, o) for o in e['own']) else met.since(w) for w in e['words'])])[-1 - int(len(e['words']) * .1)]; k = max(floor, at if at < 9e9 else floor); out[u] = units[k]['id']
    print(f"{u:17} level {b}: wants unit {floor + 1:3} {units[floor]['name'][:24]:25} -> sits after {k + 1:3} {units[k]['id']:5}{units[k]['name'][:26]:27}", '' if k == floor else 'waits for: ' + ', '.join([w for w in e['words'] if not any(C.same(w, o) for o in e['own']) and (met.since(w) or 0) > floor][:9]))
print(json.dumps(out))
