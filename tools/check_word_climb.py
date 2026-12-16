"""Words get harder, never easier. (1) In a lesson a new word is picked, then spelled with help, then written from nothing: the lessons
of the first 30 units, built four times over in every language. (2) From one review to the next it climbs: typed with its first letter
and length given, a gap in its phrase, typed or said, written from the audio; a right answer moves it up one step, a wrong one down.
(3) The hint is in view on a small phone and never shows the whole word. Run: python tools/check_word_climb.py"""
import http.server, json, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_moving_shopping_context import Quiet, ROOT, FOUNDATIONS_SEED
sys.stdout.reconfigure(encoding='utf-8')
LESSONS = r"""n=>{window.signInGate=()=>{};window.say=()=>{};window.maybeTour=()=>{};S.welcomed=true;S.toured=true;S.sound=true;personalise();const out=[];
 const R={mc_lt_en:0,mc_en_lt:0,listen:0,tiles:1,build:1,gaps:1,cloze:2,type:3,speak:3,dictate:4},ls=STEPS.filter(i=>UNIT_BY[i]&&!UNIT_BY[i].retire).slice(0,n).flatMap(u=>COURSE.find(x=>x.id===u).lessons.filter(l=>!l.conv&&!l.speak));let words=0;
 for(const l of ls){S.gateDay=today();buildSession(l.items,'lesson',l,undefined,true);const q=(Q?.queue||[]).slice();
  for(const it of l.items){const at=q.findIndex(e=>e.type==='intro'&&e.item===it);if(at<0)continue;words++;const c=q.slice(at+1).filter(e=>e.item===it&&!e.mixed).map(e=>e.type),r=c.map(t=>R[t]),hard=r.findIndex(x=>x>=3);
   if(hard===0||!r.slice(0,hard<0?r.length:hard).includes(1)||r.some((x,k)=>k&&x<r[k-1])||hard<0)out.push([it.lt,l.id,c.join(' ')]);}
  Q=null;l.items.forEach(i=>Object.assign(rec(i.id),{seen:true,intro:1,lvl:1,ok:3,bad:0,ivl:1,due:Date.now()+864e5,up:today()}));S.lessons[l.id]=1;S.lessonsDone=(S.lessonsDone||0)+1;}
 return {words,out}}"""
REVIEWS = r"""()=>{const its=ITEMS.filter(i=>taught(i)||1).slice(5,60),want=[['type:hint'],['cloze','type','cloze:ready'],['type','speak'],['type','speak','dictate']],bad=[];let n=0;
 for(let st=0;st<4;st++)for(const it of its)for(let k=0;k<6;k++){S.items[it.id]={seen:true,intro:1,lvl:Math.min(st+1,2),st,ok:4,bad:0,ivl:2,due:Date.now()-1,recD:'2000-01-01',fs:{s:3,d:5,t:Date.now()-3*864e5,day:'2000-01-01'}};const e=recallEx(it);n++;
  if(e.passage||e.functionReady)continue;const t=e.type+(e.hint?':hint':'');if(!want[st].includes(t))bad.push([it.lt,st,t]);}
 return {n,bad:bad.slice(0,8)}}"""
SHOW = r"""([id,st])=>{const it=BYID[id];S.items[id]={seen:true,intro:1,lvl:1,st,ok:3,bad:0,ivl:1,due:Date.now()-1,up:'2000-01-01',fs:{s:3,d:5,t:Date.now()-2*864e5,day:'2000-01-01'}};S.autoNext=false;S.sound=false;try{localStorage.removeItem(RESKEY)}catch(e){}
 startReview(false);Q.queue=[Object.assign(recallEx(it),{})];Q.idx=0;renderStep();}"""
def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    fails = []; words = 0; O = ROOT / 'output/word-climb'; O.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)
        def page(l, **v):
            p = b.new_context(service_workers='block', viewport=v or {'width': 390, 'height': 844}).new_page(); p.errs = []; p.on('pageerror', lambda e: p.errs.append(str(e)[:200]))
            p.goto(f'http://127.0.0.1:{srv.server_port}/?lang={l}&preview=1'); p.wait_for_function('window.gintarasReady'); p.wait_for_timeout(600); return p
        for l in ('lt', 'es', 'fr'):
            for rep in range(4):
                p = page(l); r = p.evaluate(LESSONS, 30); words += r['words']; fails += [f'{l} lesson: {x}' for x in r['out'][:6]]
                if p.errs: fails.append(f'{l} {p.errs[:2]}')
                p.context.close()
            p = page(l, width=320, height=568); p.evaluate(FOUNDATIONS_SEED); r = p.evaluate(REVIEWS); fails += [f'{l} review: {x}' for x in r['bad']]
            one, many = p.evaluate("()=>{const L=i=>[...i.lt].filter(c=>/\\p{L}/u.test(c)).length,ok=i=>{const e=contextualExercise({type:'type',item:i});return !e.passage&&!e.functionReady&&!window.WordamiWrittenPictures?.get(LANG.code,i.id)};return [ITEMS.find(i=>!i.lt.includes(' ')&&L(i)>=6&&ok(i)).id,ITEMS.find(i=>i.lt.split(' ').length===3&&L(i)>=12&&ok(i)).id]}")
            for k, i in enumerate((one, many)):
                p.evaluate(SHOW, [i, 0]); p.wait_for_timeout(400); p.screenshot(path=str(O / f'{l}-{k}.png'))
                s = p.evaluate("()=>{const h=document.querySelector('.hintline'),r=h?.getBoundingClientRect(),f=document.querySelector('#sheet .foot').getBoundingClientRect(),i=document.querySelector('#ans').getBoundingClientRect();return {hint:h?.textContent||'',top:r?.top,bottom:r?.bottom,ans:i.bottom,foot:f.top,wide:document.documentElement.scrollWidth>innerWidth,lt:Q.queue[0].item.lt,step:document.querySelector('#stage .eyebrow')?.textContent||'',letters:h?h.querySelectorAll('.hl').length:0}}")
                if not s['hint'] or s['lt'].replace(' ', '') == s['hint'].replace(' ', '') or s['letters'] < 3: fails.append(f'{l} hint {s}')
                if s['top'] is None or s['top'] < 0 or s['ans'] > s['foot'] + 1 or s['wide']: fails.append(f'{l} hint or box out of view at 320x568 {s}')
                if 'step 1 of 4' not in s['step'].lower(): fails.append(f'{l} step label {s["step"]}')
                steps = []
                for right in (True, False):
                    p.evaluate(SHOW, [i, 0 if right else 2]); p.wait_for_timeout(250)
                    if not right: p.evaluate("()=>{Q.queue=[{type:'type',item:Q.queue[0].item}];renderStep()}"); p.wait_for_timeout(200)
                    p.locator('#ans').fill(p.evaluate('Q.queue[0].item.lt') if right else 'zzzz'); p.evaluate('check()'); p.wait_for_timeout(250); steps.append(p.evaluate('id=>rec(id).st', i))
                if steps[0] != 1 or steps[1] != 1: fails.append(f'{l} {i}: right answer at step 0 -> {steps[0]}, miss at step 2 -> {steps[1]}')
            if p.errs: fails.append(f'{l} {p.errs[:2]}')
            p.context.close()
        b.close()
    srv.shutdown()
    for f in fails[:30]: print('FAIL', f)
    print(json.dumps({'passed': not fails, 'new_word_meetings': words, 'fails': len(fails)})); return 1 if fails else 0
if __name__ == '__main__': sys.exit(main())
