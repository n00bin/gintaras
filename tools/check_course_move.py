"""Moving units never costs a learner anything. A learner on an older order of the course (tools/course_orders/<lang>-<version>.json) opens the
app on the new one: every finished lesson stays finished, everything that was open stays open, nothing they know is taught again, and the
course goes on at the first thing they have not done. Someone who skipped units with the placement check does not get them back, and starts
at something they have not skipped. An older copy of the same progress in the account changes nothing. Run: python tools/check_course_move.py"""
import http.server, json, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_answer_gap import Quiet, ROOT, PREP
from check_sync_words import STUB
sys.stdout.reconfigure(encoding='utf-8')
# builds the progress of a learner who followed the OLD order up to step n (placed: they skipped it with the check instead)
OLD = r"""([old,n,placed,sat={}])=>{const st=Object.assign({},S,{welcomed:true,toured:true,signinAsked:'x',meAsked:1,nameAsked:1,xp:900,lessonsDone:placed?0:30,items:{},lessons:{},convs:{},checks:{},seenVersion:APP_VERSION});['placedTo','placedSkip','placeAt','placeFix','placeDone','placeOk','coursePathAccess','courseLater'].forEach(k=>delete st[k]);
 const origin={u901:['u2','u36'],u902:['u2','u16']},oldUnit=l=>sat[l.id]||l.id.match(/^(u\d+)/)[1],day='2026-12-10',t=Date.now();const doneUnits=new Set(old.slice(0,n).filter(id=>/^u\d/.test(id)));
 COURSE.forEach(u=>u.lessons.forEach(l=>{const grouped=old.includes('u901'),from=grouped?u.id:l.speak?l.id.replace('-speak',''):oldUnit(l);if(!doneUnits.has(from))return;if(!grouped&&l.speak&&/^u90[12]$/.test(from))return;st.lessons[l.id]=1;if(!l.speak)l.items.forEach(i=>{st.items[i.id]=placed?{seen:true,lvl:1,cred:1,ok:0,bad:0,up:day,due:t+5*864e5}:{seen:true,intro:1,lvl:2,st:1,ok:4,bad:0,ivl:3,up:day,due:t+3*864e5,fs:{s:4,d:5,t:t-864e5,day}}})}));
 old.slice(0,n).forEach(id=>{if(/^cv/.test(id)&&!placed)st.convs[id]={done:day,text:day};if(/^u\d/.test(id)&&!placed&&window.WordamiUnitSkills)WordamiUnitSkills.entries(id).forEach(e=>st.lessons['unit-skill:'+e.activityId]=1)});
 if(placed){st.placedTo=n;st.placeDone=day;st.placeAt=t-9e8;st.placeFix='3.233'}st.coursePathOrder=old;st.coursePathSignature='an older order';return st}"""
def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start(); fails = []; n = 0
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)
        only = next((a[7:] for a in sys.argv if a.startswith('--only=')), '')
        for f in sorted((ROOT / 'tools/course_orders').glob(only + '*.json')):
            lang, ver = f.stem.split('-', 1); old = json.loads(f.read_text(encoding='utf-8')); sat = {}
            if isinstance(old, dict): old, sat = old['steps'], old['units']  # lessons that sat in another unit than their name says
            for at in (2, 4, 6, 9, 12, 14, 18, 22, 26, 30, 33, 38, 45, 52, 60, 80, 120, 200) if lang == 'lt' else (4, 9, 14, 22, 33, 45, 60, 120):
                for placed in (False, True):
                    for cloud in (False, True):
                        c = b.new_context(service_workers='block', viewport={'width': 390, 'height': 844}); n += 1; tag = f'{lang} from {ver}, step {at}{", placed" if placed else ""}{", older copy in the account" if cloud else ""}'
                        if cloud: c.add_init_script(STUB); c.route('**/*supabase.co/**', lambda r: r.abort())
                        p = c.new_page(); errs = []; p.on('pageerror', lambda e: errs.append(str(e)[:200])); url = f'http://127.0.0.1:{srv.server_port}/?lang={lang}&preview=1'
                        def ck(name, ok, more=''):
                            if not ok: fails.append(f'{tag}: {name} {more}')
                        p.goto(url); p.wait_for_function('window.gintarasReady&&window.WordamiCoursePath'); p.wait_for_timeout(500)
                        p.evaluate("([mk,a])=>{const st=eval('('+mk+')')(a);localStorage.setItem(KEY,JSON.stringify(st));localStorage.setItem('test.cloud',JSON.stringify(st));window.__wiped=true;sessionStorage.setItem('before',JSON.stringify({lessons:Object.keys(st.lessons),items:Object.keys(st.items),convs:Object.keys(st.convs)}))}", [OLD, [old, at, placed, sat]])
                        for visit in (1, 2):
                            p.goto('about:blank'); p.goto(url); p.wait_for_function('window.gintarasReady&&window.WordamiCoursePath'); p.wait_for_timeout(1500 if cloud else 600)
                        r = p.evaluate("""([old,at])=>{const B=JSON.parse(sessionStorage.getItem('before')||'null')||{lessons:[],items:[],convs:[]},l=nextLesson(),id=l&&(l.unit?l.unit.id:l.conv||l.course||l.application),u=l&&l.unit;
                          return {speakBack:!!(l&&l.speak&&u&&u.lessons.every(x=>x.speak||crowns(x.id)>0&&!x.id.startsWith(u.id))&&STEPS.slice(STEPS.indexOf(u.id)+1).some(x=>UNIT_BY[x]&&UNIT_BY[x].lessons.some(y=>!y.speak&&crowns(y.id)>0))),lost:B.lessons.filter(x=>!(S.lessons[x]>0)).length,forgot:B.items.filter(x=>!S.items[x]||!taught(BYID[x])).length,chats:B.convs.filter(x=>!convDone(x)).length,shut:old.slice(0,at+1).filter((x,k)=>STEPS.includes(x)&&!(/^course/.test(x)&&/^course/.test(old[k-1]))&&!stepUnlocked(x)),next:id,lesson:l&&l.id,again:!!(l&&l.id&&S.lessons[l.id]>0),open:u?lessonUnlocked(COURSE.indexOf(u),u.lessons.indexOf(l)):true,skipped:old.slice(0,at).includes(id),title:document.querySelector('#bite-title').textContent,behind:!!(S.courseBehind||[]).includes(id),added:STEPS.filter(x=>UNIT_BY[x]&&!old.includes(x)&&typeof RESHAPE!=='undefined'&&!RESHAPE[x]&&STEPS.indexOf(x)<Math.max(...old.slice(0,at).map(y=>STEPS.indexOf(y)))).length,listed:(document.querySelector('#catchup')?.hidden===false),placedTo:S.placedTo,due:dueItems().length,sig:S.coursePathSignature!=='an older order',before:B.lessons.length}}""", [old, at])
                        ck('on the new order', r['sig']); ck('every finished lesson stays finished', r['lost'] == 0 and r['before'] > 0, r); ck('no word is forgotten', r['forgot'] == 0, r['forgot']); ck('finished chats stay finished', r['chats'] == 0, r['chats'])
                        if not placed: ck('everything that was open stays open', not r['shut'], r['shut'][:5])
                        ck('goes on with something not done yet, and open', r['next'] and not r['again'] and r['open'], r)
                        if not placed: ck('units added behind them are offered, not put in their way', not r['behind'] and (not r['added'] or r['listed']), r)
                        if placed: ck('does not get a skipped unit back', not r['skipped'], r)
                        ck('not sent back to say old lessons aloud', not r['speakBack'], r)
                        ck('no page errors', not errs, errs[:2]); c.close()
        b.close()
    srv.shutdown()
    for f in fails[:40]: print('FAIL', f)
    print(json.dumps({'passed': not fails, 'runs': n, 'fails': len(fails)})); return 1 if fails else 0
if __name__ == '__main__': sys.exit(main())
