"""A word is never asked for right after it was shown or spoken. Plays whole lessons and reviews in every language, with right answers and
with every third answer missed, in long and short reviews, and reads what each card really showed: its words, its choices, its tiles, the
feedback and the praise. Fails when a card asks for something the card before it gave away. Also: a new word's cards are played from easy
to hard (a quick choice slipped in between two other cards aside), a missed word always comes back in this session or is due again within two days, and lessons stay a sensible length.
Run: python tools/check_answer_gap.py [--lang=lt,es,fr] [--lessons=N] [--dir=SITE]  (--dir measures another copy)"""
import collections, http.server, json, re, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_moving_shopping_context import Quiet, ROOT
sys.stdout.reconfigure(encoding='utf-8')
A = dict(a[2:].split('=', 1) for a in sys.argv[1:] if a.startswith('--') and '=' in a)
PREP = """()=>{let x=77;Math.random=()=>{x=(x*9301+49297)%233280;return x/233280};window.signInGate=()=>{};window.maybeTour=()=>{};window.__said=[];window.say=i=>{window.__said.push(i&&i.lt||'')};Object.assign(S,{welcomed:true,signinAsked:'x',toured:true,meAsked:1,me:{name:'Bob',g:'m'},autoNext:false,sound:true,selfRate:true,nameAsked:1});localStorage.setItem('gintaras.speak',JSON.stringify({mode:'aloud'}));personalise();
 window.__L=STEPS.filter(i=>UNIT_BY[i]&&!UNIT_BY[i].retire).slice(0,12).flatMap(u=>COURSE.find(x=>x.id===u).lessons.filter(l=>!l.conv&&!l.speak).map(l=>l.id));}"""
SEE = """()=>{const e=Q.queue[Q.idx],st=document.querySelector('#stage');return {idx:Q.idx,len:Q.queue.length,type:e.type,retry:!!e.retry,mixed:!!e.mixed,extra:!!e.extra,helped:!!e.helped,id:e.item?.id||null,en:e.item?.en||'',lt:e.item?.lt||'',word:e.word||'',text:[...st.querySelectorAll('*')].filter(x=>!x.children.length||x.matches('.opt,[lang]')).map(x=>x.innerText||'').join(' | ')}}"""
DO = """()=>{const e=Q.queue[Q.idx],it=e.item,b=document.querySelector('#btn-check');
 if(['type','dictate','speak'].includes(e.type)&&document.querySelector('#ans')){Q.answer=it.lt;check();return 1}
 if(e.type==='cloze'){Q.answer=e.word;check();return 1}
 if(['tiles','build','gaps'].includes(e.type)){document.querySelectorAll('#stage .lb').forEach(x=>x.value='x');Q.answer=it.lt;check();return 1}
 if(['mc_en_lt','mc_lt_en','listen'].includes(e.type)){Q.answer=it;check();return 1} if(e.type==='make'){Q.answer=e.sent.lt;check();return 1}
 if(e.type==='frame'){const d=persDrill(e.drill),o=[...document.querySelectorAll('.opt')];(o.find(x=>x.innerText.includes(d.ans))||o[0]).click();b.disabled=false;b.click();return 1} return 0}"""
AFTER = "()=>({foot:(document.querySelector('#fb-title')?.innerText||'').replace(/^No problem.*/,'')+' | '+(document.querySelector('#fb-ans')?.innerText||''),said:window.__said.splice(0)})"
NEXT = "()=>{const e=Q.queue[Q.idx];if(e.type==='intro'&&e.item){const r=rec(e.item.id);r.seen=true;r.intro=1}Q.idx++;renderStep()}"
CLEAR = "()=>{try{if(Q)quit()}catch(e){}Q=null;localStorage.removeItem(RESKEY);document.querySelectorAll('.league-pop,.gate,.levelup').forEach(x=>x.remove())}"
REVIEW = """([r,keep])=>{let k=0;practised().slice().forEach(i=>{const st=(k+r)%4;S.items[i.id]={seen:true,intro:1,lvl:1+(k+r)%3,st,ok:4,bad:0,ivl:st>2?9:2,due:k%997<0?0:Date.now()-1-((k*7919+r*31)%997)*1e6,up:'2000-01-01',recD:'2000-01-01',fs:{s:3,d:5,t:Date.now()-5*864e5,day:'2000-01-01'}};k++});S.drillDay=null;
 practised().slice().sort((a,b)=>rec(a.id).due-rec(b.id).due).slice(keep).forEach(i=>{rec(i.id).due=Date.now()+9e9});startReview(false);return !!Q&&Q.mode==='review'}"""
ASK = {'type', 'cloze', 'speak', 'dictate', 'tiles', 'build', 'gaps'}
RANK = {'mc_lt_en': 0, 'mc_en_lt': 0, 'listen': 0, 'tiles': 1, 'build': 1, 'gaps': 1, 'cloze': 2, 'type': 3, 'speak': 3, 'dictate': 4}
words = lambda t: re.findall(r"[^\W_]+(?:['’][^\W_]+)*", t.lower())
def has(text, target):
    b = words(target); n = len(b)
    return n > 0 and any((a := words(seg))[i:i + n] == b for seg in text.split(' | ') for i in range(len(words(seg)) - n + 1))
def play(p, kind, miss, seed, C, bad, tag):
    hist = []; order = collections.defaultdict(list); intro = set(); missed = {}; asked_after = set(); n = 0; last = None; stuck = 0
    while p.evaluate('!!Q&&Q.idx<Q.queue.length'):
        c = p.evaluate(SEE); key = (c['idx'], c['len'], c['type'], c['id']); stuck = stuck + 1 if key == last else 0; last = key
        if stuck > 3 or len(hist) > 160: bad.append(f'{tag}: stuck at {key}'); break
        if c['type'] == 'intro': intro.add(c['id'])
        if c['type'] in RANK: n += 1
        if c['id'] in missed: asked_after.add(c['id'])
        if c['type'] in RANK and c['id'] in intro and not c['retry'] and not c['mixed'] and not c['extra']: order[(c['id'], c['lt'])].append(c['type'])
        target = c['word'] if c['type'] == 'cloze' else c['lt']
        if c['type'] in ASK and target and not has(c['en'], target):
            d = next((i for i, h in enumerate(reversed(hist), 1) if has(h[1], target)), 0); C['asked'] += 1; C[f'gap {d}' if 0 < d < 4 else 'fine'] += 1
            if d == 1: bad.append(f'{tag}: "{target}" asked by {c["type"]}{" (again)" if c["retry"] else ""} straight after {hist[-1][0]}')
        wrong = miss and c['type'] in ASK and not c['retry'] and (c['idx'] * 7 + seed) % 3 == 0
        if wrong: p.evaluate("()=>reveal(false,'',true)"); missed[c['id']] = c['lt']; C['missed'] += 1
        else: p.evaluate(DO)
        a = p.evaluate(AFTER); text = ' | '.join([c['lt'], c['text'], a['foot']] + a['said'])
        if c['type'] in ('intro', 'tip', 'metip', 'revtip', 'maketip') and hist: hist[-1] = (hist[-1][0], hist[-1][1] + ' | ' + text)
        elif c['type'] not in ('intro', 'tip', 'metip', 'revtip', 'maketip', 'spkask', 'mesay'): hist.append(((c['type'], c['lt'][:30]), text))
        p.evaluate(NEXT)
    C['cards'] += n; C['sessions'] += 1
    for (i, lt), ts in order.items():
        if i in missed: continue
        rk = [RANK[t] for t in ts]
        if any(b < a for a, b in zip(rk, rk[1:])): bad.append(f'{tag}: "{lt}" got easier: {" ".join(ts)}')
    for i, lt in missed.items():
        if i not in asked_after and not p.evaluate('i=>rec(i).due<=Date.now()+2*864e5', i): bad.append(f'{tag}: missed "{lt}" does not come back')
    p.evaluate(CLEAR)
def main():
    site = A.get('dir') or str(ROOT); srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=site)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    fails = []; report = {}
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)
        for lang in A.get('lang', 'lt,es,fr').split(','):
            for miss in (False, True):
                p = b.new_context(service_workers='block', viewport={'width': 390, 'height': 800}).new_page(); errs = []; p.on('pageerror', lambda e: errs.append(str(e)[:200]))
                p.goto(f'http://127.0.0.1:{srv.server_port}/?lang={lang}&preview=1'); p.wait_for_function('window.gintarasReady'); p.wait_for_timeout(600); p.evaluate(PREP)
                for kind in ('lesson', 'review', 'short review'):
                    C = report.setdefault(f'{lang} {kind}{" with misses" if miss else ""}', collections.Counter())
                    for k, x in enumerate(p.evaluate('__L')[:int(A.get('lessons', 30))] if kind == 'lesson' else range(10)):
                        if kind == 'lesson':
                            p.evaluate("id=>{S.gateDay=today();const l=LESSON_BY[id];buildSession(l.items,'lesson',l)}", x); play(p, kind, miss, k, C, fails, f'{lang} {x}'); p.evaluate("id=>{S.lessons[id]=1;S.lessonsDone=(S.lessonsDone||0)+1}", x)
                        elif p.evaluate(REVIEW, [k, 10 if kind == 'review' else 1 + k % 4]): play(p, kind, miss, k, C, fails, f'{lang} {kind} {k}')
                        else: fails.append(f'{lang} {kind} {k}: no session')
                if errs: fails.append(f'{lang} page errors {errs[:2]}')
                p.context.close()
        b.close()
    srv.shutdown()
    for k, c in report.items(): print(k, dict(c), 'cards a session', round(c['cards'] / max(1, c['sessions']), 1))
    for f in fails[:40]: print('FAIL', f)
    print(json.dumps({'passed': not fails, 'fails': len(fails), 'asked': sum(c['asked'] for c in report.values()), 'given away on the card before': sum(c['gap 1'] for c in report.values())})); return 1 if fails else 0
if __name__ == '__main__': sys.exit(main())
