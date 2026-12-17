"""The rules of docs/COURSE-RULES.md, checked on the whole path of every language, in path order: the ten steps come in order and each one has
taught its core words by its end; your own lines in conversations, the "Use it" activities and the workshops use nothing that was not taught
before; phrases bring few new words. What is still wrong today is listed in tools/course_rules_known.json, and the check fails when anything
NEW breaks a rule, so the list can only get shorter. Run: python tools/check_course_rules.py [--lang=lt] [--all] [--accept]  (--all prints every
break, --accept writes the list again: only for breaks the owner has agreed to)"""
import http.server, json, re, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_moving_shopping_context import Quiet, ROOT
sys.stdout.reconfigure(encoding='utf-8')
RULES = json.loads((ROOT / 'tools/course_rules.json').read_text(encoding='utf-8')); KNOWN = ROOT / 'tools/course_rules_known.json'
READ = r"""()=>{wordLvl('');const U=WordamiSkillsContent.units||WordamiSkillsContent.levels,rows=Object.fromEntries(WordamiCoursePath.units().map(r=>[r.id,r])),V=window.WordamiVocabularyContent||{},
 bare=w=>w.replace(/[«»"()„“”]/g,''),free=(w,c)=>!w||/\d/.test(w)||PERS.baseNames.includes(w)||properNoun(w[0].toUpperCase()+w.slice(1))||!!c&&nameVocs(c).has(w),cut=t=>LANG.code==='fr'?String(t).replace(/(^|[^\p{L}])(?:l|d|j|n|s|t|m|c|qu|jusqu|lorsqu|puisqu)['’](?=\p{L})/giu,'$1'):t,
 words=(t,c)=>[...new Set(ltWords(cut(t)).map(bare))].filter(w=>!free(w,c));
 return STEPS.map(id=>{if(UNIT_BY[id]){const u=UNIT_BY[id];if(u.retire&&!/^u0$/.test(id))return null;return {kind:'unit',id,name:u.en,retire:!!u.retire,lessons:u.lessons.filter(l=>!l.speak).map(l=>({id:l.id,title:l.title,items:l.items.map(i=>({id:i.id,lt:i.lt,en:i.en,words:ltWords(cut(i.lt)).map(bare)}))})),
   use:WordamiUnitSkills.entries(id).map(e=>({id:e.activityId,words:words((WordamiActivities.definition(e.activityId).requiredPhrases||[]).join(' '))})),minis:MINI.filter(c=>LESSON_BY[c.after].unit.id===id).map(c=>({id:c.id,name:c.title,after:c.after,words:words(c.all.filter(l=>l.kind==='m').map(l=>l.lt).join(' '),c)}))};}
  if(CONV_BY[id]){const c=CONV_BY[id];return {kind:'chat',id,name:c.title,words:words(c.all.filter(l=>l.kind==='m').map(l=>l.lt).join(' '),c),theirs:words(c.all.filter(l=>l.kind!=='m'&&l.lt).map(l=>l.lt).join(' '),c)};}
  if(rows[id]){const l=U.find(u=>u.id===rows[id].unitId);return {kind:'workshop',id,name:rows[id].title,band:rows[id].band,words:words([l.reading,l.listen,...(l.turns||[]).map(t=>t[0])].filter(Boolean).join(' ')),own:(V[rows[id].unitId]||[]).flatMap(v=>ltWords(cut(v.text)))};}return null}).filter(Boolean)}"""
def same(w, m):
    """another form of the same word: the same start, with only the ending changed"""
    return w == m or len(w) >= 4 and len(m) >= 4 and abs(len(m) - len(w)) <= 3 and m[:max(3, min(len(m), len(w)) - 3)] == w[:max(3, min(len(m), len(w)) - 3)]
class Met:
    """the words taught so far, with the unit each first came in; a word is known when it, or another form of it, was taught"""
    def __init__(self): self.at = {}; self.by = {}; self.memo = {}
    def add(self, w, k):
        if w not in self.at: self.at[w] = k; self.by.setdefault(w[:3], []).append(w)
    def since(self, w):
        return min((self.at[m] for m in self.by.get(w[:3], []) if same(w, m)), default=None)  # the first form of it that was taught, even when this form has a card of its own later
def steps_of(lang): return RULES.get('units', {}).get(lang, {})
def walk(path, lang, steps=None):
    """every break of a rule along this path: (rule, where, what)"""
    steps = steps if steps is not None else steps_of(lang); of = {u: int(s) for s, us in steps.items() for u in us}; met = Met(); out = []; first = met.at; pos = 0; high = 0; ends = {}
    for e in path:
        if e['kind'] == 'unit':
            pos += 1; s = of.get(e['id'])
            if s:
                if s < high: out.append(('steps in order', e['id'], f"{e['name']} is step {s} but comes after step {high}"))
                high = max(high, s); ends[s] = pos
            for l in e['lessons']:
                for i in l['items']:
                    for w in i['words']: met.add(w, pos)
                for m in e['minis']:
                    if m['after'] == l['id']:
                        bad = [w for w in m['words'] if w not in met.at]
                        if bad: out.append(('your chat lines are taught', m['id'], f"{m['name']}: {', '.join(bad[:6])}"))
            for a in e['use']:
                bad = [w for w in a['words'] if w not in met.at]
                if bad: out.append(('"Use it" is taught', a['id'], ', '.join(bad[:6])))
        elif e['kind'] == 'chat':
            bad = [w for w in e['words'] if w not in met.at]
            if bad: out.append(('your chat lines are taught', e['id'], f"{e['name']}: {', '.join(bad[:6])}"))
        else:
            bad = [w for w in e['words'] if met.since(w) is None and not any(same(w, o) for o in e['own'])]
            if len(bad) > len(e['words']) * .1: out.append(('workshops use what was taught', e['id'], f"{e['name']}: {len(bad)} of {len(e['words'])} words new ({', '.join(bad[:6])})"))
    for s, ws in RULES['core'].items():
        for en, forms in ws.items():
            f = forms.get(lang)
            if not f: out.append(('core words', f'{s}:{en}', f'"{en}" has no word listed')); continue
            at = min((first[x] for x in f.split('|') if x in first), default=None); end = ends.get(int(s))
            if at is None: out.append(('core words', f'{s}:{en}', f'"{en}" is never taught'))
            elif end is None: out.append(('core words', f'{s}:{en}', f'"{en}" is in unit {at}; step {s} has no units yet'))
            elif at > end: out.append(('core words', f'{s}:{en}', f'"{en}" comes in unit {at}, after step {s} ends (unit {end})'))
    return out
def read(langs):
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start(); out = {}
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)
        for lang in langs:
            p = b.new_context(service_workers='block').new_page(); p.goto(f'http://127.0.0.1:{srv.server_port}/?lang={lang}&preview=1'); p.wait_for_function('window.gintarasReady'); p.wait_for_timeout(700); out[lang] = p.evaluate(READ); p.context.close()
        b.close()
    srv.shutdown(); return out
def main():
    langs = next((a[7:].split(',') for a in sys.argv if a.startswith('--lang=')), ['lt', 'es', 'fr']); data = read(langs); old = json.loads(KNOWN.read_text(encoding='utf-8')) if KNOWN.exists() else {}; new = 0; now = {}
    for lang in langs:
        br = walk(data[lang], lang); keys = sorted({f'{r} | {w}' for r, w, _ in br}); now[lang] = keys; fresh = [b for b in br if f'{b[0]} | {b[1]}' not in set(old.get(lang, []))]; gone = len(set(old.get(lang, [])) - set(keys)); new += len(fresh)
        by = {}
        for r, _, _ in br: by[r] = by.get(r, 0) + 1
        print(f"{lang}: {len(br)} breaks " + ', '.join(f'{k} {v}' for k, v in by.items()) + (f' · {gone} fixed since the list was written' if gone else ''))
        for r, w, t in (br if '--all' in sys.argv else fresh)[:80]: print('  ', 'NEW ' if f'{r} | {w}' not in set(old.get(lang, [])) else '', f'[{r}] {w}: {t}', sep='')
    if '--accept' in sys.argv: KNOWN.write_text(json.dumps({**old, **now}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8'); print('list written'); return 0
    print(json.dumps({'passed': not new, 'new breaks': new})); return 1 if new else 0
if __name__ == '__main__': sys.exit(main())
