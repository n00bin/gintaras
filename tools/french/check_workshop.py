"""Checks a French workshop file against its Spanish template: the same pieces in the same shape, real French, and every quoted word
present in the text it belongs to. Run: python tools/french/check_workshop.py tools/french/workshops/A1.json [...]  (no file: all)"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent / 'workshops'
SPANISH = re.compile(r"[¿¡ñ]|\b(Mexic\w*|México|pesos?|Mariana|usted|Spanish|español\w*|Lithuanian|Vilnius|Rasa)\b", re.I)
FIXED = {'id', 'band', 'answer', 'kind', 'key', 'range', 'version', 'sourceUnits', 'phraseNumbers'}   # same value as the template

def fold(s): return re.sub(r'\s+', ' ', s.replace(' ', ' ').replace(' ', ' ').replace('’', "'")).lower().strip()

def check(path):
    o = json.loads(path.read_text(encoding='utf-8')); t = json.loads((HERE / 'template' / path.name).read_text(encoding='utf-8')); bad = []
    def same(a, b, at):
        if type(a) is not type(b): bad.append(f'{at}: should be {type(b).__name__}'); return
        if isinstance(b, dict):
            if set(a) - {'voice'} != set(b) - {'voice'}: bad.append(f'{at}: pieces differ, missing {sorted(set(b) - set(a))}, extra {sorted(set(a) - set(b))}')
            for k in b:
                if k in a:
                    if k in FIXED and k not in ('answer',) and a[k] != b[k]: bad.append(f'{at}.{k}: must stay {b[k]!r}')
                    else: same(a[k], b[k], f'{at}.{k}')
        elif isinstance(b, list):
            # these may have another number of entries (words to explain, accepted answers); everything else keeps its count
            free = at.endswith(('.support', '.answers', '.lines', '.accept', '.sections'))
            if not free and len(a) != len(b): bad.append(f'{at}: {len(a)} entries, the template has {len(b)}')
            if free and not a: bad.append(f'{at}: empty')
            for i, x in enumerate(a):
                if b: same(x, b[min(i, len(b) - 1)], f'{at}[{i}]')
        elif isinstance(b, str):
            if not a.strip(): bad.append(f'{at}: empty')
            if b.startswith('=') and a != b: bad.append(f'{at}: must stay {b!r}')
            m = SPANISH.search(a)
            if m: bad.append(f'{at}: "{m[0]}" in "{a[:70]}"')
            if '—' in a: bad.append(f'{at}: em dash')
    same(o, t, path.stem)
    for at, q in walk(o, path.stem):   # every question: the answer exists, no option twice
        ops, ans = q
        if not (isinstance(ans, int) and 0 <= ans < len(ops)): bad.append(f'{at}: answer {ans} is not one of the options')
        if len({fold(x) for x in ops}) != len(ops): bad.append(f'{at}: an option is there twice')
    s = o['skills']; w = s.get('writing', {}); g = lambda x: w.get(x[9:], '') if isinstance(x, str) and x.startswith('=writing.') else x
    src = fold(' '.join([g(s.get('reading') or ''), s.get('listen') or ''] + [x[0] for x in w.get('phrases', []) + s.get('turns', []) + (s.get('strategies') or [])] + [x[1] for x in w.get('sources', [])]))
    for v in (o.get('vocabulary') or []):
        if fold(v['text']) not in src: bad.append(f'vocabulary: "{v["text"]}" is not in the texts')
    for v in (o.get('support') or []):
        if fold(v['text']) not in fold(v['context']): bad.append(f'support: "{v["text"]}" is not in its sentence "{v["context"]}"')
        if fold(v['context']) not in src: bad.append(f'support: the sentence "{v["context"]}" is not in the texts')
    for k, p in (o.get('preparation') or {}).items():
        if 'lines' in p and 'model' in p and fold(' '.join(x['text'] for x in p['lines'])) != fold(p['model']): bad.append(f'preparation {k}: the model is not its lines joined')
        n = len(p.get('model', '').split()); r = p.get('range')
        if r and not r[0] <= n <= r[1]: bad.append(f'preparation {k}: model has {n} words, range {r}')
    return bad

def walk(x, at):
    if isinstance(x, dict):
        if isinstance(x.get('options'), list) and 'answer' in x: yield at, (x['options'], x['answer'])
        for k, v in x.items(): yield from walk(v, f'{at}.{k}')
    elif isinstance(x, list):
        if len(x) == 3 and isinstance(x[0], str) and isinstance(x[1], list) and isinstance(x[2], int): yield at, (x[1], x[2])
        for i, v in enumerate(x): yield from walk(v, f'{at}[{i}]')

if __name__ == '__main__':
    files = [Path(a) for a in sys.argv[1:]] or sorted(HERE.glob('*.json')); n = 0
    for f in files:
        b = check(f); n += len(b); print(f.stem, 'no problems' if not b else f'{len(b)} problems')
        for x in b[:60]: print('  ', x)
    print(f'{len(files)} workshops, {n} problems'); sys.exit(1 if n else 0)
