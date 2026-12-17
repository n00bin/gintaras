"""The placement check does what it says. In every language, passing 1, 4, 12, 20 and 60 units (answered card by card): Continue opens the unit
it named, on the day and on the days after; the skipped words come back a few a day, asked before they are shown, with the New word card
after a miss; skipped activities and workshops are open but not waited for; going back a unit works, can be undone, and survives an older
copy from another device; someone stuck by the old version is put right; an ordinary learner's path is unchanged.
Run: python tools/check_placement.py [--lang=lt,es,fr] [--units=1,4,12,20,60] [--dir=SITE]"""
import http.server, json, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_answer_gap import Quiet, ROOT, PREP
sys.stdout.reconfigure(encoding='utf-8')
A = dict(a[2:].split('=', 1) for a in sys.argv[1:] if a.startswith('--') and '=' in a)
CLOCK = "()=>{const D=Date;window.__d=0;window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+window.__d*864e5)}static now(){return D.now()+window.__d*864e5}};}"
CARD = """right=>{const e=Q.queue[Q.idx],it=e.item,n=Q.place.passed.length;if(right){if(e.type==='cloze')Q.answer=e.word;else if(e.passage||e.functionReady)Q.answer=null;else Q.answer=['mc_lt_en','mc_en_lt','listen'].includes(e.type)?it:it.lt;
 if(Q.answer===null){Q.place.right++;Q.place.got[it.id]=true}else check();}else reveal(false,'',true);Q.idx++;renderStep();return [e.type,it.lt]}"""
TODAY = """d=>{window.__d=d;S.todayDate='';renderBite();const l=nextLesson(),t=s=>document.querySelector(s);return {due:dueItems().length,title:t('#bite-title').textContent,more:!t('#btn-bite2').hidden&&t('#btn-bite2').textContent,unit:l&&l.unit&&l.unit.id,other:l&&(l.conv||l.course||l.application)||null}}"""
def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=A.get('dir') or str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start(); fails = []; done = 0
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)
        def page(lang):
            p = b.new_context(service_workers='block', viewport={'width': 390, 'height': 844}).new_page(); p.errs = []; p.on('pageerror', lambda e: p.errs.append(str(e)[:200]))
            p.goto(f'http://127.0.0.1:{srv.server_port}/?lang={lang}&preview=1'); p.wait_for_function('window.gintarasReady'); p.wait_for_timeout(500); p.evaluate(CLOCK); p.evaluate(PREP); p.evaluate("()=>{const w=document.querySelector('#welcome');if(w)w.hidden=true;document.body.style.overflow='';save();renderAll()}"); return p
        for lang in A.get('lang', 'lt,es,fr').split(','):
            for n in map(int, A.get('units', '1,4,12,20,60').split(',')):
                p = page(lang); tag = f'{lang} {n} units'; done += 1
                def ck(name, ok, more=''):
                    if not ok: fails.append(f'{tag}: {name} {more}')
                p.evaluate('startPlace()'); g = 0; missed = None
                while p.evaluate("!!Q&&Q.mode==='place'&&Q.idx<Q.queue.length&&!document.querySelector('#stage .done')") and g < 900:
                    g += 1; k = p.evaluate('[Q.place.passed.length,Q.place.right,Q.idx]')
                    # one word of the last passed unit is missed: that unit still passes with 3 of 4
                    slip = k[0] == n - 1 and k[1] == 1 and missed is None
                    c = p.evaluate(CARD, k[0] < n and not slip)
                    if slip: missed = c[1]
                s = p.evaluate("()=>({text:document.querySelector('#stage').innerText,placed:S.placedTo,stop:STEPS[S.placedTo],name:UNIT_BY[STEPS[S.placedTo]]?.en})"); ck('passed the units answered right', f'{n} unit' in s['text'], s['text'][:120]); ck('names the start', s['name'] and 'You start at ' + s['name'] in s['text'], s)
                p.evaluate("document.querySelector('#btn-check').click()"); p.wait_for_timeout(150); t = p.evaluate(TODAY, 0)
                ck('Today offers the named unit', t['unit'] == s['stop'] and s['name'] in t['title'], t); ck('nothing due the same day', t['due'] == 0, t['due'])
                ck('the unit is open on the path', p.evaluate("u=>unitUnlocked(COURSE.indexOf(UNIT_BY[u]))&&!document.getElementById('unit-'+u)?.classList.contains('locked')", s['stop']))
                for d in (1, 2, 5):
                    t = p.evaluate(TODAY, d); ck(f'day {d}: a few words, not a flood', t['due'] <= 8 * d, t['due']); ck(f'day {d}: the named unit is still next and can be started', t['unit'] == s['stop'] and (t['due'] == 0 or t['more'] == 'Learn something new instead' or s['name'] in t['title']) or t['due'] >= 30, t)
                p.evaluate(TODAY, 0)
                bad = p.evaluate("()=>{const zone=STEPS.slice(0,S.placedTo),out=[];for(const id of zone){if(UNIT_BY[id])for(const e of WordamiUnitSkills.entries(id))if(!WordamiActivities.requirements(e.activityId).ready)out.push(e.activityId);if(WordamiCoursePath.isUnit(id)&&!stepUnlocked(id))out.push(id);}return out}")
                # a word missed in the check is taught before its activity opens, so the unit it belongs to may wait for it
                ck('skipped activities can be opened', len(bad) <= 1, bad[:4])
                # a skipped word: asked first; after a miss its New word card comes before it is asked again
                r = p.evaluate("""async m=>{window.__d=1;const w=dueItems();const first=w[0];startReview(false);const seen=[];let g=0,tgt=null;while(Q&&Q.idx<Q.queue.length&&g++<60){const e=Q.queue[Q.idx];if(e.item&&!tgt&&e.type!=='intro'&&!STEPLESS[e.type]&&rec(e.item.id).cred===1)tgt=e.item;
                  seen.push([e.type,e.item&&e.item.lt]);if(e.type==='intro'){rec(e.item.id).intro=1;rec(e.item.id).seen=true}else if(e.item&&!STEPLESS[e.type]){if(e.item===tgt&&!rec(tgt.id).bad)reveal(false,'',true);else if(e.type==='make'||!e.item)0;else{Q.answer=e.type==='cloze'?e.word:['mc_lt_en','mc_en_lt','listen'].includes(e.type)?e.item:e.item.lt;check();}}Q.idx++;renderStep();}
                  const t=tgt&&tgt.lt;try{quit()}catch(e){}Q=null;document.querySelectorAll('.league-pop,.gate,.levelup').forEach(x=>x.remove());window.__d=0;return {t,first:first&&first.lt,seen}}""", missed)
                mine = [x[0] for x in r['seen'] if x[1] == r['t']]
                ck('a skipped word is asked before it is shown', mine and mine[0] != 'intro', mine)
                ck('after a miss its New word card comes before it is asked again', len(mine) < 2 or 'intro' in mine[1:] and mine.index('intro') == 1, mine)
                other = [x[0] for x in r['seen'] if x[1] == missed]
                ck('a word missed in the check is taught first', missed and (not other or other[0] == 'intro'), (missed, other))
                ck('no page errors', not p.errs, p.errs[:2]); p.context.close()
            # going back, undo, another device, reload
            p = page(lang); tag = f'{lang} going back'; done += 1
            def ck(name, ok, more=''):
                if not ok: fails.append(f'{tag}: {name} {more}')
            p.evaluate("()=>{const us=STEPS.filter(id=>UNIT_BY[id]&&!UNIT_BY[id].retire).slice(0,7);const got={};us.slice(0,6).forEach(u=>unitItems(UNIT_BY[u]).slice(0,3).forEach(i=>got[i.id]=true));Q={mode:'place',queue:[],idx:0,total:24,place:{units:us,passed:us.slice(0,6),got}};window.__us=us;placeFinish();quit();}")
            p.wait_for_timeout(200); ck('the card asks', p.locator('#btn-placeback').is_visible()); old = p.evaluate('JSON.stringify(S)')
            p.locator('#btn-placeback').click(); p.wait_for_timeout(200)
            r = p.evaluate("()=>({start:nextLesson()?.unit?.id,want:__us[5],lessons:UNIT_BY[__us[5]].lessons.filter(l=>S.lessons[l.id]>0).length,left:unitItems(UNIT_BY[__us[5]]).filter(i=>S.items[i.id]).length,before:UNIT_BY[__us[4]].lessons.every(l=>S.lessons[l.id]>0)})")
            ck('one unit back, taught from the start', r['start'] == r['want'] and r['lessons'] == 0 and r['left'] == 0 and r['before'], r)
            m = p.evaluate("old=>{const a=JSON.parse(JSON.stringify(S)),b=JSON.parse(old),out={lessons:{...b.lessons,...a.lessons},items:{...b.items,...a.items},placedTo:Math.max(a.placedTo,b.placedTo)};placeMerge(a,b,out);return [STEPS[out.placedTo],UNIT_BY[__us[5]].lessons.some(l=>out.lessons[l.id]>0),unitItems(UNIT_BY[__us[5]]).some(i=>out.items[i.id]),UNIT_BY[__us[3]].lessons.every(l=>out.lessons[l.id]>0)]}", old)
            ck('an older copy from another device does not undo it', m[0] == r['want'] and not m[1] and not m[2] and m[3], m)
            p.locator('#toast-undo').click(); p.wait_for_timeout(200); ck('undo', p.evaluate('nextLesson()?.unit?.id===__us[6]'))
            p.locator('#btn-placeback').click(); p.wait_for_timeout(150); p.locator('#btn-placeback').click(); p.wait_for_timeout(150); ck('again, two units back', p.evaluate('nextLesson()?.unit?.id===__us[4]'))
            p.locator('#btn-placeok').click(); ck('the card goes when it is right', not p.locator('#place-card').is_visible())
            want = p.evaluate('__us[4]'); p.evaluate('save()'); p.reload(); p.wait_for_function('window.gintarasReady'); p.wait_for_timeout(700); ck('kept after a reload', p.evaluate('nextLesson()?.unit?.id') == want, p.evaluate('nextLesson()?.unit?.id')); ck('no page errors', not p.errs, p.errs[:2])
            # stuck by the old version: everything due at once, no marks
            tag = f'{lang} already stuck'; p.evaluate("""()=>{const us=STEPS.filter(id=>UNIT_BY[id]&&!UNIT_BY[id].retire).slice(0,13);S.items={};S.lessons={};us.slice(0,12).forEach(u=>creditUnit(u,{}));S.placedTo=STEPS.indexOf(us[12]);S.placeDone='2026-12-01';['placeFix','placeAt','placeOk'].forEach(k=>delete S[k]);const t=Date.now()-5*864e5;Object.values(S.items).forEach(r=>{r.due=t;delete r.cred});save();sessionStorage.setItem('want',us[12]);}""")
            p.reload(); p.wait_for_function('window.gintarasReady'); p.wait_for_timeout(700); r = p.evaluate("()=>({unit:nextLesson()?.unit?.id,want:sessionStorage.getItem('want'),due:dueItems().length,soon:practised().filter(i=>rec(i.id).due<Date.now()+864e5).length})"); ck('put right on opening', r['unit'] == r['want'] and r['due'] == 0 and r['soon'] <= 8, r)
            # someone who never took the check: "Use it" is still the next step of a finished unit
            tag = f'{lang} ordinary learner'; r = p.evaluate("()=>{const u=STEPS.find(id=>UNIT_BY[id]&&!UNIT_BY[id].retire&&WordamiUnitSkills.entries(id).length);S.items={};S.lessons={};['placedTo','placeDone','placeFix','placeAt'].forEach(k=>delete S[k]);for(const id of STEPS.slice(0,STEPS.indexOf(u)+1)){if(UNIT_BY[id]){creditUnit(id,{});unitItems(UNIT_BY[id]).forEach(i=>rec(i.id).intro=1);MINI.filter(c=>LESSON_BY[c.after].unit.id===id).forEach(c=>convState(c.id).done='2026-01-01')}if(CONV_BY[id])convState(id).done='2026-01-01';}const l=nextLesson();return {l:l&&(l.application||l.conv||l.course||l.id),u,marks:Object.values(S.items).some(r=>r.cred)}}"); ck('"Use it" still comes next', str(r['l']).startswith('a1.') and not r['marks'], r)
            p.context.close()
        b.close()
    srv.shutdown()
    for f in fails[:40]: print('FAIL', f)
    print(json.dumps({'passed': not fails, 'runs': done, 'fails': len(fails)})); return 1 if fails else 0
if __name__ == '__main__': sys.exit(main())
