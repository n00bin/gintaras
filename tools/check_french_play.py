"""Play every French conversation (both branches of each choice) and open every text on a small phone (320x568): no error, nothing
wider than the screen, every model reply counts, every text's answers work. Run: python tools/check_french_play.py [cv5 ...] [texts]"""
import http.server, json, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.stdout.reconfigure(encoding='utf-8')
from check_moving_shopping_context import Quiet, ROOT
SEED = """()=>{const now=Date.now(),base=()=>({lvl:3,ok:7,bad:1,ivl:7,due:now-86400000,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}});S.welcomed=true;S.toured=1;S.meAsked=1;S.seenVersion=APP_VERSION;S.sound=false;S.autoNext=false;S.repliesSeeded=1;S.me={g:'f',name:'Ava',from:'ca'};personalise();S.convs={};S.coursePathAccess=CONVS.map(c=>c.id);for(const i of ITEMS)S.items[i.id]={...base(),seen:true,intro:true,st:3};save();document.querySelector('#welcome').hidden=true}"""
WIDE = """()=>[...document.querySelectorAll('#stage *,dialog[open] *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>innerWidth+1&&getComputedStyle(e).position!=='fixed'&&!e.closest('.sr-only')}).slice(0,3).map(e=>e.className+': '+e.textContent.slice(0,50))"""


def main():
    only = [a for a in sys.argv[1:] if a[0] != '-']; bad = []; n = t = 0
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT))); threading.Thread(target=s.serve_forever, daemon=True).start()
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome')
        def page():
            p = b.new_context(service_workers='block', viewport={'width': 320, 'height': 568}).new_page(); p.er = []; p.on('pageerror', lambda e: p.er.append(str(e)[:200]))
            p.goto(f'http://127.0.0.1:{s.server_port}/?preview=1&lang=fr'); p.wait_for_function('window.gintarasReady', timeout=60000); p.wait_for_timeout(300); p.evaluate(SEED); return p
        p = page(); ids = p.evaluate('CONVS.map(c=>c.id)')
        for cid in [i for i in ids if not only or i in only]:
            for branch in (0, 1):
                p.close(); p = page(); p.evaluate("id=>startConv(id,'text')", cid)
                while True:
                    try: p.wait_for_function("document.querySelector('#stage .done')||document.querySelector('[data-ch]')||document.querySelector('#cin:not(:disabled)')", timeout=20000)
                    except Exception: bad.append(f'{cid}/{branch} stuck: ' + p.evaluate("(document.querySelector('#stage')||document.body).innerText.slice(0,200)")); break
                    if p.locator('#stage .done').count(): break
                    if p.locator('[data-ch]').count(): p.locator(f'[data-ch="{branch}"]').click(); p.wait_for_timeout(250); continue
                    p.wait_for_timeout(300); x = p.evaluate(WIDE)
                    if x: bad.append(f'{cid}: wider than the screen: {x}')
                    i, l = p.evaluate('[CV.i,CV.lines[CV.i].lt]'); p.locator('#cin').fill(l); p.locator('#cin').press('Enter'); n += 1
                    try: p.wait_for_function("i=>document.querySelector('#stage .done')||CV.i!==i", arg=i, timeout=9000)
                    except Exception: bad.append(f'{cid}: the model reply did not count: {l}'); break
                bad += [f'{cid}: {e}' for e in p.er]
        if not only or 'texts' in only:
            p.close(); p = page()
            for it in p.evaluate('window.WordamiGradedContent?WordamiGradedContent.items.map(i=>({id:i.id,a:i.questions.map(q=>q.options[q.answer])})):[]'):
                p.evaluate('id=>WordamiGraded.show(id)', it['id']); t += 1; x = p.evaluate(WIDE)
                if x: bad.append(f"{it['id']}: wider than the screen: {x}")
                for k, a in enumerate(it['a']): p.locator('dialog#graded .gr-q').nth(k).get_by_role('button', name=a, exact=True).click()
                score = p.evaluate("id=>(S.graded||{})[id]", it['id'])
                if it['a'] and score != len(it['a']): bad.append(f"{it['id']}: all right answers gave {score}")
            bad += p.er
        b.close()
    s.shutdown(); print('\n'.join(bad)); print(json.dumps({'passed': not bad, 'replies': n, 'texts': t})); return 1 if bad else 0


if __name__ == '__main__': sys.exit(main())
