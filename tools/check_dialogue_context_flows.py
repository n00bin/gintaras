"""Actual selected branch flows, compact scene/native/input geometry and cached cues."""
import hashlib,http.server,json,threading,time
from functools import partial
from playwright.sync_api import sync_playwright
from check_dialogue_context import ROOT,Quiet,RELEASE,OUT,ready,FOUNDATIONS_SEED,SETUP,CASES

def geometry(b,url):
    rows=[];targets=[('cv18','cv18:1'),('cv18','cv18:7'),('cv18','cv18:10'),('cv18','cv18:16'),('cv19','cv19:6'),('cv19','cv19:10'),('cv19','cv19:12'),('cv19','cv19:16'),('cv19','cv19:18'),('cv2','cv2:3'),('cv2','cv2:7'),('cv2','cv2:9'),('cv2','cv2:11')]
    for width,height in [(320,568),(390,844)]:
        c=b.new_context(service_workers='block',viewport={'width':width,'height':height});p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
        for owner,id in targets:
            p.evaluate(SETUP,dict(owner=owner,id=id));p.wait_for_function("document.querySelector('#cin')||document.querySelector('[data-ch]')");p.locator('#msgs .lv-pics img').evaluate_all('(imgs)=>Promise.all(imgs.map(i=>i.decode()))');p.wait_for_timeout(250)
            image=p.locator('#msgs .lv-pics img').last.bounding_box();goals=p.locator('#lv-goals').bounding_box();footer=p.locator('#btn-check').bounding_box();p.screenshot(path=str(OUT/f'phone-{width}-{id.replace(":","-")}.png'))
            info=dict(width=width,id=id,image=image,goals=goals,footer=footer)
            assert image['y']>=goals['y']+goals['height']-2 and image['x']>=0 and image['x']+image['width']<=width+1,info
            assert p.evaluate("document.querySelector('#stage').scrollWidth<=document.querySelector('#stage').clientWidth+1"),info
            if p.locator('[data-ch]').count():assert all(e.bounding_box()['y']+e.bounding_box()['height']<=footer['y']+1 for e in p.locator('[data-ch]').all()),info
            else:
                answer=p.locator('#cin').bounding_box();assert answer['y']>=image['y']+image['height'] and answer['y']+answer['height']<=footer['y']+1,info
            rows.append(dict(width=width,height=height,id=id,passed=True));p.evaluate('stopConv()')
        c.close()
    return rows

def story(b,url,owner,g,branch,after_done=None):
    print('Checking complete '+owner+' '+g+' branch'+str(branch),flush=True)
    c=b.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
    p.evaluate("arg=>{const now=Date.now(),base=()=>({lvl:3,ok:7,bad:0,due:now-86400000,up:'2000-01-01',ivl:7,fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}});S.me={g:arg.g,name:arg.g==='f'?'Aleksandra':'Alex',from:'ca',job:'teacher'};S.sound=false;S.autoNext=false;S.look=null;personalise();S.convs[arg.owner]={};S.replies={};S.repliesSeeded=1;for(const l of CONV_BY[arg.owner].all)if(l.kind==='m')S.replies[l.id]=base();for(const i of ITEMS)S.items[i.id]={...base(),seen:true,intro:1,st:3};save();startConv(arg.owner,'text');}",dict(owner=owner,g=g))
    seen=[];resumed=False;helped=False;deadline=time.monotonic()+240;shorts={id:text for o,id,text in CASES if o==owner}
    while time.monotonic()<deadline:
        p.wait_for_function("document.querySelector('#stage .done')||document.querySelector('[data-ch]')||document.querySelector('#cin:not(:disabled)')",timeout=20000)
        if p.locator('#stage .done').count():break
        if p.locator('[data-ch]').count():p.locator(f'[data-ch="{branch}"]').click();continue
        id=p.evaluate('CV.lines[CV.i].id')
        if 'o' in id.split(':')[1] and not resumed:
            saved=p.evaluate('cvSaved().lines');p.reload();ready(p);p.evaluate('owner=>startConv(owner,"text",null,cvSaved())',owner);p.locator('#cin').wait_for();assert saved==p.evaluate('cvSaved().lines');resumed=True
        if owner=='cv19' and g=='f' and id=='cv19:16':
            p.locator('#turn [data-prompt]').click();p.locator('#cin').fill('Pending route reply');before=p.evaluate('JSON.stringify(S.items)');p.reload();ready(p);p.evaluate('owner=>startConv(owner,"text",null,cvSaved())',owner);p.locator('#cin').wait_for();assert p.locator('#cin').input_value()=='Pending route reply' and p.locator('[data-pen]').is_visible();helped=True
        else:assert p.locator('#turn [data-pen]').is_hidden()
        answer=shorts.get(id) or p.evaluate('CV.lines[CV.i].lt');old=p.evaluate('CV.i');p.locator('#cin').fill(answer);p.locator('#btn-check').click();p.wait_for_function('old=>CV.i>old',arg=old);seen.append(id)
        if owner=='cv19' and id=='cv19:16' and helped:assert before==p.evaluate('JSON.stringify(S.items)')
    else:raise AssertionError('Flow deadline '+owner)
    assert p.locator('#stage .done').count() and len(seen)==len(set(seen))
    assert p.evaluate('owner=>!!S.convs[owner].s2',owner)==(not helped),(owner,g,branch,p.evaluate('CV.played.map(p=>({id:p.ln.id,res:p.res,context:p.contextReply,success:p.contextSuccess}))'))
    assert p.evaluate("S.me.job==='teacher'"),'Practice-role choice changed the real saved profile'
    post_check=after_done(p) if after_done else None
    c.close();return dict(owner=owner,g=g,branch=branch,reply_ids=seen,selected_branch_reload=resumed,help_and_draft_reload=helped,post_check=post_check,passed=True)

def main():
    files=['index.html','sw.js','lithuanian-dialogue-context.js','lithuanian-language-evening-story.js','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);layout=geometry(b,url)
        stories=[story(b,url,owner,g,branch) for owner,g,branch in [('cv18','m',0),('cv18','f',1),('cv19','f',0),('cv19','m',1),('cv2','f',0),('cv2','m',1)]]
        c=b.new_context();p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000);c.set_offline(True);p.reload();ready(p)
        offline=p.evaluate("()=>Promise.all(WordamiDialogueCues.files().map(async f=>{const image=new Image();image.src=f;await image.decode();return (await fetch(f)).ok&&readyPlan().files.includes(absUrl(f))&&offlineFiles().includes(absUrl(f));})).then(rows=>rows.every(Boolean))");assert offline
        p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner='cv18',id='cv18:1'));p.locator('#cin').wait_for();assert p.locator('#msgs .lv-pics img').count()>0;c.set_offline(False);count=p.evaluate('WordamiDialogueCues.files().length');c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=es');ready(p);assert p.evaluate("CONVS.every(c=>!c.__dialogueContext)&&!WordamiDialogueCues.files().filter(f=>f.includes('/lt-dialogue-')).some(f=>offlineFiles().includes(absUrl(f)))"),'Spanish must not receive Lithuanian dialogue metadata or new diagrams; existing shared object/portrait assets are allowed';c.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'flows-verification.json').write_text(json.dumps(dict(passed=True,release=RELEASE,sources_sha256=hashes,layout=layout,stories=stories,offline_files=count,spanish_unchanged=True,limits=['Known-word and overdue profile fixtures, actual typed UI, real partner delays; no spontaneous language or pronunciation outcome evidence.','Schematic maps are language cues, not geographic navigation.','Headless geometry does not cover a native on-screen keyboard.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,layout=len(layout),stories=len(stories),offline_files=count)))

if __name__=='__main__':main()
