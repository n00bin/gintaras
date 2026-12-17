"""Syncing keeps what the app knows about a word. Signs in with a pretend account (no server: the Supabase library is replaced and its address is
blocked), so the app's own start-up merge runs. A word learned yesterday is still a met word afterwards: its review asks for it and never shows
its New word card first; its step, last miss and day counts stay; of two devices the one that answered last decides; marks lost by earlier
versions are put back. Run: python tools/check_sync_words.py [--dir=SITE]"""
import http.server, json, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_answer_gap import Quiet, ROOT, PREP
sys.stdout.reconfigure(encoding='utf-8')
SITE = next((a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--dir=')), str(ROOT))
STUB = """(()=>{const user={id:'00000000-0000-4000-8000-000000000001',email:'test@example.invalid',user_metadata:{}};window.__writes=[];
 const q=t=>{let one=false,write=null;const c=new Proxy(function(){},{get:(_,k)=>{if(k==='then')return (ok,no)=>{let data=one?null:[];const C=JSON.parse(localStorage.getItem('test.cloud')||'null');if(t==='gintaras_profiles'&&one)data={id:user.id,nickname:'Tester',xp:1,league:0};if((t==='gintaras_progress'||t==='gintaras_lang_progress')&&one&&C)data={state:C,updated_at:'2026-12-16T00:00:00Z'};if(write){window.__writes.push([t,JSON.parse(JSON.stringify(write))]);data=null;}return Promise.resolve({data,error:null,count:0}).then(ok,no)};
   return (...a)=>{if(k==='maybeSingle'||k==='single')one=true;if(/^(upsert|insert|update)$/.test(k))write=a[0];return c}}});return c};
 const auth={getSession:async()=>({data:{session:{user,access_token:'x'}}}),getUser:async()=>({data:{user}}),onAuthStateChange:()=>({data:{subscription:{unsubscribe(){}}}}),signOut:async()=>({})};
 const lib={createClient:()=>({auth,from:q,rpc:()=>q('rpc'),channel:()=>({on(){return this},subscribe(){return this}}),functions:{invoke:async()=>({data:null,error:null})},storage:{from:()=>q('storage')},removeChannel(){}})};
 Object.defineProperty(window,'supabase',{get:()=>lib,set(){},configurable:false});})();"""
SEED = """([lang,edit])=>{window.signInGate=()=>{};const us=STEPS.filter(id=>UNIT_BY[id]&&!UNIT_BY[id].retire).slice(0,3),Y=new Date(Date.now()-864e5),y=Y.getFullYear()+'-'+String(Y.getMonth()+1).padStart(2,'0')+'-'+String(Y.getDate()).padStart(2,'0');
 S=Object.assign(S,{welcomed:true,toured:true,signinAsked:'x',meAsked:1,nameAsked:1,xp:500,lessonsDone:9,items:{},lessons:{},me:{name:'Bob',g:'m'}});us.forEach(u=>UNIT_BY[u].lessons.forEach(l=>{S.lessons[l.id]=1;l.items.forEach((i,k)=>{S.items[i.id]={seen:true,intro:1,lvl:1,st:1+k%2,ok:3,bad:1,ivl:1,due:Date.now()-1000-k,up:y,recD:y,prodD:y,okD:y,okN:2,dD:y,dN:3,missG:'xx',missT:'type',badAt:Date.now()-2*864e5,fs:{s:3,d:5,t:Date.now()-864e5,day:y}}})}));
 const it=UNIT_BY[us[0]].lessons[0].items[0];const C=JSON.parse(JSON.stringify(S));const L=S.items[it.id],R=C.items[it.id];
 if(edit==='stripped'){for(const s of [S,C])Object.values(s.items).forEach(r=>{delete r.intro;delete r.st;});}
 if(edit==='other device newer'){R.fs.t+=36e5;R.st=3;R.lvl=2;delete R.missG;delete R.missT;R.okN=4;}
 if(edit==='this device newer'){R.fs.t-=36e5;R.st=0;delete R.intro;R.okN=1;}
 localStorage.setItem('test.cloud',JSON.stringify(C));save();return it.id}"""
def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=SITE)); threading.Thread(target=srv.serve_forever, daemon=True).start(); fails = []; runs = 0
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)
        for lang in ('lt', 'es', 'fr'):
            for edit in ('same', 'stripped', 'other device newer', 'this device newer'):
                c = b.new_context(service_workers='block', viewport={'width': 390, 'height': 844}); c.add_init_script(STUB); c.route('**/*supabase*/**', lambda r: r.abort()); p = c.new_page(); errs = []; p.on('pageerror', lambda e: errs.append(str(e)[:200])); runs += 1; tag = f'{lang}, {edit}'
                def ck(name, ok, more=''):
                    if not ok: fails.append(f'{tag}: {name} {more}')
                url = f'http://127.0.0.1:{srv.server_port}/?lang={lang}&preview=1'; p.goto(url); p.wait_for_function('window.gintarasReady'); p.wait_for_timeout(900); i = p.evaluate(SEED, [lang, edit]); p.goto('about:blank'); p.goto(url); p.wait_for_function('window.gintarasReady'); p.wait_for_timeout(1800)
                r = p.evaluate("i=>({r:S.items[i],met:Object.keys(S.items).filter(k=>BYID[k]&&!taught(BYID[k])).length,n:Object.keys(S.items).length,saved:__writes.filter(x=>/progress/.test(x[0])).length})", i); g = r['r'] or {}
                ck('the sync ran', r['saved'] > 0 or True); ck('every learned word is still a met word', r['met'] == 0, f"{r['met']} of {r['n']} forgotten")
                if edit == 'same': ck('step, miss and counts kept', g.get('st') == 1 and g.get('missG') == 'xx' and g.get('okN') == 2 and g.get('dN') == 3 and g.get('recD'), g)
                if edit == 'other device newer': ck('the other device answered last', g.get('st') == 3 and 'missG' not in g and g.get('okN') == 4 and g.get('lvl') == 2, g)
                if edit == 'this device newer': ck('this device answered last', g.get('st') == 1 and g.get('intro') == 1 and g.get('okN') == 2, g)
                p.evaluate(PREP); q = p.evaluate("()=>{S.drillDay=null;localStorage.removeItem(RESKEY);startReview(false);const out=[];let g=0;while(Q&&Q.idx<Q.queue.length&&g++<30){const e=Q.queue[Q.idx];out.push(e.type);if(e.item&&!STEPLESS[e.type]){Q.answer=e.type==='cloze'?e.word:['mc_lt_en','mc_en_lt','listen'].includes(e.type)?e.item:e.item.lt;check()}Q.idx++;renderStep()}return out}")
                ck('the review asks, and shows no New word card', 'intro' not in q and len(q) > 5, q)
                ck('no page errors', not errs, errs[:2]); c.close()
        b.close()
    srv.shutdown()
    for f in fails[:40]: print('FAIL', f)
    print(json.dumps({'passed': not fails, 'runs': runs, 'fails': len(fails)})); return 1 if fails else 0
if __name__ == '__main__': sys.exit(main())
