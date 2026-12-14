"""Laura chapter: actual branches, saved assistance, phone geometry and offline scenes."""
import hashlib,http.server,json,sys,threading,time
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from check_teaching_pilot import frozen_source
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/('output/language-evening-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)

def restore(p):
    p.reload();ready(p);p.evaluate("startConv('cv17','text',null,cvSaved())")

def full_story(b,url,g,branch):
    print('Checking Laura '+g+' branch'+str(branch),flush=True)
    c=b.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
    p.evaluate("g=>{S.convs.cv17={};S.replies={};S.repliesSeeded=1;S.me={g,name:g==='f'?'Ava':'Alex'};S.look=null;S.sound=false;S.autoNext=false;save();personalise();startConv('cv17','text');}",g)
    seen=[];resumed=False;helped=False;deadline=time.monotonic()+240
    while time.monotonic()<deadline:
        p.wait_for_function("document.querySelector('#stage .done')||document.querySelector('#turn [data-ch]')||document.querySelector('#cin:not(:disabled)')",timeout=20000)
        if p.locator('#stage .done').count():break
        if p.locator('#turn [data-ch]').count():
            assert p.locator('#turn [data-ch]').count()==2 and p.locator('#turn .choice-visual svg').count()==2
            assert not any(t.strip().replace('✓','') for t in p.locator('#turn [data-ch]').all_text_contents())
            p.locator(f'#turn [data-ch="{branch}"]').click();continue
        id=p.evaluate('CV.lines[CV.i].id')
        if id.startswith('cv17:11o') and not resumed:
            saved=p.evaluate('cvSaved().lines');restore(p);p.locator('#cin').wait_for();assert saved==p.evaluate('cvSaved().lines');resumed=True
        assert p.locator('#turn .hint.big').inner_text()=='What do you say?'
        if id=='cv17:13' and g=='f' and branch==0:
            p.locator('#turn [data-prompt]').click();before=p.evaluate('JSON.stringify(replyParts(CV.lines[CV.i].lt).map(p=>S.items[p.item.id]))')
            p.locator('#cin').fill('Unfinished response');restore(p);p.locator('#cin').wait_for();assert p.locator('#cin').input_value()=='Unfinished response' and p.locator('#turn [data-pen]').is_visible();helped=True
        else:assert p.locator('#turn [data-pen]').is_hidden()
        answer=p.evaluate("short=>short?(CV.c.live.acceptedReplies[CV.lines[CV.i].id]?.[0]||CV.lines[CV.i].lt):CV.lines[CV.i].lt",g=='f' and branch==1)
        old=p.evaluate('CV.i');p.locator('#cin').fill(answer);p.locator('#btn-check').click();p.wait_for_function('old=>CV.i!==old',arg=old);seen.append(id)
        if id=='cv17:13' and helped:assert before==p.evaluate('JSON.stringify(replyParts(BYID["cv17:13"].lt).map(p=>S.items[p.item.id]))')
    else:raise AssertionError('Laura story deadline')
    assert p.locator('#stage .done').count() and p.evaluate('S.convs.cv17.done||S.convs.cv17.text')
    assert f'cv17:11o{branch}' in seen and len(seen)==len(set(seen))==12
    assert p.evaluate('!!S.convs.cv17.s2')==(not helped)
    if g=='f' and branch==1:assert p.evaluate('CV.played.filter(p=>p.contextReply&&p.res===true).length')>=9
    assert not errors,errors;c.close();return dict(gender=g,branch=branch,replies=seen,selected_branch_reload=resumed,help_and_draft_reload=helped,short_replies=g=='f' and branch==1,passed=True)

def geometry(b,url):
    rows=[]
    for width,height in [(320,568),(390,844)]:
        c=b.new_context(service_workers='block',viewport={'width':width,'height':height});p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
        for g in ['m','f']:
          for id in ['cv17:1','cv17:11','cv17:13','cv17:18','cv17:24']:
            p.evaluate("arg=>{S.me={g:arg.g,name:'Alexandra'};S.sound=false;personalise();const c=CONV_BY.cv17,K=cvKeys(c);startConv(c.id,'text',null,{id:c.id,mode:'text',i:c.lines.findIndex(l=>l.id===arg.id),lines:c.lines.map(l=>K.r.get(l)),mistakes:0,turns:2,heard:0,peeks:0,played:[],startedAt:Date.now()});}",dict(id=id,g=g))
            p.wait_for_function("document.querySelector('#cin')||document.querySelector('[data-ch]')")
            p.locator('#msgs .lv-pics img').evaluate_all('(imgs)=>Promise.all(imgs.map(i=>i.decode()))');p.wait_for_timeout(250)
            img=p.locator('#msgs .lv-pics img').last.bounding_box();goals=p.locator('#lv-goals').bounding_box();footer=p.locator('#btn-check').bounding_box()
            p.screenshot(path=str(OUT/f'phone-{width}-{g}-{id.replace(":","-")}.png'))
            assert img['y']>=goals['y']+goals['height']-2 and img['x']>=0 and img['x']+img['width']<=width+1,dict(width=width,height=height,g=g,id=id,image=img,goals=goals,footer=footer)
            assert p.evaluate("document.querySelector('#stage').scrollWidth<=document.querySelector('#stage').clientWidth+1")
            if id=='cv17:11':
                assert abs(img['height']-(96 if height<=660 else 120))<1
                assert all(x['y']+x['height']<=footer['y']+1 for x in [e.bounding_box() for e in p.locator('[data-ch]').all()])
            else:assert abs(img['height']-(112 if height<=660 else 170))<1
            p.screenshot(path=str(OUT/f'phone-{width}-{g}-{id.replace(":","-")}.png'));rows.append(dict(width=width,height=height,g=g,id=id,passed=True));p.evaluate('stopConv()')
        c.close()
    return rows

def main():
    frozen_source();files=['index.html','sw.js','lithuanian-language-evening-story.js','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    for p in (ROOT/'docs/art-direction/language-evening-records').glob('*.json'):
        d=json.loads(p.read_text(encoding='utf8'));assert d['review_status']=='approved' and d['reviewed_sha256']==hashlib.sha256((ROOT/d['asset']).read_bytes()).hexdigest()
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);layout=geometry(b,url);runs=[] if '--layout-only' in sys.argv else [full_story(b,url,g,branch) for g in ['m','f'] for branch in [0,1]]
        c=b.new_context();p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000)
        c.set_offline(True);p.reload();ready(p)
        assert p.evaluate("()=>Promise.all(WordamiLanguageEveningStory.files().map(async f=>{const image=new Image();image.src=f;await image.decode();return (await fetch(f)).ok&&readyPlan().files.includes(absUrl(f))&&offlineFiles().includes(absUrl(f));})).then(rows=>rows.every(Boolean))")
        p.evaluate(FOUNDATIONS_SEED);p.evaluate("S.sound=false;startConv('cv17','text')");p.locator('#cin').wait_for();assert p.locator('#msgs .lv-pics img').count()>0
        c.set_offline(False);c.close();c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=es');ready(p)
        assert p.evaluate('CONVS.every(c=>!c.__languageEveningStory)&&!WordamiLanguageEveningStory.files().some(f=>offlineFiles().includes(absUrl(f)))');c.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/('layout-verification.json' if '--layout-only' in sys.argv else 'verification.json')).write_text(json.dumps(dict(passed=True,release=RELEASE,sources_sha256=hashes,layout=layout,stories=runs,offline_panels=6,spanish_unchanged=True,limits=['Synthetic prerequisite/profile fixtures, actual typed UI and partner delays; no spontaneous learning or pronunciation evidence.','Headless viewport geometry does not cover a native on-screen keyboard.','Independent review remains pending judge availability.']),indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(passed=True,stories=len(runs),layout=len(layout),offline_panels=6)))

if __name__=='__main__':main()
