"""A listening card for a line with your name: the recording leaves the name out, so what it says is right, with or without the
name; something else is still wrong. Both languages. Run: python tools/check_dictate_name.py"""
import http.server, json, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_moving_shopping_context import Quiet, ready, ROOT, FOUNDATIONS_SEED
sys.stdout.reconfigure(encoding='utf-8')
def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    fails = []; n = 0
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)
        for lang in ('lt', 'es'):
            p = b.new_context(service_workers='block', viewport={'width': 320, 'height': 568}).new_page(); p.goto(f'http://127.0.0.1:{srv.server_port}/?lang={lang}'); ready(p); p.evaluate(FOUNDATIONS_SEED)
            ids = p.evaluate("()=>{S.me={g:'m',name:'Greg',from:'us'};personalise();return ITEMS.filter(i=>i.ht&&norm(i.ht)!==norm(i.lt)).map(i=>[i.id,i.lt,i.ht])}"); print(lang, ids)
            if not ids: fails.append(f'{lang}: no such card')
            for i, full, heard in ids:
                for typed, want in ((heard, True), (full, True), ('xx yy', False)):
                    p.evaluate("id=>{S.sound=true;S.autoNext=false;Q={mode:'review',queue:[{type:'dictate',item:BYID[id]}],idx:0,correct:0,total:1,items:[BYID[id]],lesson:null,answer:null,wrongOnce:{},barPct:0,knownBefore:0,crownsBefore:crownSnap(),missed:[],startedAt:Date.now()};document.querySelector('#sheet').hidden=false;renderStep()}", i)
                    p.locator('#ans').fill(typed); p.evaluate('()=>check()'); p.wait_for_timeout(250); n += 1
                    got = p.evaluate("()=>{const f=document.querySelector('#foot');return [f.className,f.innerText.slice(0,200)]}")
                    ok = 'good' in got[0].split()
                    if typed == heard: print('  ', typed, '->', got[1].replace('\n', ' | ')); p.screenshot(path=f'output/dictate-{lang}.png')
                    if ok != want: fails.append([i, typed, want, got])
        b.close()
    srv.shutdown()
    for f in fails: print('FAIL', f)
    print(json.dumps({'passed': not fails, 'judged': n})); return 1 if fails else 0
if __name__ == '__main__': sys.exit(main())
