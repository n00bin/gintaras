"""Actual cv0 replies, optional help/reload, image histories and real SW offline checks."""
import hashlib,http.server,json,subprocess,threading
from functools import partial
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_reference_navigation import ready
from check_teaching_pilot import frozen_source
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/('output/stairwell-story-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
NAMES=['arrival','chat','spill','sorry','thanks','goodnight']
REPLIES=[('cv0:1','Labas vakaras!'),('cv0:3','Gerai, ačiū.'),('cv0:6','Nieko tokio!'),('cv0:9','Prašau!'),('cv0:11','Labanakt! Iki pasimatymo!')]
def assert_turn(p,id):
    p.wait_for_function('(id)=>CV?.lines[CV.i]?.id===id&&!!document.querySelector("#cin")',arg=id)
    p.locator('#cin').wait_for(state='visible')
def run_story(browser,url,g):
    c=browser.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
    p.evaluate("g=>{S.convs.cv0={};S.me={g};S.look=null;save();personalise();startConv('cv0','text');}",g)
    for id,answer in REPLIES:
        assert_turn(p,id)
        assert p.locator('#turn .hint.big').inner_text()=='What do you say?'
        assert p.locator('#turn [data-pen]').is_hidden()
        if id=='cv0:3':
            before=p.evaluate('JSON.stringify(S.items)')
            p.locator('#turn [data-prompt]').click();assert p.locator('#turn [data-pen]').is_visible()
            assert p.evaluate('cvSaved().support["cv0:3"].english')
            p.reload();ready(p);p.evaluate("startConv('cv0','text',null,cvSaved())")
            assert_turn(p,id);assert p.locator('#turn [data-pen]').is_visible()
            assert p.locator('#turn [data-prompt]').is_hidden()
            assert p.evaluate('JSON.stringify(S.items)')==before
        if id=='cv0:6':
            p.locator('#msgs img').evaluate_all('(imgs)=>Promise.all(imgs.map(i=>i.decode()))')
            p.screenshot(path=str(OUT/(g+'-accident.png')))
            assert p.locator('#msgs img[src*="lt-stairs-spill"]').count() and p.locator('#msgs img[src*="lt-stairs-sorry"]').count()
            assert p.evaluate('document.querySelector("#stage").scrollWidth<=document.querySelector("#stage").clientWidth+1')
        p.locator('#cin').fill(answer);p.locator('#btn-check').click()
        p.wait_for_function('(id)=>!document.querySelector("#cin")||CV?.lines[CV.i]?.id!==id',arg=id)
        if id=='cv0:3':
            assert p.evaluate('JSON.stringify(S.items)')==before
            assert p.evaluate('CV.played.find(p=>p.ln.id==="cv0:3").res===false')
    p.locator('#stage .done').wait_for(state='visible')
    assert p.evaluate('S.convs.cv0.done||S.convs.cv0.text')
    assert not errors,errors
    result={'gender':g,'real_written_replies':5,'situational_prompt_before_optional_english':True,'english_help_survives_reload_and_prevents_recall_credit':True,'story_images_decoded':True,'completion_uses_existing_cv0_record':True,'page_errors':errors}
    c.close();return result
def histories(browser,url):
    c=browser.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
    results=[]
    for g in ['m','f']:
      for index in [3,6,9,11]:
        result=p.evaluate("""({g,index})=>{S.me={g};personalise();const c=CONV_BY.cv0,K=cvKeys(c),lines=c.lines.slice(),saved={id:c.id,mode:'text',i:index,lines:lines.map(l=>K.r.get(l)),mistakes:2,turns:3,heard:0,peeks:1,played:[],startedAt:Date.now()};const before=JSON.stringify({items:S.items,lessons:S.lessons,convs:S.convs,xp:S.xp});startConv(c.id,'text',null,saved);stopConv();return {index,images:[...document.querySelectorAll('#msgs .lv-pics img')].map(im=>im.getAttribute('src')),saved:cvSaved(),before,after:JSON.stringify({items:S.items,lessons:S.lessons,convs:S.convs,xp:S.xp})};}""",{'g':g,'index':index})
        assert result['before']==result['after'] and result['saved']['mistakes']==2 and result['saved']['turns']==3
        assert result['images'][0].endswith('lt-stairs-arrival-v1.webp')
        if index>=6:assert any('spill' in f for f in result['images']) and any('sorry' in f for f in result['images'])
        if index>=9:assert any('thanks' in f for f in result['images'])
        if index>=11:assert any('goodnight' in f for f in result['images'])
        results.append({'gender':g,'savedIndex':index,'panels':len(result['images'])})
    c.close();return results
def offline(browser,url):
    c=browser.new_context(viewport={'width':390,'height':844});p=c.new_page();p.goto(url+'?lang=lt');ready(p)
    p.evaluate('navigator.serviceWorker.ready');p.reload();ready(p);p.wait_for_function('!!navigator.serviceWorker.controller')
    c.set_offline(True);p.reload();ready(p)
    assert p.evaluate("()=>Promise.all(WordamiStairwellStory.files().map(async f=>{const r=await fetch(f);const im=new Image();im.src=f;await im.decode();return r.ok&&readyPlan().files.includes(absUrl(f))&&offlineFiles().includes(absUrl(f));})).then(r=>r.every(Boolean))")
    p.evaluate(FOUNDATIONS_SEED);p.evaluate("startConv('cv0','text')");assert_turn(p,'cv0:1')
    p.screenshot(path=str(OUT/'offline-story-start.png'));c.set_offline(False);c.close()
    return {'real_service_worker_reload':True,'six_panels_decoded_offline':True,'ready_and_full_download_coverage':True,'offline_written_turn_opened':True,'scope':'Offline audio playback is not claimed by this test.'}
def main():
    frozen_source();assets=[]
    for name in NAMES:
        r=json.loads((ROOT/f'docs/art-direction/stairwell-records/lt-stairs-{name}-v1.json').read_text(encoding='utf8'))
        assert r['review_status']=='approved' and r['reviewed_sha256']==hashlib.sha256((ROOT/r['asset']).read_bytes()).hexdigest()
        with Image.open(ROOT/r['asset']) as im:assert im.size==(512,512) and im.mode=='RGBA' and im.getchannel('A').getextrema()==(0,255)
        assets.append(r['asset'])
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/'
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        checks={'written':[run_story(browser,url,g) for g in ['m','f']],'histories':histories(browser,url),'offline':offline(browser,url)}
        c=browser.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=es');ready(p)
        assert p.evaluate('CONVS.every(c=>!c.__stairwellStory)&&!WordamiStairwellStory.files().some(f=>offlineFiles().includes(absUrl(f)))')
        c.close();browser.close()
    finally:server.shutdown()
    result={'passed':True,'release':RELEASE,'assets':assets,'checks':checks,'spanish_not_rewritten':True,'frozen_course_and_scheduler_sources_preserved':True,'limits':['Synthetic prerequisites and typed test responses do not establish learning gains or fluency.','First-person panels do not portray a learner body; saved gender remains visible in learner reply portraits.','Original conversation words, IDs, audio and line ordering remain in the language pack.']}
    (OUT/'verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8');print(json.dumps({'passed':True,'written_replies':10,'history_cases':8,'offline_panels':6}))
if __name__=='__main__':main()
