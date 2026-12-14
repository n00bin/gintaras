"""All new primary/branch phone states, six real chapter paths and cached role goals."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
import check_dialogue_context_flows as prior
from check_number_time_routine_context import ROOT,Quiet,RELEASE,OUT,ready,FOUNDATIONS_SEED,SETUP,ALIASES
def main():
    files=['index.html','sw.js','lithuanian-dialogue-context.js','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};layout=[];quick=[];prior.CASES=ALIASES
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True)
        for width,height in [(320,568),(390,844)]:
            c=b.new_context(service_workers='block',viewport={'width':width,'height':height});p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
            targets=p.evaluate("['cv20','cv21','cv11'].flatMap(owner=>CONV_BY[owner].all.filter(l=>['m','c'].includes(l.kind)).map(l=>({owner,id:l.id,kind:l.kind})))")
            assert len(targets)==34,len(targets)
            for a in targets:
                p.evaluate(SETUP,a);p.wait_for_function("document.querySelector('#cin')||document.querySelector('[data-ch]')");panel=p.locator('#msgs .lv-beat').last;panel.locator('.lv-pics img').evaluate_all('(xs)=>Promise.all(xs.map(i=>i.decode()))');p.wait_for_timeout(100)
                visual=panel.locator('.qc-role-visual') if panel.locator('.qc-role-visual').count() else panel.locator('.lv-pics img').last;im=visual.bounding_box();goals=p.locator('#lv-goals').bounding_box();foot=p.locator('#btn-check').bounding_box();info=dict(width=width,id=a['id'],image=im,goals=goals,footer=foot)
                assert im['y']>=goals['y']+goals['height']-2 and im['x']>=0 and im['x']+im['width']<=width+1,info
                assert p.evaluate("document.querySelector('#stage').scrollWidth<=document.querySelector('#stage').clientWidth+1"),info
                if a['kind']=='c':
                    assert all(x.bounding_box()['y']+x.bounding_box()['height']<=foot['y']+1 for x in p.locator('[data-ch]').all()),info
                    prompt=p.locator('#turn .hint.big');box=prompt.bounding_box();assert prompt.is_visible() and box['width']>100 and box['height']>15,info
                    if a['id']=='cv21:7':
                        assert 'starts Monday' in prompt.inner_text()
                        assert p.locator('.choice-visual-wide').count()==2
                        for icon in p.locator('.choice-visual-wide').all():
                            assert icon.bounding_box()['width']>=79
                            assert icon.locator('text').last.get_attribute('font-size')=='40'
                else:
                    field=p.locator('#cin').bounding_box();assert field['y']>=im['y']+im['height']-1 and field['y']+field['height']<=foot['y']+1,info;assert p.locator('#turn [data-pen]').is_hidden() and p.locator('#turn .hint.big').inner_text()=='What do you say?'
                p.screenshot(path=str(OUT/f'phone-{width}-{a["id"].replace(":","-")}.png'));layout.append(dict(width=width,id=a['id'],passed=True))
            for owner,id,caption in [('cv21','cv21:7o0','Practice week starts Monday.'),('cv21','cv21:7o1','Practice week starts Monday.'),('cv11','cv11:5o0','Practice work setting.'),('cv11','cv11:5o1','Practice work setting.')]:
                p.evaluate(SETUP,dict(owner=owner,id=id,quick=True));p.locator('#cin').wait_for();goal=p.locator('#msgs .lv-essential').last;assert goal.is_visible() and caption in goal.inner_text();assert p.locator('#msgs .qc-role-visual').count()==1;p.screenshot(path=str(OUT/f'quick-role-{width}-{id.replace(":","-")}.png'));quick.append(dict(width=width,id=id,passed=True))
            c.close()
        def after(p):
            assert p.evaluate("S.me.job==='teacher'&&S.me.from==='ca'")
            return 'Practice age/day/work choices preserve the saved real profile and original named cast.'
        stories=[prior.story(b,url,owner,g,branch,after) for owner,g,branch in [('cv20','m',0),('cv20','f',1),('cv21','f',0),('cv21','m',1),('cv11','f',0),('cv11','m',1)]]
        c=b.new_context();p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner='cv20',id='cv20:16o1'));p.locator('#cin').wait_for();p.locator('[data-prompt]').click();p.locator('#cin').fill('Saved adult practice draft');words=p.evaluate('JSON.stringify(S.items)');c.set_offline(True);p.reload();ready(p);p.evaluate('startConv("cv20","text",null,cvSaved())');p.locator('#cin').wait_for();assert p.locator('#cin').input_value()=='Saved adult practice draft' and p.locator('[data-pen]').is_visible();assert p.evaluate('JSON.stringify(S.items)')==words
        assert p.locator('#msgs .lv-essential').last.is_visible() and 'Birutė relays his question to you.' in p.locator('#msgs .lv-essential').last.inner_text();assert p.locator('#msgs .qc-role-visual').count()==1
        assert p.evaluate("()=>Promise.all(WordamiDialogueCues.files().map(async f=>{const i=new Image();i.src=f;await i.decode();return(await fetch(f)).ok&&readyPlan().files.includes(absUrl(f))&&offlineFiles().includes(absUrl(f));})).then(a=>a.every(Boolean))");count=p.evaluate('WordamiDialogueCues.files().length');p.screenshot(path=str(OUT/'offline-selected-adult-role-help-draft.png'));c.set_offline(False);c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=es');ready(p);assert p.evaluate("CONVS.every(c=>!c.__dialogueContext)&&!WordamiDialogueCues.files().filter(f=>f.includes('/lt-context-')).some(f=>offlineFiles().includes(absUrl(f)))");c.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'flows-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,layout=layout,quick_roles=quick,stories=stories,offline_files=count,spanish_isolation=True,limits=['Taught/overdue fixtures and headless screen bounds; six full authored branch paths, not spontaneous human proficiency.','Native on-screen keyboard, real device eviction and acoustic/narration quality are outside these tests.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,layout=len(layout),quick_roles=len(quick),stories=len(stories),offline_files=count)))
if __name__=='__main__':main()
