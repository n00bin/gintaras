"""The current scene and all three mood choices remain visible together on phones."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/('output/river-natural-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['index.html','sw.js','lithuanian-river-story.js']};reports=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        for width,height in [(320,568),(320,600),(360,740),(390,844)]:
          c=browser.new_context(service_workers='block',viewport={'width':width,'height':height});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
          for g,name in [('m',''),('f',''),('f','Ava'),('f','Aleksandra')]:
           for tried in [False,True]:
            p.evaluate("""({g,name,tried})=>{S.me={g,name};personalise();S.sound=false;S.convs.cv16={paths:tried?['cv16:1o0','cv16:1o1','cv16:1o2']:[]};const c=CONV_BY.cv16,K=cvKeys(c);startConv(c.id,'text',null,{id:c.id,mode:'text',i:1,lines:c.lines.map(l=>K.r.get(l)),mistakes:0,turns:0,heard:0,peeks:0,played:[],startedAt:Date.now()});}""",{'g':g,'name':name,'tried':tried})
            p.locator('#turn [data-ch]').first.wait_for();p.locator('#msgs .lv-pics img').evaluate_all('(imgs)=>Promise.all(imgs.map(im=>im.decode()))');p.wait_for_timeout(200)
            got=p.evaluate("""()=>{const r=n=>{const b=n.getBoundingClientRect();return {x:b.x,y:b.y,w:b.width,h:b.height,bottom:b.bottom,right:b.right};};return {image:r([...document.querySelectorAll('#msgs .lv-pics img')].at(-1)),goals:r(document.querySelector('#lv-goals')),choices:[...document.querySelectorAll('[data-ch]')].map(r),footer:r(document.querySelector('#btn-check')),stage:r(document.querySelector('#stage')),texts:[...document.querySelectorAll('[data-ch]')].map(x=>x.textContent.trim()),docWidth:document.documentElement.scrollWidth};}""")
            case={'width':width,'height':height,'g':g,'name':name,'tried':tried,**got};p.screenshot(path=str(OUT/f'choice-{width}x{height}-{g}-{name or "default"}-{tried}.png'))
            assert abs(got['image']['h']-(96 if height<=660 else 120))<1 and got['image']['y']>=got['goals']['bottom']-2,case
            assert got['image']['right']<=width and got['docWidth']<=width,case
            assert len(got['choices'])==3 and all(x['bottom']<=got['footer']['y'] and x['y']>=got['image']['bottom'] for x in got['choices']),case
            assert all(text in ['', '✓'] for text in got['texts']),case
            reports.append(case);p.evaluate('stopConv()')
          assert not errors,errors;c.close()
        browser.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes}
    (OUT/'choice-layout-verification.json').write_text(json.dumps({'passed':True,'release':RELEASE,'sources_sha256':hashes,'cases':reports,'limits':['Headless phone geometry with on-screen keyboard closed.','Mood is an ungraded learner choice; the icons are not a proficiency assessment.']},indent=2)+'\n',encoding='utf8');print(json.dumps({'passed':True,'choice_cases':len(reports)}))
if __name__=='__main__':main()
