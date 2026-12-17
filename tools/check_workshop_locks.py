"""Workshops never hold anyone up (rule 5 of docs/COURSE-RULES.md). In every language, with the microphone blocked: a workshop is locked until
the units before it are done, then it opens, and so does the unit after it; Today offers it first, "Not now" goes on with the course, can be
undone, and asks again in a week; every speaking task can be saved for later, the workshop then counts for going on but never as done, and its
speaking waits in Say it later until it is done. Run: python tools/check_workshop_locks.py [--lang=es]"""
import http.server, json, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_answer_gap import Quiet, ROOT, PREP
from check_curriculum_migration import SEED
sys.stdout.reconfigure(encoding='utf-8')
DONE = """upto=>{for(const id of STEPS.slice(0,upto)){if(UNIT_BY[id]){creditUnit(id,{});unitItems(UNIT_BY[id]).forEach(i=>rec(i.id).intro=1);WordamiUnitSkills.entries(id).forEach(e=>S.lessons['unit-skill:'+e.activityId]=1);MINI.filter(m=>LESSON_BY[m.after].unit.id===id).forEach(m=>convState(m.id).done='2026-01-01')}if(CONV_BY[id])convState(id).done='2026-01-01'}Object.values(S.items).forEach(r=>r.due=Date.now()+9e9);save();renderAll()}"""
D = "[...document.querySelectorAll('dialog[open]')].pop()"
CLICK = "t=>{const b=[..." + D + ".querySelectorAll('button')].filter(b=>!b.disabled&&b.textContent.trim().startsWith(t));if(!b.length)return false;b[0].click();return true}"
def main():
    langs = next((a[7:].split(',') for a in sys.argv if a.startswith('--lang=')), ['lt', 'es', 'fr']); srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start(); fails = []; n = 0
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True, args=['--deny-permission-prompts'])
        for lang in langs:
            def ck(name, ok, more=''):
                nonlocal n; n += 1
                if not ok: fails.append(f'{lang}: {name} {more}')
            def page():
                p = b.new_context(service_workers='block', viewport={'width': 360, 'height': 740}).new_page(); p.errs = []; p.on('pageerror', lambda e: p.errs.append(str(e)[:200])); p.goto(f'http://127.0.0.1:{srv.server_port}/?lang={lang}&preview=1'); p.wait_for_function('window.gintarasReady&&window.WordamiCoursePath'); p.wait_for_timeout(600); p.evaluate(PREP); p.evaluate("()=>{document.querySelector('#welcome').hidden=true;document.body.style.overflow=''}"); return p
            p = page(); k = p.evaluate("()=>STEPS.findIndex(id=>WordamiCoursePath.isUnit(id))"); ws = p.evaluate('k=>STEPS[k].slice(7)', k); p.evaluate(DONE, k)
            nx = p.evaluate("k=>STEPS.slice(k).find(id=>UNIT_BY[id]||CONV_BY[id])", k); r = p.evaluate("([ws,nx])=>({ws:WordamiSkillsStudio.isOpen(ws),nx:stepUnlocked(nx),next:nextLesson()?.course,b2:document.querySelector('#btn-bite2').hidden?'':document.querySelector('#btn-bite2').textContent})", [ws, nx])
            ck('the workshop opens when the units before it are done', r['ws'], r); ck('what comes after it is open too', r['nx'], (nx, r)); ck('Today offers the workshop, with a way past it', r['next'] == 'course.' + ws and r['b2'].startswith('Not now'), r)
            p.locator('#btn-bite2').click(); p.wait_for_timeout(150); r = p.evaluate("()=>{const l=nextLesson();return {c:l?.course||null,u:l?.unit?.id||l?.conv||l?.application}}"); ck('"Not now" goes on with the course', not r['c'] and r['u'], r)
            p.locator('#toast-undo').click(); p.wait_for_timeout(100); ck('undo', p.evaluate("nextLesson()?.course") == 'course.' + ws); p.locator('#btn-bite2').click(); p.wait_for_timeout(100)
            ck('asked again after a week, not before', p.evaluate("ws=>{const at=S.courseLater['course.'+ws],out=[];S.courseLater['course.'+ws]=at-6*864e5;out.push(nextLesson()?.course||null);S.courseLater['course.'+ws]=at-8*864e5;out.push(nextLesson()?.course||null);return out}", ws) == [None, 'course.' + ws])
            ck('locked while a unit before it is not done', p.evaluate("([ws,k])=>{const u=STEPS.slice(0,k).filter(id=>UNIT_BY[id]&&!UNIT_BY[id].retire).pop(),keep=JSON.stringify(S.lessons);const id=STEPS[STEPS.indexOf('course.'+ws)-1];const c=JSON.stringify(S.convs);if(CONV_BY[id])delete S.convs[id];else UNIT_BY[u].lessons.forEach(l=>delete S.lessons[l.id]);const r=WordamiSkillsStudio.isOpen(ws)&&!(S.coursePathAccess||[]).includes('course.'+ws);S.lessons=JSON.parse(keep);S.convs=JSON.parse(c);return r}", [ws, k]) is False)
            ck('no page errors', not p.errs, p.errs[:2]); p.context.close()
            # everything done but the speaking, and no microphone
            p = page(); p.evaluate(DONE, p.evaluate('STEPS.length')); p.evaluate(SEED); p.evaluate("ws=>{const a='wordami.skills.v1.'+LANG.code,d=JSON.parse(localStorage.getItem(a));d.levels[ws].spoken={};localStorage.setItem(a,JSON.stringify(d));const c='wordami.interaction-practice.v1.'+LANG.code,i=JSON.parse(localStorage.getItem(c)||'null');if(i?.units){delete i.units[ws];localStorage.setItem(c,JSON.stringify(i))}S.welcomed=true;save()}", ws)
            p.reload(); p.wait_for_function('window.gintarasReady&&window.WordamiCoursePath'); p.wait_for_timeout(700); p.evaluate(PREP); p.evaluate("()=>{const w=document.querySelector('#welcome');if(w)w.hidden=true;document.body.style.overflow='';renderAll()}")
            pr = "ws=>WordamiSkillsStudio.progress(ws)"; ck('without its speaking a workshop is not done', not p.evaluate(pr, ws)['complete'] and not p.evaluate(pr, ws)['speakingLater'], p.evaluate(pr, ws)); p.evaluate('ws=>WordamiSkillsStudio.openUnit(ws)', ws); p.wait_for_timeout(150)
            ck('the speaking task opens', p.evaluate(CLICK, 'Say it your way')); p.evaluate(CLICK, 'Start recording'); p.wait_for_timeout(500); ck('it says the microphone is not available', 'icrophone access was unavailable' in p.evaluate(D + '.innerText'), p.evaluate(D + '.innerText')[:200])
            steps = []
            for j in range(4):
                ok = p.evaluate(CLICK, 'Save speaking for later'); p.wait_for_timeout(150); steps.append(ok)
            r = p.evaluate(pr, ws); ck('each speaking task can be saved for later', all(steps) and r['speakingLater'], (steps, r)); ck('it is still not counted as done', not r['complete'], r); ck('the workshop says what is left', 'Everything but the speaking is done' in p.evaluate(D + '.innerText'), p.evaluate(D + '.innerText')[:200]); wide = p.evaluate(D + '.scrollWidth-' + D + '.clientWidth'); ck('fits a small phone', wide <= 1, wide)
            p.evaluate(CLICK, 'Return to the course'); p.wait_for_timeout(150); r = p.evaluate("ws=>{renderAll();showView('practice');const n=nextLesson();return {next:n&&n.course||null,later:[...document.querySelectorAll('[data-later-ws]')].map(x=>x.dataset.laterWs),path:(document.getElementById('unit-course-'+ws.replaceAll('.','-'))||{}).innerText||''}}", ws); ck('Today goes on, and the speaking waits in Say it later', r['next'] != 'course.' + ws and r['later'] == [ws], r)
            p.evaluate("()=>document.querySelector('[data-later-ws]')?.click()"); p.wait_for_timeout(150); ck('from there the speaking can be done', p.evaluate(CLICK, 'Do the speaking now') and 'Start recording' in p.evaluate(D + '.innerText'))
            p.evaluate("ws=>{const a='wordami.skills.v1.'+LANG.code,d=JSON.parse(localStorage.getItem(a)),t=new Date().toISOString(),other=Object.keys(d.levels).find(k=>k!==ws&&d.levels[k].spoken?.production?.completedAt);d.levels[ws].spoken=JSON.parse(JSON.stringify(d.levels[other].spoken));localStorage.setItem(a,JSON.stringify(d));}", ws); ck('no page errors', not p.errs, p.errs[:2])
            p.reload(); p.wait_for_function('window.gintarasReady&&window.WordamiCoursePath'); p.wait_for_timeout(600); r = p.evaluate(pr, ws); ck('recorded speaking counts, what is left still waits', not r['complete'] and r['speakingLater'], r); p.context.close()
        b.close()
    srv.shutdown()
    for f in fails[:40]: print('FAIL', f)
    print(json.dumps({'passed': not fails, 'checks': n, 'fails': len(fails)})); return 1 if fails else 0
if __name__ == '__main__': sys.exit(main())
