"""Read one no-partner Quick intention without mutating source."""
import http.server,threading,json
from functools import partial
from playwright.sync_api import sync_playwright
from check_moving_shopping_context import ROOT,Quiet,SETUP,ready,FOUNDATIONS_SEED,OUT
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
try:
 with sync_playwright() as w:
  b=w.chromium.launch(channel='chrome',headless=True);p=b.new_page(viewport={'width':320,'height':568});p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner='cv5',id='cv5:10',quick=True));p.locator('#cin').wait_for();print(json.dumps(p.evaluate("()=>({cue:CV.pictureCue,images:document.querySelectorAll('#msgs .lv-pics').length,msgs:document.querySelector('#msgs').innerText,prompt:document.querySelector('#turn .hint.big').innerText,hint:CV.card.me.hint,hintLv:CV.card.me.hintLv})"),ensure_ascii=False));p.screenshot(path=str(OUT/'outgoing-cue-probe.png'));b.close()
finally:s.shutdown()
