"""Real cv16 branches, saved help/history, phone layout and actual SW offline scenes."""
import hashlib,http.server,json,sys,threading,time
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from check_teaching_pilot import frozen_source
from curriculum_fixtures import FOUNDATIONS_SEED
from check_river_natural_replies import CASES as NATURAL_REPLIES
OUT=ROOT/('output/river-story-'+RELEASE);OUT.mkdir(exist_ok=True,parents=True)
def resume(p):
    p.reload();ready(p)
    if p.evaluate('!!cvSaved()'):p.evaluate("startConv('cv16','text',null,cvSaved())")
def full_story(browser,url,g,branch):
    print(f'Full story {g} branch{branch}',flush=True)
    c=browser.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
    p.evaluate("g=>{S.convs.cv16={};S.replies={};S.repliesSeeded=1;S.me={g};S.look=null;S.sound=false;S.autoNext=false;save();personalise();startConv('cv16','text');}",g)
    seen=[];did_resume=False;did_help=False;deadline=time.monotonic()+240
    while time.monotonic()<deadline:
        p.wait_for_function("document.querySelector('#stage .done')||document.querySelector('#turn [data-ch]')||document.querySelector('#cin:not(:disabled)')",timeout=20000)
        if p.locator('#stage .done').count():break
        if p.locator('#turn [data-ch]').count():
            assert p.locator('#turn [data-ch]').count()==3 and p.locator('#turn .choice-visual svg').count()==3
            assert not p.locator('#turn [data-ch]').all_text_contents()[branch].strip(),'Choice leaks a translated reply'
            p.locator(f'#turn [data-ch="{branch}"]').click();continue
        id=p.evaluate('CV.lines[CV.i].id')
        if id.startswith('cv16:1o') and not did_resume:
            saved=p.evaluate('cvSaved().lines');resume(p);p.locator('#cin').wait_for();assert p.evaluate('cvSaved().lines')==saved;did_resume=True
        assert p.locator('#turn .hint.big').inner_text()=='What do you say?'
        if id=='cv16:9' and g=='f' and branch==1 and not did_help:
            p.locator('#turn [data-prompt]').click();before=p.evaluate('JSON.stringify(replyParts(CV.lines[CV.i].lt).map(p=>S.items[p.item.id]))')
            p.locator('#cin').fill('An unfinished draft');resume(p);p.locator('#cin').wait_for();assert p.locator('#cin').input_value()=='An unfinished draft' and p.locator('#turn [data-pen]').is_visible();did_help=True
        elif not (id=='cv16:9' and did_help):assert p.locator('#turn [data-pen]').is_hidden()
        answer=dict(NATURAL_REPLIES).get(id) if g=='f' and branch==2 else None
        answer=answer or p.evaluate('CV.lines[CV.i].lt');old=p.evaluate('CV.i');p.locator('#cin').fill(answer);p.locator('#btn-check').click();p.wait_for_function('(old)=>CV.i!==old',arg=old);seen.append(id)
        if id=='cv16:9' and did_help:
            assert p.evaluate('JSON.stringify(replyParts(BYID["cv16:9"].lt).map(p=>S.items[p.item.id]))')==before
            assert p.evaluate('CV.played.find(p=>p.ln.id==="cv16:9").res===false')
    else:raise AssertionError('Story did not finish within240s')
    assert p.locator('#stage .done').count() and p.evaluate('S.convs.cv16.done||S.convs.cv16.text')
    assert f'cv16:1o{branch}' in seen and len(seen)==len(set(seen))
    assert p.evaluate('CV.played.length')==len(seen) and not errors,errors
    assert p.evaluate('!!S.convs.cv16.s2')==(not did_help),'Conversation goal credit disagrees with assistance/valid response evidence'
    if g=='f' and branch==2:
        assert p.evaluate('CV.played.filter(p=>p.contextReply&&p.res===true).length')==6
        assert p.evaluate('Object.keys(CONV_BY.cv16.live.acceptedReplies).every(id=>S.replies[id].lvl===3)')
    c.close();return {'gender':g,'branch':branch,'written_replies':len(seen),'reply_ids':seen,'selected_branch_reload':True,'help_and_draft_reload':did_help,'six_natural_shorter_replies':g=='f' and branch==2,'unaided_context_goals_count':not did_help,'page_errors':errors}
def geometry(browser,url):
    results=[]
    for width,height in [(390,844),(360,740)]:
      c=browser.new_context(service_workers='block',viewport={'width':width,'height':height});p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
      for index in [7,11,13,15,17,25]:
        p.evaluate("""index=>{S.me={g:'f'};S.sound=false;personalise();const c=CONV_BY.cv16,K=cvKeys(c);startConv(c.id,'text',null,{id:c.id,mode:'text',i:index,lines:c.lines.map(l=>K.r.get(l)),mistakes:0,turns:2,heard:0,peeks:0,played:[],startedAt:Date.now()});}""",index)
        p.locator('#cin').wait_for();p.wait_for_timeout(250);p.locator('#msgs .lv-pics img').evaluate_all('(imgs)=>Promise.all(imgs.map(i=>i.decode()))');p.wait_for_timeout(150)
        image=p.locator('#msgs .lv-pics img').last.bounding_box();goals=p.locator('#lv-goals').bounding_box();got={'width':width,'height':height,'saved_index':index,'image':image,'goals':goals}
        p.screenshot(path=str(OUT/f'phone-{width}-{index}.png'))
        assert image['y']>=goals['y']+goals['height']-2,got
        assert p.evaluate('document.querySelector("#stage").scrollWidth<=document.querySelector("#stage").clientWidth+1')
        results.append(got);p.evaluate('stopConv()')
      c.close()
    return results
def main():
    frozen_source();hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['index.html','sw.js','lithuanian-river-story.js']}
    for f in (ROOT/'docs/art-direction/river-records').glob('*.json'):
        d=json.loads(f.read_text(encoding='utf8'));assert d['review_status']=='approved' and hashlib.sha256((ROOT/d['asset']).read_bytes()).hexdigest()==d['reviewed_sha256']
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/'
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True);layout=geometry(browser,url)
        focused='--focused' in sys.argv
        runs=[full_story(browser,url,g,branch) for g,branch in ([('f',2)] if focused else [(g,b) for g in ['m','f'] for b in range(3)])]
        c=browser.new_context(service_workers='allow');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate('navigator.serviceWorker.ready');p.reload();ready(p);p.wait_for_function('!!navigator.serviceWorker.controller');c.set_offline(True);p.reload();ready(p)
        assert p.evaluate("()=>Promise.all(WordamiRiverStory.files().map(async f=>{const im=new Image();im.src=f;await im.decode();return (await fetch(f)).ok&&readyPlan().files.includes(absUrl(f))&&offlineFiles().includes(absUrl(f));})).then(x=>x.every(Boolean))")
        p.evaluate(FOUNDATIONS_SEED);p.evaluate("S.me={g:'f'};personalise();startConv('cv16','text')");p.locator('#turn [data-ch]').first.wait_for();assert p.locator('.choice-visual svg').count()==3;c.set_offline(False);c.close()
        c=browser.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=es');ready(p);assert p.evaluate('CONVS.every(c=>!c.__riverStory)&&!WordamiRiverStory.files().some(f=>offlineFiles().includes(absUrl(f)))');c.close();browser.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes}
    result={'passed':True,'release':RELEASE,'sources_sha256':hashes,'layout':layout,'stories':runs,'offline_panels':7,'offline_visual_branch':True,'spanish_unchanged':True,'limits':['Synthetic prerequisites with actual typed UI and real partner delays do not prove spontaneous language use or retention.','Headless phone viewports do not cover a native on-screen keyboard.','Authored dialogue remains controlled practice; native review and broader acceptable-response audit remain open.']}
    result['focused_final_display_check']=focused
    (OUT/('focused-verification.json' if focused else 'verification.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps({'passed':True,'stories':len(runs),'layout_cases':len(layout),'offline_panels':7}))
if __name__=='__main__':main()
