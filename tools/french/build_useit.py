"""The "Use it" situations for French A1: four cards used in one small situation, two to tell apart by each question.
Writes the "fr" part of native-application-content.js from useit.txt. Run: python tools/french/build_useit.py [--check]
useit.txt: "unit | title | situation | question 1 | question 2 | card ; card | card ; card" (cards by their French)."""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; OUT = ROOT / 'native-application-content.js'
sys.path.insert(0, str(HERE))
from build_fr import NB, units


def main():
    ids, en = {}, {}
    for u in units():
        for l in u['lessons']:
            for k, it in enumerate(l['items']):
                key = it[0].replace(NB, ' '); ids[key] = f"{l['id']}-{k // 5 + 1}:{k % 5}"; en[key] = it[1]
    rows = []
    for n, s in enumerate((HERE / 'useit.txt').read_text(encoding='utf-8').splitlines(), 1):
        if not s.strip() or s[0] == '#': continue
        p = [x.strip() for x in s.split('|')]; assert len(p) == 7, (n, s[:60])
        cards = [c.strip() for q in p[5:] for c in q.split(' ; ')]; assert len(cards) == 4, (n, cards)
        for c in cards: assert c in ids and ids[c].startswith(p[0]), (n, 'no such card in this unit', c)
        assert len({en[c] for c in cards}) == 4, (n, 'two cards mean the same')
        rows.append(dict(unitId=p[0], title=p[1], brief=p[2], questions=p[3:5], cards=[dict(id=ids[c], meaning=en[c]) for c in cards]))
    s = OUT.read_bytes().decode('utf-8'); head = 'window.WordamiNativeApplicationBlueprints='; i = s.index(head) + len(head); data, end = json.JSONDecoder().raw_decode(s[i:])
    if '--check' in sys.argv: ok = data.get('fr') == rows; print('up to date' if ok else 'out of date: run tools/french/build_useit.py'); return 0 if ok else 1
    nl = '\r\n' if '\r\n' in s[:400] else '\n'; data['fr'] = rows
    OUT.write_bytes((s[:i] + json.dumps(data, ensure_ascii=False, indent=2).replace('\n', nl) + s[i + end:]).encode('utf-8')); print(len(rows), 'situations'); return 0


if __name__ == '__main__': sys.exit(main())
