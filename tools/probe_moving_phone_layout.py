"""Private CSS probe; does not modify production or replace final-source verification."""
import http.server,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_moving_shopping_context import ROOT,Quiet,SETUP,ready,FOUNDATIONS_SEED,OUT
CSS='@media(max-height:660px){#stage .chat.lv-reviewed-cues{gap:4px!important}#stage .chat.lv-context-chat.lv-reviewed-cues .qc-role-visual{height:112px!important}#stage .chat.lv-context-chat.lv-reviewed-cues .lv-panel{padding:4px!important;margin:2px 0!important}#stage .chat.lv-context-chat.lv-reviewed-cues .lv-panel>p.lv-essential{margin:2px 0!important}}'
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
try:
 with sync_playwright() as w:
  b=w.chromium.launch(channel='chrome',headless=True);p=b.new_page(viewport={'width':320,'height':568});p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p);p.add_style_tag(content=CSS);p.evaluate(FOUNDATIONS_SEED)
  targets=p.evaluate("['cv28','cv5','cv12'].flatMap(owner=>CONV_BY[owner].all.filter(l=>['m','c'].includes(l.kind)).map(l=>({owner,id:l.id})))")
  for a in targets:
   p.evaluate(SETUP,a);p.wait_for_function("document.querySelector('#cin')||document.querySelector('[data-ch]')");p.wait_for_timeout(150);panel=p.locator('#msgs .lv-beat').last;im=(panel.locator('.qc-role-visual') if panel.locator('.qc-role-visual').count() else panel.locator('.lv-pics img').last).bounding_box();goals=p.locator('#lv-goals').bounding_box();assert im['y']>=goals['y']+goals['height']-2,dict(**a,image=im,goals=goals);p.screenshot(path=str(OUT/('probe-'+a['id'].replace(':','-')+'.png')))
  b.close();print('All36short-phone picture/role tops clear goals with private CSS probe.')
finally:s.shutdown()
