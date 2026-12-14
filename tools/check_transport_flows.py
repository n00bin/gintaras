"""Complete bus-to-taxi paths, all primary phone positions and cached scene cues."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
import check_dialogue_context_flows as prior
from check_transport_cues import ROOT,Quiet,RELEASE,OUT,FILES,ready,FOUNDATIONS_SEED,SETUP,CASES

def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES};prior.CASES=CASES;layout=[]
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True)
        for width,height in [(320,568),(390,844)]:
            c=b.new_context(service_workers='block',viewport={'width':width,'height':height});p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
            targets=p.evaluate("CONV_BY.cv23.lines.filter(l=>['m','c'].includes(l.kind)).map(l=>l.id)")
            for id in targets:
                p.evaluate(SETUP,dict(owner='cv23',id=id));p.wait_for_function("document.querySelector('#cin')||document.querySelector('[data-ch]')");p.locator('#msgs .lv-pics img').evaluate_all('(imgs)=>Promise.all(imgs.map(i=>i.decode()))');p.wait_for_timeout(250)
                image=p.locator('#msgs .lv-pics img').last.bounding_box();goals=p.locator('#lv-goals').bounding_box();footer=p.locator('#btn-check').bounding_box();info=dict(width=width,id=id,image=image,goals=goals,footer=footer)
                assert image['y']>=goals['y']+goals['height']-2 and image['x']>=0 and image['x']+image['width']<=width+1,info
                assert p.evaluate("document.querySelector('#stage').scrollWidth<=document.querySelector('#stage').clientWidth+1"),info
                if p.locator('[data-ch]').count():assert all(e.bounding_box()['y']+e.bounding_box()['height']<=footer['y']+1 for e in p.locator('[data-ch]').all()),info
                else:
                    answer=p.locator('#cin').bounding_box();assert answer['y']>=image['y']+image['height'] and answer['y']+answer['height']<=footer['y']+1,info
                p.screenshot(path=str(OUT/f'phone-{width}-{id.replace(":","-")}.png'));layout.append(dict(width=width,height=height,id=id,passed=True));p.evaluate('stopConv()')
            c.close()
        def completed_preparation(p):
            assert p.evaluate("qcReady('cv23:1')&&qcReady('cv23:23o0')&&!knownWord('važiuojate')&&!knownWord('pirmą')")
            return 'Actual completed UI chapter prepares its two authored gloss-only forms for later Quick, without creating vocabulary records.'
        stories=[prior.story(b,url,'cv23',g,branch,completed_preparation) for g,branch in [('m',0),('f',1)]]
        c=b.new_context();p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000);c.set_offline(True);p.reload();ready(p)
        assert p.evaluate("()=>Promise.all(WordamiDialogueCues.files().map(async f=>{const im=new Image();im.src=f;await im.decode();return (await fetch(f)).ok&&readyPlan().files.includes(absUrl(f))&&offlineFiles().includes(absUrl(f));})).then(a=>a.every(Boolean))")
        count=p.evaluate('WordamiDialogueCues.files().length');p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner='cv23',id='cv23:9'));p.locator('#cin').wait_for();assert p.locator('#msgs .lv-pics img').last.get_attribute('src').endswith('lt-dialogue-bus-arrival-time-v2.webp');c.set_offline(False);c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=es');ready(p);assert p.evaluate("!CONV_BY.cv23?.__dialogueContext&&!WordamiDialogueCues.files().filter(f=>f.includes('/lt-dialogue-')).some(f=>offlineFiles().includes(absUrl(f)))");c.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES}
    (OUT/'flows-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,layout=layout,stories=stories,offline_files=count,spanish_isolation=True,limits=['Two complete authored branch paths; synthetic known-word/profile fixtures and headless layouts.','Schematic bus/taxi cues do not supply real travel directions, addresses or schedules.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,layout=len(layout),stories=len(stories),offline_files=count)))

if __name__=='__main__':main()
