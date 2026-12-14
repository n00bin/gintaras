"""Actual lesson images fit their boxes and stay separate from the word on phones."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_contextual_passages import INSTALL
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
from check_lithuanian_family_art import IDS
OUT=ROOT/('output/family-art-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['index.html','lithuanian-learner-art.js','sw.js']};reports=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        for height in [844,600]:
          for theme in ['light','dark']:
            c=browser.new_context(service_workers='block',viewport={'width':390,'height':height});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
            p.evaluate("theme=>{S.theme=theme;document.documentElement.dataset.theme=theme;}",theme)
            for gender in ['m','f']:
              p.evaluate("g=>{S.me={g};personalise();}",gender)
              for id,meaning in {**IDS,'u28c-1:0':'frequency-control','u20b-1:1':'teacher-control','u3c-1:0':'coffee-control'}.items():
                p.evaluate(INSTALL,{'id':id,'type':'intro'});p.locator('#stage .picbox>img').evaluate('(im)=>im.decode()')
                got=p.evaluate("""()=>{const box=document.querySelector('#stage .picbox'),im=box.querySelector('img'),word=document.querySelector('#stage .word'),key=document.querySelector('.family-key'),r=x=>{const b=x.getBoundingClientRect();return {x:b.x,y:b.y,w:b.width,h:b.height,right:b.right,bottom:b.bottom};};return {box:r(box),image:r(im),word:r(word),key:key?.textContent,docWidth:document.documentElement.scrollWidth,button:r(document.querySelector('#btn-check'))};}""")
                b,im=got['box'],got['image'];expected=170 if id in IDS else (72 if height<=640 else 120);assert abs(b['w']-expected)<1 and abs(b['h']-expected)<1,got
                assert abs(im['w']-b['w'])<1 and abs(im['h']-b['h'])<1 and abs(im['x']-b['x'])<1,got
                assert im['bottom']<=got['word']['y'] and im['right']<=390 and got['docWidth']<=390,got
                if id in IDS:assert got['key']=='You are the person in yellow. The frame marks your relative. Follow the family lines.'
                else:assert got['key'] is None,'Family legend attached to an unrelated picture'
                assert got['button']['bottom']<=height+1
                if gender=='f' and meaning in ['aunt','sister','female-cousin']:p.screenshot(path=str(OUT/f'{meaning}-{theme}-{height}.png'))
                reports.append({'height':height,'theme':theme,'gender':gender,'item':id,**got})
            assert not errors,errors;c.close()
        browser.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes}
    (OUT/'layout-verification.json').write_text(json.dumps({'passed':True,'release':RELEASE,'sources_sha256':hashes,'cases':reports,'limits':['Headless Chrome CSS geometry; native phone/webview behavior and learner interpretation remain unproved.','Primary diagrams use170px even on the short viewport; small supplementary thumbnails are not relied on as standalone teaching.']},indent=2)+'\n',encoding='utf8');print(json.dumps({'passed':True,'actual_lesson_cases':len(reports)}))
if __name__=='__main__':main()
