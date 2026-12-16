"""Build graded-content-fr.js, the French reading and listening library, from tools/french/*-texts.txt.
Format (see a1-texts.txt): "= id | read/listen | title | intro | Name:Voice, …", lines "Speaker: French | English", "g word = meaning ; …",
"? question | option | *right option | option". Ids are permanent (progress is saved under them).
Run: python tools/french/build_texts.py [--check]"""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; OUT = ROOT / 'graded-content-fr.js'
sys.path.insert(0, str(HERE))
from build_fr import fr


def items(files=None):
    out = []
    for f in files or sorted([*HERE.glob('*-texts.txt'), *HERE.glob('*-tasks.txt')]):
        for n, s in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
            s = s.strip()
            if not s or s[0] == '#': continue
            where = f'{f.name}:{n}'
            if s.startswith('= '):
                p = [x.strip() for x in s[2:].split(' | ')]; assert len(p) in (3, 5), where
                it = dict(id=p[0], level=re.match(r'fr-([abc][12])-', p[0])[1].upper(), kind=p[1], title=p[2])
                if len(p) == 5: it['intro'] = p[3]; it['voices'] = {fr(a.strip()): b.strip() for a, b in (x.rsplit(':', 1) for x in p[4].split(','))}
                it.update(lines=[], glossary=[], questions=[]); out.append(it); continue
            it = out[-1]
            if s.startswith('g '): it['glossary'] += [[fr(w.strip()), b.strip()] for a, b in (x.split(' = ') for x in s[2:].split(' ; ')) for w in a.split(', ')]; continue
            if s.startswith('t '): it['task'] = s[2:].strip(); continue
            if s.startswith('n '): it['minWords'] = int(s[2:]); continue
            if s.startswith('u '): it['useful'] = [[fr(a.strip()), b.strip()] for a, b in (x.split(' = ') for x in s[2:].split(' ; '))]; continue
            if s.startswith('c '): it.setdefault('checklist', []).append(s[2:].strip()); continue
            if s.startswith('? '):
                q, *o = [x.strip() for x in s[2:].split(' | ')]; right = [i for i, x in enumerate(o) if x[0] == '*']; assert len(right) == 1 and len(o) >= 3, where
                it['questions'].append(dict(q=q, options=[x.lstrip('*') for x in o], answer=right[0])); continue
            a, b = s.split(' | '); who = ''
            if 'voices' in it: who, a = a.split(': ', 1); who = fr(who); assert who in it['voices'], (where, who)
            it['lines'].append([who, fr(a.strip()), b.strip()])
    # "pleurer, pleurez = cry": each form is its own entry, and only the ones the text uses are kept
    plain = lambda s: re.sub(r'[^\w]+', ' ', s.lower().replace('’', "'")).strip()
    for i in out:
        text = ' ' + plain(' '.join(l[1] for l in i['lines'])) + ' '; kept = [g for g in i['glossary'] if ' ' + plain(g[0]) + ' ' in text]
        i['lost'] = [g[0] for g in i['glossary'] if g not in kept and not any(k[1] == g[1] for k in kept)]; i['glossary'] = kept
    return out


def problems(I):
    bad = []; plain = lambda s: re.sub(r'[^\w]+', ' ', s.lower().replace('’', "'")).strip()
    if len({i['id'] for i in I}) != len(I): bad.append('two texts share an id')
    for i in I:
        for g in i.pop('lost'): bad.append(f"{i['id']}: glossary word not in the text: {g}")
        if i['kind'] in ('write', 'speak') and not (i.get('task') and len(i.get('useful', [])) >= 4 and len(i.get('checklist', [])) >= 4 and (i['kind'] == 'speak' or i.get('minWords'))): bad.append(f"{i['id']}: task, useful phrases, self-check or minimum words missing")
        if not i['questions'] and i['kind'] in ('read', 'listen'): bad.append(f"{i['id']}: no questions")
        for q in i['questions']:
            if len(set(q['options'])) != len(q['options']): bad.append(f"{i['id']}: repeated option")
    for level in sorted({i['level'] for i in I}):
        n = [q['answer'] for i in I if i['level'] == level for q in i['questions']]; share = [n.count(k) / (len(n) or 1) for k in range(3)]
        if max(share) > .45: bad.append(f'{level}: the right answer sits in the same place too often {share}')
    return bad


def main():
    if '--try' in sys.argv:  # check one draft without building anything
        I = items([Path(sys.argv[sys.argv.index('--try') + 1])]); bad = problems(I); words = [(i['id'], i['kind'], sum(len(l[1].split()) for l in i['lines'])) for i in I]
        print('\n'.join(bad) or 'no problems'); print(len(I), 'texts; words:', ' '.join(f'{a}:{n}' for a, _, n in words)); return 1 if bad else 0
    I = items(); bad = problems(I)
    if bad: print('\n'.join(bad)); return 1
    body = ',\n'.join(json.dumps(i, ensure_ascii=False, separators=(',', ':')) for i in I)
    s = '/* Graded French reading and listening. Built by tools/french/build_texts.py from tools/french/*-texts.txt: edit those, not this. */\n(()=>{\n\'use strict\';\nconst items=[\n' + body + '\n];\nwindow.WordamiGradedContent=Object.freeze({version:1,language:\'fr\',items});\n})();\n'
    if '--check' in sys.argv:
        ok = OUT.exists() and OUT.read_text(encoding='utf-8') == s; print('up to date' if ok else 'graded-content-fr.js is out of date: run tools/french/build_texts.py'); return 0 if ok else 1
    OUT.write_bytes(s.encode('utf-8')); print(json.dumps({k: sum(i['kind'] == k for i in I) for k in ('read', 'listen', 'write', 'speak')} | {'questions': sum(len(i['questions']) for i in I)})); return 0


if __name__ == '__main__': sys.exit(main())
