"""Read the supported offline Quick completion, without changing production."""
import http.server,threading,json
from functools import partial
from playwright.sync_api import sync_playwright
from check_moving_shopping_context import ROOT,Quiet,SETUP,ready,FOUNDATIONS_SEED
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
try:
 with sync_playwright() as w:
  b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context();p=c.new_page();p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller');p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner='cv5',id='cv5:10',quick=True));p.locator('#cin').wait_for();p.locator('[data-prompt]').click();p.locator('#cin').fill('Kortelė — nebaigtas klausimas');before=p.evaluate('JSON.parse(JSON.stringify(S.items))');c.set_offline(True);p.reload();ready(p);p.evaluate('showView("practice");renderQuick();startQuick(false,true)');p.locator('#cin').wait_for();print(json.dumps(p.evaluate("()=>({saved:qcSaved(),pending:CV.pendingAttempts,support:CV.support,draft:document.querySelector('#cin').value})"),ensure_ascii=False));p.locator('#cin').fill('Ar galima mokėti kortele?');p.locator('#btn-check').click();p.wait_for_function('CV.played.length>0');print(json.dumps(p.evaluate("before=>({played:CV.played.map(r=>({res:r.res,said:r.said,matched:r.matched})),changed:ITEMS.filter(i=>JSON.stringify(before[i.id])!==JSON.stringify(S.items[i.id])).map(i=>({id:i.id,old:before[i.id],current:S.items[i.id]}))})",before),ensure_ascii=False));b.close()
finally:s.shutdown()
