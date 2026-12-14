"""Require the actual story cue to remain visible beside the default written response."""
import http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet
from check_reference_navigation import ready
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/'output/stairwell-story-3.145'
def main():
  server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start();cases=[]
  try:
    with sync_playwright() as w:
      browser=w.chromium.launch(channel='chrome',headless=True)
      for width,height in [(390,844),(360,740)]:
       c=browser.new_context(service_workers='block',viewport={'width':width,'height':height});p=c.new_page();p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
       p.evaluate("()=>{S.me={g:'f'};personalise();const c=CONV_BY.cv0,K=cvKeys(c);startConv(c.id,'text',null,{id:c.id,mode:'text',i:6,lines:c.lines.map(l=>K.r.get(l)),mistakes:0,turns:2,heard:0,peeks:0,played:[],startedAt:Date.now()});}")
       p.locator('#cin').wait_for(state='visible');p.wait_for_timeout(500)
       image=p.locator('#msgs .lv-beat .lv-pics img').last.bounding_box();goals=p.locator('#lv-goals').bounding_box()
       p.screenshot(path=str(OUT/f'compact-{width}x{height}.png'))
       case={'width':width,'height':height,'picture':image,'goals':goals};cases.append(case)
       assert image['y']>=goals['y']+goals['height']-2,case
       assert p.evaluate('document.querySelector("#stage").scrollWidth<=document.querySelector("#stage").clientWidth+1')
       assert not p.locator('.cv-letter-keys').evaluate('(d)=>d.open')
       p.locator('.cv-letter-keys summary').click();p.locator('#turn [data-k="ą"]').click();assert p.locator('#cin').input_value()=='ą'
       c.close()
      browser.close()
  finally:server.shutdown()
  (OUT/'viewport-verification.json').write_text(json.dumps({'passed':True,'cases':cases,'scope':'Headless mobile viewports with browser keyboard closed; real on-device keyboard layout remains untested.'},indent=2)+'\n',encoding='utf8');print(json.dumps(cases))
if __name__=='__main__':main()
