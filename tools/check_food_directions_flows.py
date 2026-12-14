"""Six complete selected branches, phone geometry, offline pictures and source isolation."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
import check_dialogue_context_flows as prior
from check_food_directions_cues import ROOT,Quiet,RELEASE,OUT,FILES,ready,FOUNDATIONS_SEED,SETUP,CASES

def geometry(b,url):
    rows=[]
    targets=[('cv22','cv22:5'),('cv22','cv22:7'),('cv22','cv22:14'),('cv22','cv22:16'),('cv22','cv22:22'),('cv3','cv3:1'),('cv3','cv3:3'),('cv3','cv3:6'),('cv3','cv3:8'),('cv3','cv3:10'),('cv3','cv3:15'),('cv3','cv3:17'),('cv4','cv4:0'),('cv4','cv4:4'),('cv4','cv4:5'),('cv4','cv4:7'),('cv4','cv4:9')]
    for width,height in [(320,568),(390,844)]:
        c=b.new_context(service_workers='block',viewport={'width':width,'height':height});p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
        for owner,id in targets:
            p.evaluate(SETUP,dict(owner=owner,id=id));p.wait_for_function("document.querySelector('#cin')||document.querySelector('[data-ch]')");p.locator('#msgs .lv-pics img').evaluate_all('(imgs)=>Promise.all(imgs.map(i=>i.decode()))');p.wait_for_timeout(250)
            image=p.locator('#msgs .lv-pics img').last.bounding_box();goals=p.locator('#lv-goals').bounding_box();footer=p.locator('#btn-check').bounding_box();info=dict(width=width,height=height,id=id,image=image,goals=goals,footer=footer)
            assert image['y']>=goals['y']+goals['height']-2 and image['x']>=0 and image['x']+image['width']<=width+1,info
            assert p.evaluate("document.querySelector('#stage').scrollWidth<=document.querySelector('#stage').clientWidth+1"),info
            if p.locator('[data-ch]').count():assert all(e.bounding_box()['y']+e.bounding_box()['height']<=footer['y']+1 for e in p.locator('[data-ch]').all()),info
            else:
                answer=p.locator('#cin').bounding_box();assert answer['y']>=image['y']+image['height'] and answer['y']+answer['height']<=footer['y']+1,info
            p.screenshot(path=str(OUT/f'phone-{width}-{id.replace(":","-")}.png'));rows.append(dict(width=width,height=height,id=id,passed=True));p.evaluate('stopConv()')
        c.close()
    return rows

def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES};prior.CASES=CASES
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);layout=geometry(b,url)
        stories=[prior.story(b,url,owner,g,branch) for owner,g,branch in [('cv22','m',0),('cv22','f',1),('cv3','f',0),('cv3','m',1),('cv4','f',0),('cv4','m',1)]]
        c=b.new_context();p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000);c.set_offline(True);p.reload();ready(p)
        offline=p.evaluate("()=>Promise.all(WordamiDialogueCues.files().map(async f=>{const im=new Image();im.src=f;await im.decode();return (await fetch(f)).ok&&readyPlan().files.includes(absUrl(f))&&offlineFiles().includes(absUrl(f));})).then(rows=>rows.every(Boolean))");assert offline
        count=p.evaluate('WordamiDialogueCues.files().length');p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner='cv4',id='cv4:7'));p.locator('#cin').wait_for();assert p.locator('#msgs .lv-pics img').last.get_attribute('src').endswith('lt-dialogue-map-request-v1.webp')
        assert p.evaluate("['cv22','cv3','cv4'].every(id=>CONV_BY[id].live.goals.every(g=>CONV_BY[id].all.find(l=>l.id===g[1])?.kind==='m'))")
        c.set_offline(False);c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=es');ready(p);assert p.evaluate("CONVS.every(c=>!c.__dialogueContext)&&!WordamiDialogueCues.files().filter(f=>f.includes('/lt-dialogue-')).some(f=>offlineFiles().includes(absUrl(f)))");c.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES}
    (OUT/'flows-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,layout=layout,stories=stories,offline_files=count,spanish_isolation=True,limits=['Six selected complete branch combinations, not every combination of all food choices.','Valid known-word/profile fixtures and headless phone geometry; native keyboard and learner efficacy are unassessed.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,layout=len(layout),stories=len(stories),offline_files=count)))

if __name__=='__main__':main()
