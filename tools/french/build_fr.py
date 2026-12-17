"""Builds lang/fr.js from tools/french: a1-units.txt and a1-convs.txt (the course), extras.json (small glossaries, drills, sound
exceptions) and machine.js (everything that isn't course text). Recordings already mapped in lang/fr.js (SMAP) are kept.
Run from the project folder: python tools/french/build_fr.py   (--check: fail if lang/fr.js is out of date)"""
import glob, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = ROOT / 'lang/fr.js'
sys.stdout.reconfigure(encoding='utf-8')
NB = ' '  # French puts a thin space before ? ! : ; -- one that never breaks the line


def fr(t):
    return re.sub(r'\s+([?!:;])', NB + r'\1', t.strip())


def rows(name):
    for f in sorted(HERE.glob(f'*-{name}.txt')):
        for n, line in enumerate(f.read_text(encoding='utf-8').split('\n'), 1):
            if line.strip() and not line.startswith('#'): yield f.name, n, line.strip()


def units():
    U, u, l = [], None, None
    for f, n, s in rows('units'):
        c = [x.strip() for x in re.split(r'\s*\|\s*', s)]
        if s.startswith('== '):
            c[0] = c[0][3:]; assert len(c) == 4, (f, n, s); u = dict(id=c[0], title=fr(c[1]), en=c[2], tip=c[3], lessons=[], speak='', tips={}); U.append(u)
        elif s.startswith('! '): u['speak'] = s[2:]
        elif s.startswith('-- '):
            c[0] = c[0][3:]; l = dict(id=c[0], title=c[1], items=[]); u['lessons'].append(l)
            for k, t in enumerate(c[2:], 1): u['tips'][f'{l["id"]}-{k}'] = t
        else:
            assert 2 <= len(c) <= 4, (f, n, s); it = [fr(c[0]), c[1]]
            alt = [fr(a) for a in c[3].split(';')] if len(c) > 3 and c[3] else []
            if (len(c) > 2 and c[2]) or alt: it.append(c[2])
            if alt: it.append(alt)
            l['items'].append(it)
    bad = []
    for u in U:
        for l in u['lessons']:
            parts = -(-len(l['items']) // 5); have = sum(1 for k in u['tips'] if k.startswith(l['id'] + '-'))
            if have != parts: bad.append(f'{l["id"]}: {len(l["items"])} cards, {parts} parts but {have} tips')
    assert not bad, bad
    return U


def convs():
    C, c, pats, mode = [], None, {}, None

    def wrong(t): return [[fr(a), b.strip()] for a, b in (re.split(r'\s+=\s+', x, maxsplit=1) for x in re.split(r'\s+;\s+(?=[^=]*=)', t))]
    for f, n, s in rows('convs'):
        if s.startswith('@ '):
            p = [x.strip() for x in s[2:].split(' | ')]; assert len(p) == 4, (f, n, s)
            c = dict(id=p[0], title=fr(p[1]), cast=[dict(zip(('name', 'voice'), x.strip().split(':'))) for x in p[2].split(',')], scene=p[3], lines=[]); C.append(c); last = None; choice = None; continue
        k, t = s.split(' ', 1) if ' ' in s else (s, '')
        if k == '?': choice = ['c', []]; c['lines'].append(choice); continue
        if k == '~': pats.setdefault(last, []).append(t); continue
        p = [x.strip() for x in t.split(' | ')]
        if k == '>':
            o = [fr(p[0]), p[1], p[2], [], wrong(p[3])]; choice[1].append(o); last = f'{c["id"]}:{len(c["lines"]) - 1}o{len(choice[1]) - 1}'; continue
        if k == '>>':
            q = p[0].split(' ', 1); line = [q[0][0], fr(q[1]), p[1]]
            if q[0][1:]: line.append(int(q[0][1:]))
            choice[1][-1][3].append(line); continue
        choice = None
        if k == 't': c['lines'].append(['t', t])
        elif k[0] == 'p': c['lines'].append(['p', fr(p[0]), p[1]] + ([int(k[1:])] if k[1:] else []))
        elif k == 'm':
            assert len(p) == 4, (f, n, s); c['lines'].append(['m', fr(p[0]), p[1], p[2], wrong(p[3])]); last = f'{c["id"]}:{len(c["lines"]) - 1}'
        else: raise SystemExit(f'{f}:{n}: {s}')
    return C, pats


def pictures(U):
    """A drawing made for the same English meaning in the Spanish or Lithuanian course."""
    js = "const fs=require('fs');const o={};for(const l of ['es','lt']){const g={norm:s=>String(s).toLowerCase(),esc:s=>s,strip:s=>s,S:{}};const f=new Function('norm','esc','strip','S','glossOf','sameStart','require',fs.readFileSync('lang/'+l+'.js','utf8')+';return {ITEMS,PICTURE_ASSETS,NO_PIC}');const r=f(g.norm,g.esc,g.strip,g.S,()=>'',()=>0,require);for(const i of r.ITEMS){const p=r.PICTURE_ASSETS[i.lt];if(p&&!r.NO_PIC.has(i.lt))(o[i.en.toLowerCase()]=o[i.en.toLowerCase()]||[]).push([l,i.lt,p]);}}console.log(JSON.stringify(o))"
    have = json.loads(subprocess.run(['node', '-e', js], cwd=ROOT, capture_output=True, check=True).stdout.decode('utf-8'))
    def plain(e):
        e = e.lower().replace('’', "'")
        for a, b in (("i'm", 'i am'), ("it's", 'it is'), ("i'd", 'i would'), ("don't", 'do not'), ("what's", 'what is'), ("'s ", ' is '), ('travelling', 'travel'), ('toilet', 'bathroom'), ('ill', 'sick') if re.search(r'\bill\b', e) else ('', '')): e = e.replace(a, b) if a else e
        return re.sub(r'\s*\(.*\)$', '', e).rstrip('.!')
    key = lambda e: [e.lower(), plain(e), re.sub(r'^(a|an|the|some|my|i like|i would like a) ', '', plain(e)), re.sub(r'\s*\(.*\)$', '', e.lower()), re.sub(r'^(a|an|the|some|my) ', '', re.sub(r'\s*\(.*\)$', '', e.lower()))]
    short = {}
    for e, v in have.items():
        for k in key(e)[:3]: short.setdefault(k, v)
    out = {}; X = json.loads((HERE / 'extras.json').read_text(encoding='utf-8'))
    for u in U:
        for l in u['lessons']:
            for it in l['items']:
                name = it[0].replace(NB, ' ')
                if name in X.get('NO_PIC', []): continue
                if name in X.get('PICTURES', {}): out[it[0]] = X['PICTURES'][name]; continue
                for k in key(it[1]):
                    if k in short: out[it[0]] = short[k][0][2]; break
    return out


def level_of(path, uid):
    lv = 'A1'
    for s in path:
        if isinstance(s, dict): lv = (re.match(r'[ABC][12]', s['part']) or [lv])[0]
        elif s == uid: return lv
    return lv


def derived(U, have):
    """Word meanings that a card already gives: "une poule | a hen" makes poule = hen, "gronder | to tell off" makes gronder = to tell off."""
    out = {}; key = lambda w: w.lower().replace('’', "'").replace("'", '')
    for u in U:
        for l in u['lessons']:
            for it in l['items']:
                m = re.fullmatch(r"(?:(?:un|une|le|la|les|des|du|se|de la|de l'|l'|s') ?)?([^\W\d_][\w'-]*)", it[0].replace('’', "'").rstrip('.!?… ' + NB))
                if not m or key(m[1]) in have or key(m[1]) in out: continue
                en = re.sub(r'\s*\(.*?\)', '', it[1]).rstrip('.!?… ').split(', ')[0].split('; ')[0]
                if en[:2] != 'I ': en = en[0].lower() + en[1:]
                out[key(m[1])] = re.sub(r'^(a|an|the|some) ', '', en)
    return out


def symbols(U, X, pics):
    """From A2 up: a card with no drawing gets the symbol of the first concrete word in its English, or none at all."""
    rows_ = [r.rsplit(' ', 1) for l in (HERE / 'symbols.txt').read_text(encoding='utf-8').splitlines() if l and l[0] != '#' for r in l.split('|')]
    def drawn(e):
        c = [f'{ord(ch):x}' for ch in e]; c = c if '200d' in c else [x for x in c if x != 'fe0f']; return (ROOT / 'pics' / ('-'.join(c) + '.svg')).exists()
    table = [(re.compile(r'(?<![\w])' + re.escape(k) + r'(?![\w])'), e) for k, e in rows_ if drawn(e)]; emoji, none = {}, []
    for u in U:
        if level_of(X['PATH'], u['id']) == 'A1': continue
        for l in u['lessons']:
            used = set()
            for it in l['items']:
                name = it[0].replace(NB, ' ')
                if it[0] in pics or name in X['NO_PIC'] or name in X['EMOJI']: continue
                en = re.sub(r'\(.*?\)', '', it[1].lower()); hit = next((e for r, e in table if e not in used and r.search(en)), None)
                if hit: emoji[name] = hit; used.add(hit)
                else: none.append(name)
    return emoji, none


def main():
    U = units(); C, pats = convs(); X = json.loads((HERE / 'extras.json').read_text(encoding='utf-8')); s = (HERE / 'machine.js').read_text(encoding='utf-8')
    keyed = lambda d: {fr(k): v for k, v in d.items()}
    X['GLUE'].update(derived(U, {k.lower().replace('’', "'").replace("'", '') for k in list(X['GLUE']) + list(X['WORDS'])}))
    # the app looks a word up without its apostrophe, and a card can end in "que…"
    X['GLUE'] = {k.replace('’', "'").replace("'", '').lower(): v for k, v in X['GLUE'].items()}
    for u in U:
        for l in u['lessons']:
            for it in l['items']:
                for w in it[0].lower().replace('’', "'").replace("'", '').split():
                    if w.endswith('…') and w[:-1] in X['GLUE']: X['GLUE'][w] = X['GLUE'][w[:-1]]
    pics = pictures(U); sym, none = symbols(U, X, pics); X['EMOJI'] = {**sym, **X['EMOJI']}; X['NO_PIC'] = X['NO_PIC'] + none
    data = dict(
        COURSE=[dict(id=u['id'], title=u['title'], en=u['en'], tip=u['tip'], lessons=u['lessons']) for u in U],
        PATH=X['PATH'], GLUE=X['GLUE'], EMOJI=keyed(X['EMOJI']), PICTURES=pics, NO_PIC=[fr(x) for x in X['NO_PIC']], HOOK=keyed(X['HOOK']),
        LESSON_TIPS={k: v for u in U for k, v in u['tips'].items()}, SPEAK_TIPS={u['id']: u['speak'] for u in U}, PATTERNS=X['PATTERNS'],
        DRILLS=[{k: fr(v) if k == 'frame' else v for k, v in d.items()} for d in X['DRILLS']], GRAMMAR=X['GRAMMAR'], MAKE=[[fr(a), b] + [[fr(z) for z in r] for r in rest] for a, b, *rest in X['MAKE']],
        CONVS=C, REPLY_PATTERNS=pats, WORDS=X['WORDS'], PRON={fr(k) if k[-1:] in '?!' else k: v for k, v in X['PRON'].items()}, PRON_LIKE=keyed(X['PRON_LIKE']), CANDO=X['CANDO'], ALSO=X['ALSO'], SENSE=X['SENSE'])
    for k, v in data.items():
        a = f'/*{{{k}}}*/'; assert s.count(a) == 1, k
        i = s.index(a); j = i + len(a); assert s[j:j + 2] in ('[]', '{}'), k
        rows_ = isinstance(v, (list, dict)) and k in ('COURSE', 'CONVS', 'DRILLS', 'MAKE', 'LESSON_TIPS', 'GRAMMAR')
        text = json.dumps(v, ensure_ascii=False, indent=1 if rows_ else None, separators=None if rows_ else (',', ':'))
        if k in ('COURSE', 'CONVS'): text = re.sub(r'\[\s+("(?:[^"\\]|\\.)*"(?:,\s+(?:"(?:[^"\\]|\\.)*"|\d+|\[\s*"(?:[^"\\]|\\.)*"(?:,\s+"(?:[^"\\]|\\.)*")*\s*\]))*)\s+\]', lambda m: '[' + re.sub(r'\s*\n\s*', ' ', m[1]) + ']', text)
        s = s[:i] + text + s[j + 2:]
    if OUT.exists():
        m = re.search(r'^const SMAP=(.*);$', OUT.read_text(encoding='utf-8'), re.M)
        if m: s = s.replace('const SMAP={};', 'const SMAP=' + m[1] + ';')
    n = sum(len(l['items']) for u in U for l in u['lessons']); mine = sum(1 for c in C for l in c['lines'] for _ in ([1] if l[0] == 'm' else l[1] if l[0] == 'c' else []))
    if '--check' in sys.argv:
        ok = OUT.exists() and OUT.read_text(encoding='utf-8') == s; print('up to date' if ok else 'lang/fr.js is out of date: run tools/french/build_fr.py'); return 0 if ok else 1
    new = OUT.with_suffix('.js.new'); new.write_bytes(s.encode('utf-8')); new.replace(OUT)
    print(json.dumps(dict(units=len(U), cards=n, conversations=len(C), replies=mine, replies_with_patterns=len(pats), pictures=len(pics), without=[it[0] for u in U for l in u['lessons'] for it in l['items'] if it[0] not in pics and it[0] not in data['NO_PIC'] and it[0] not in data['EMOJI']]), ensure_ascii=False)); return 0


if __name__ == '__main__': sys.exit(main())
