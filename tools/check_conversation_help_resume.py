"""Real overdue-memory control: revealed/English-aided replies cannot become recall on reload."""
import http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_reference_navigation import ready
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/('output/stairwell-story-'+RELEASE);OUT.mkdir(exist_ok=True,parents=True)
SETUP="""g=>{S.me={g};personalise();const c=CONV_BY.cv0,K=cvKeys(c),id='u1a-2:4',now=Date.now();S.items[id]={seen:true,intro:true,lvl:3,ok:7,bad:1,st:3,ivl:7,due:now-86400000,okD:'2026-11-20',okN:0,fs:{s:7,d:4,t:now-7*86400000,day:'2026-11-20'}};save();startConv(c.id,'text',null,{id:c.id,mode:'text',i:9,lines:c.lines.map(l=>K.r.get(l)),mistakes:0,turns:3,heard:0,peeks:0,played:[],startedAt:now});return JSON.stringify(S.items[id]);}"""
def main():
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    reports=[]
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        for g in ['m','f']:
          for mode in ['automatic','english','control']:
            c=browser.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);before=p.evaluate(SETUP,g)
            p.locator('#cin').wait_for(state='visible')
            assert p.evaluate('replyParts("Prašau!").map(p=>p.item.id).includes("u1a-2:4")')
            if mode=='automatic':
                for _ in range(2):
                    p.locator('#cin').fill('nesąmonė');p.locator('#btn-check').click();p.wait_for_timeout(500)
                assert p.locator('#cshow').is_visible()
                assert p.evaluate('cvSaved().support["cv0:9"].answer')
            elif mode=='english':
                p.locator('#turn [data-prompt]').click();assert p.evaluate('cvSaved().support["cv0:9"].english')
            if mode!='control':
                p.reload();ready(p);p.evaluate("startConv('cv0','text',null,cvSaved())");p.locator('#cin').wait_for(state='visible')
                assert p.locator('#cshow' if mode=='automatic' else '#turn [data-pen]').is_visible()
                assert p.evaluate('JSON.stringify(S.items["u1a-2:4"])')==before
            p.locator('#cin').fill('Prašau!');p.locator('#btn-check').click()
            p.wait_for_function('CV.played.some(p=>p.ln.id==="cv0:9")')
            after=p.evaluate('JSON.stringify(S.items["u1a-2:4"])');credit=p.evaluate('CV.played.find(p=>p.ln.id==="cv0:9").res')
            if mode=='control':
                assert before!=after and credit is True
                assert p.evaluate('S.items["u1a-2:4"].due>Date.now()&&S.items["u1a-2:4"].fs.t>Date.now()-60000')
            elif mode=='automatic' and p.evaluate('APP_VERSION>=222'):
                b,a=json.loads(before),json.loads(after)
                assert a['lvl']==b['lvl']-1 and a['bad']==b['bad']+1 and a['fs']['s']<b['fs']['s'] and credit is False
            else:assert before==after and credit is False
            assert not errors,errors
            reports.append({'gender':g,'mode':mode,'memory_unchanged':before==after,'recall_credit':credit,'before':json.loads(before),'after':json.loads(after)})
            c.close()
        browser.close()
    finally:server.shutdown()
    result={'passed':True,'release':RELEASE,'cases':reports,'scope':'Valid overdue memory with explicit FSRS state; real typed UI, two actual wrong submissions or requested English, actual reload/resume, and no-help positive controls. Actual mistakes retain the existing failure update; requested English alone does not promote memory. No scheduler formula changes.'}
    (OUT/'help-resume-verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8');print(json.dumps({'passed':True,'english_only_memory_unchanged':2,'automatic_miss_failure_retained':2,'unaided_controls_advanced_due_date':2}))
if __name__=='__main__':main()
