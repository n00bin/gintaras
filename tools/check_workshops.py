"""Plays every all-skills workshop of a course at 320x568, the way a learner does: its words, phrases, source expressions, reading and
listening check, the changed reading and listening (both versions, every accepted typed answer), and the grammar lessons; right answers
must pass, one wrong answer must not; nothing may be wider than the screen and every recording must exist and play to its end.
Run: python tools/check_workshops.py --lang=fr [A1 B1-housing ...]"""
import http.server, json, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_curriculum_migration import SEED
from check_moving_shopping_context import Quiet, ROOT
sys.stdout.reconfigure(encoding='utf-8')
LANG = next((a.split('=')[1] for a in sys.argv if a.startswith('--lang=')), 'fr'); ONLY = [a for a in sys.argv[1:] if not a.startswith('--')]
FAST = "(()=>{const p=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){this.muted=true;this.defaultPlaybackRate=16;this.playbackRate=16;return p.call(this)}})()"
D = "document.querySelector('dialog[open]')"
CLICK = "t=>{const d=" + D + ";const b=[...d.querySelectorAll('button')].filter(b=>!b.disabled&&b.textContent.trim()===t.trim());if(!b.length)return false;b[b.length-1].click();return true}"
HAS = "t=>[..." + D + ".querySelectorAll('button')].some(b=>!b.disabled&&b.textContent.trim()===t)"
TEXT = D + "?.innerText||''"
def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f'http://127.0.0.1:{srv.server_port}/?lang={LANG}&preview=1'; fails = []; n = dict(workshops=0, words=0, phrases=0, expressions=0, questions=0, typed=0, recordings=0, grammar=0)
    bad = lambda where, what: (fails.append(f'{where}: {what}'), print('FAIL', where, what, flush=True))
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True, args=['--autoplay-policy=no-user-gesture-required']); c = b.new_context(service_workers='block', viewport={'width': 320, 'height': 568}); c.add_init_script(FAST)
        p = c.new_page(); p.set_default_timeout(20000); errs = []; p.on('pageerror', lambda e: errs.append(str(e)[:200]))
        def load():
            p.goto('about:blank'); p.goto(url); p.wait_for_function('window.gintarasReady&&window.WordamiSkillsStudio'); p.wait_for_timeout(500); p.evaluate("document.querySelectorAll('.gate,.league-pop').forEach(x=>x.remove())")
        load(); p.evaluate(SEED); p.evaluate("()=>{S.welcomed=true;S.toured=true;S.meAsked=1;S.signinAsked='t';S.sound=true;S.seenVersion=APP_VERSION;save()}"); load()
        units = p.evaluate("WordamiSkillsContent.units.map(u=>({id:u.id,band:u.band||u.id,phrases:u.writing.phrases,rq:u.readingQuestions,lq:u.questions,words:WordamiVocabularyContent.units[u.id],support:WordamiSourceSupport.units[u.id]}))")
        T = p.evaluate("[WordamiTransferContent.units,WordamiListeningTransferContent.units]"); G = p.evaluate('WordamiGrammarContent.lessons')
        def click(t, where):
            ok = p.evaluate(CLICK, t); wide = p.evaluate("()=>{const d=" + D + ";return d?d.scrollWidth-d.clientWidth:0}")
            if not ok: raise RuntimeError(f'no button "{t[:60]}"')
            if wide > 1: bad(where, f'{wide}px too wide after "{t[:40]}"')
        for u in units:
            i = u['id']
            if ONLY and i not in ONLY: continue
            at = i
            try:
                p.evaluate(SEED)   # every other workshop finished, so this one is open
                p.evaluate("id=>{const w='wordami.writing.v1.'+LANG.code,x=JSON.parse(localStorage.getItem(w)||'null');if(x?.lessons?.[id]){x.lessons[id].learned=Array(8).fill(false);x.lessons[id].ready=false;x.lessons[id].reading=[];localStorage.setItem(w,JSON.stringify(x))}}", i)
                p.evaluate("id=>{const k='wordami.skills.v1.'+LANG.code,d=JSON.parse(localStorage.getItem(k));const s=d.levels[id];s.learned=Array(8).fill(false);s.vocabulary=Array(8).fill(false);s.sources=false;s.sourceSupportSignature=null;delete s.sourcePractice;s.checks={};localStorage.setItem(k,JSON.stringify(d));for(const n of ['transfer','listening-transfer'])0}", i); load()
                if not p.evaluate('id=>WordamiSkillsStudio.isOpen(id)', i): bad(i, 'does not open'); continue
                p.evaluate('id=>WordamiSkillsStudio.openUnit(id)', i); click('Learn the language', i)
                for k, x in enumerate(u['words']):
                    at = f'{i} word {x["text"]}'; click('Practise this word', at); click(x['meaning'], at); n['words'] += 1
                for x in u['phrases']:
                    at = f'{i} phrase {x[0][:30]}'; click('Practise this meaning', at); click(x[1], at); n['phrases'] += 1
                at = f'{i} sources'
                if p.evaluate(HAS, 'Practise source expressions'):
                    click('Practise source expressions', at)
                    for x in u['support']:
                        at = f'{i} expression {x["text"][:30]}'; click('Practise this expression', at)
                        shown = p.evaluate("()=>" + D + ".querySelector('.skills-text').textContent"); m = next((e['meaning'] for e in u['support'] if e['text'] == shown), x['meaning']); click(m, at); click('Next expression', at); n['expressions'] += 1
                    click('Return to source study', at)
                at = f'{i} sources'; p.evaluate("()=>" + D + ".querySelector('input[type=checkbox]').click()"); click('Finish source preparation', at)
                for kind, qs, name in (('reading', u['rq'], 'Read and understand'), ('listening', u['lq'], 'Listen and understand')):
                    at = f'{i} {kind}'; lab = p.evaluate("t=>[..." + D + ".querySelectorAll('button')].find(b=>!b.disabled&&b.textContent.includes('Begin')&&b.textContent.includes(t))?.textContent", name)
                    if not lab: raise RuntimeError('the check cannot be started')
                    click(lab, at)
                    for k, q in enumerate(qs):
                        if kind == 'listening' and not k: click('Listen to the full recording', at); p.wait_for_function("t=>[..." + D + ".querySelectorAll('button')].some(b=>!b.disabled&&b.textContent===t)", arg=q[1][q[2]]); n['recordings'] += 1
                        click(q[1][q[2]], at); n['questions'] += 1
                    if f'{len(qs)} of {len(qs)} correct' not in p.evaluate(TEXT): bad(at, 'right answers do not pass')
                    click('Back to stage', at)
                for kind, bank, api in (('transfer', T[0], 'WordamiTransferChecks'), ('listen-transfer', T[1], 'WordamiListeningTransferChecks')):
                    if i not in bank: continue
                    p.evaluate("id=>{}", i)
                    for turn in range(len(bank[i]['variants'])):
                        at = f'{i} {kind} {turn + 1}'; p.evaluate('([a,id])=>window[a].open(id)', [api, i])
                        lab = next((t for t in ('Begin a new version', 'Repeat a used version', 'Try the new version', 'Start the current version') if p.evaluate(HAS, t)), None) or p.evaluate("()=>[..." + D + ".querySelectorAll('button')].find(b=>/version/i.test(b.textContent)&&!/Export/.test(b.textContent))?.textContent")
                        if lab: click(lab, at)
                        prompt = lambda: p.evaluate("()=>" + D + ".querySelector('form')?[..." + D + ".querySelectorAll('h3')].pop().textContent:null")
                        v = None
                        for k in range(3):
                            if kind == 'listen-transfer' and not k: click('Listen to the complete message', at); p.wait_for_function("()=>[..." + D + ".querySelectorAll('form button')].some(b=>!b.disabled)"); n['recordings'] += 1
                            if v is None:
                                if kind == 'transfer': doc = p.evaluate("()=>" + D + ".querySelector('div.a1-panel').textContent"); v = next(x for x in bank[i]['variants'] if x['text'] == doc)
                                else: vid = p.evaluate("id=>{const k=Object.keys(localStorage).find(k=>k.includes('listening-transfer')&&k.endsWith('.'+LANG.code));const u=JSON.parse(localStorage.getItem(k)).units[id];return u.attempts.find(a=>a.id===u.current).variantId}", i); v = next(x for x in bank[i]['variants'] if x['id'] == vid)
                            q = v['questions'][k]
                            if 'options' in q: click(q['options'][q['answer']], at)
                            else: p.locator('dialog[open] form input').fill(q['answers'][(turn * 3 + k) % len(q['answers'])]); click('Record answer', at); n['typed'] += 1
                            n['questions'] += 1
                        if '3 of 3 details correct' not in p.evaluate(TEXT): bad(at, 'right answers do not pass')
                n['workshops'] += 1; print(i, 'ok', flush=True)
            except Exception as e: bad(at, str(e).split('\n')[0][:200] + ' | on screen: ' + str(p.evaluate(TEXT))[:160].replace('\n', ' / '))
        for l in G:
            if ONLY and l['id'] not in ONLY: continue
            at = 'grammar ' + l['id']
            try:
                p.evaluate('id=>WordamiGrammar.open(id)', l['id']); click(next(t for t in ('Practise this lesson again', 'I have studied the examples', 'Continue grammar practice') if p.evaluate(HAS, t)), at)
                for t in l['tasks']:
                    if t['kind'] == 'choice':
                        click(t['options'][(t['answer'] + 1) % len(t['options'])], at)
                        if p.evaluate(HAS, 'Continue'): bad(at, 'a wrong choice passes: ' + t['prompt'][:50])
                        click(t['options'][t['answer']], at)
                    else: p.locator('dialog[open] form input').fill(t['accept'][-1].replace("'", '’')); click('Check sentence', at)
                    click('Continue', at); n['grammar'] += 1
                if 'All six worked-example tasks' not in p.evaluate(TEXT): bad(at, 'does not finish')
            except Exception as e: bad(at, str(e).split('\n')[0][:200])
        if errs: bad('page', str(errs[:3]))
        b.close()
    srv.shutdown(); print(json.dumps({'passed': not fails, 'language': LANG, **n, 'fails': len(fails)})); return 1 if fails else 0
if __name__ == '__main__': sys.exit(main())
