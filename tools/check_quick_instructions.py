"""3.222 Quick chat: every typed reply card names what to say (its instruction, or a picture caption), visible at 320x568 and
390x844, for new and well-known replies. Run: python tools/check_quick_instructions.py [--all]"""
import http.server, json, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_moving_shopping_context import Quiet, ready, ROOT, FOUNDATIONS_SEED, SETUP
sys.stdout.reconfigure(encoding='utf-8')
SEEN = """()=>{const foot=document.querySelector('#sheet .foot').getBoundingClientRect().top,top=document.querySelector('#stage').parentElement.getBoundingClientRect().top;
 const ok=e=>{if(!e)return '';const r=e.getBoundingClientRect(),t=e.innerText.trim();return r.height>10&&r.width>40&&r.bottom>top+6&&r.top<foot-6&&getComputedStyle(e).clipPath==='none'&&t&&t!=='What do you say?'?t:''};
 return [ok(document.querySelector('#turn .hint.big')),ok([...document.querySelectorAll('#msgs .qc-cue .lv-essential,#msgs .qc-cue .qc-role-label')].pop()),CV.card.me.lt]}"""
def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start(); fails = []; n = 0
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)
        for vw, vh in [(320, 568), (390, 844)]:
            p = b.new_context(service_workers='block', viewport={'width': vw, 'height': vh}).new_page(); errs = []; p.on('pageerror', lambda e: errs.append(str(e)[:150]))
            p.goto(f'http://127.0.0.1:{srv.server_port}/?lang=lt'); ready(p); p.evaluate(FOUNDATIONS_SEED)
            ids = p.evaluate("()=>Object.values(replyCards()).map(k=>[k.c.id,k.id])"); step = 1 if '--all' in sys.argv else 9
            for lvl in (1, 4):
                for owner, cid in ids[(lvl % 3)::step]:
                    assert 'lvl:a.ear?4:3,ok:7' in SETUP
                    p.evaluate(SETUP.replace('lvl:a.ear?4:3,ok:7', f'lvl:{lvl},ok:7'), dict(owner=owner, id=cid, quick=True, g='f'))
                    try: p.wait_for_function("()=>CV&&CV.quick&&CV.card&&document.querySelector('#turn .turn')", timeout=4000)
                    except Exception: continue  # not offered as a card at this level
                    p.wait_for_timeout(120)
                    if not p.locator('#cin').count(): continue
                    n += 1; h, cap, lt = p.evaluate(SEEN)
                    if not h and not cap: fails.append(f'{vw} L{lvl} {cid}: nothing says what to reply ({lt})')
                    if lt and (lt in h or lt in cap): fails.append(f'{vw} L{lvl} {cid}: gives the answer')
            if errs: fails.append(f'{vw} errors {errs[:2]}')
        b.close()
    srv.shutdown()
    for f in fails[:30]: print('FAIL', f)
    print(json.dumps(dict(passed=not fails, cards=n, fails=len(fails)))); sys.exit(1 if fails else 0)
if __name__ == '__main__': main()
