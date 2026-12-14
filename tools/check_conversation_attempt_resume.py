"""Real story reply: incomplete errors and feedback-window commits survive reload."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/('output/conversation-attempt-'+RELEASE);OUT.mkdir(exist_ok=True,parents=True)
SETUP="""()=>{const now=Date.now(),c=CONV_BY.cv0,K=cvKeys(c);S.sound=false;S.autoNext=false;for(const i of ITEMS)S.items[i.id]={seen:true,intro:true,lvl:3,ok:7,bad:1,st:3,ivl:7,due:now-86400000,okD:'2000-01-01',okN:0,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}};save();startConv(c.id,'text',null,{id:c.id,mode:'text',i:9,lines:c.lines.map(l=>K.r.get(l)),mistakes:0,turns:3,heard:0,peeks:0,played:[],startedAt:now});}"""
def snap(p):return p.evaluate("({word:structuredClone(S.items['u1a-2:4']),mistakes:CV.mistakes,played:CV.played.filter(x=>x.ln.id==='cv0:9').map(x=>x.res),logs:reviewLogSince(0).filter(x=>x[0]==='u1a-2:4'),saved:cvSaved()})")
def resume(p):
    p.reload();ready(p);p.evaluate("startConv('cv0','text',null,cvSaved())")
def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['index.html','sw.js']};reports=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        for mode in ['wrong-control','wrong-reload','draft-reload','accepted-window-reload','unaided-control']:
            print('Checking '+mode,flush=True)
            c=browser.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP);p.locator('#cin').wait_for()
            before=snap(p)
            if mode.startswith('wrong') or mode=='accepted-window-reload':
                p.locator('#cin').fill('nesąmonė');p.locator('#btn-check').click();assert snap(p)['mistakes']==1
            elif mode=='draft-reload':p.locator('#cin').fill('My unfinished reply')
            if mode in ['wrong-reload','draft-reload']:
                resume(p);p.locator('#cin').wait_for()
                assert snap(p)['mistakes']==(1 if mode=='wrong-reload' else 0),'Reload erased first miss'
                assert p.locator('#cin').input_value()==('nesąmonė' if mode=='wrong-reload' else 'My unfinished reply'),'Reload erased draft'
            p.locator('#cin').fill('Prasau!' if mode=='accepted-window-reload' else 'Prašau!');p.locator('#btn-check').click()
            accepted=snap(p)
            if mode=='accepted-window-reload':
                assert accepted['word']['bad']==before['word']['bad']+1
                resume(p)
                assert p.evaluate("CV.i>9"),'Accepted feedback window resumed the already graded reply'
                assert snap(p)['word']==accepted['word'],'Accepted receipt outlived the word update'
                assert snap(p)['logs']==accepted['logs'],'Accepted receipt outlived the review log'
            else:p.wait_for_function("CV.played.some(x=>x.ln.id==='cv0:9')")
            after=snap(p);wrong=mode.startswith('wrong') or mode=='accepted-window-reload'
            assert after['word']['bad']==before['word']['bad']+(1 if wrong else 0)
            assert after['word']['lvl']==before['word']['lvl']+(-1 if wrong else 1)
            assert after['played']==[not wrong] and not errors
            reports.append({'mode':mode,'passed':True,'before':before,'after':after});c.close()
        browser.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes}
    (OUT/'verification.json').write_text(json.dumps({'passed':True,'release':RELEASE,'sources_sha256':hashes,'cases':reports,'limits':'Isolated overdue-memory fixture and real browser submissions. No native-language or learning-efficacy claim.'},indent=2)+'\n',encoding='utf8')
    print(json.dumps({'passed':True,'cases':len(reports)}))
if __name__=='__main__':main()
