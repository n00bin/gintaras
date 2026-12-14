"""Exercise every cv14 learner reply against its new actor-neutral picture cue."""
import hashlib,http.server,json,threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'output/cv14-weekend-context-3.197'
FILES=['index.html','sw.js','lithuanian-dialogue-context.js','tools/dialogue_cue_alt_text.json','lang/lt.js','lang/es.js']
EXPECTED={'cv14:1':'cv14-weekend-fun-v1','cv14:3':'cv14-town-stroll-v1','cv14:5':'cv14-meet-friend-v1','cv14:7':'cv14-restaurant-meal-v1','cv14:11':'cv14-home-cold-v1','cv14:13':'cv14-film-at-home-v1','cv14:15':'cv14-next-weekend-v1'}
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
def main():
    OUT.mkdir(parents=True,exist_ok=True);hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES};flows=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/'
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        for gender in ['m','f']:
          for branch in [0,1]:
            context=browser.new_context(service_workers='block',viewport={'width':390,'height':844});page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto(url+'?lang=lt');ready(page);page.evaluate(FOUNDATIONS_SEED)
            page.evaluate("arg=>{const now=Date.now(),base=()=>({lvl:3,ok:7,bad:1,ivl:7,due:now-86400000,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}});S.sound=false;S.autoNext=false;S.repliesSeeded=1;S.me={g:arg.g,name:arg.g==='f'?'Ava':'Alex',from:'ca',job:'teacher'};personalise();S.convs.cv14={};S.replies={};for(const l of CONV_BY.cv14.all)if(l.kind==='m')S.replies[l.id]=base();for(const i of ITEMS)S.items[i.id]={...base(),seen:true,intro:true,st:3};save();startConv('cv14','text');}",{'g':gender})
            cue_ids=[];selected=None;deadline=page.evaluate('Date.now()+240000')
            while True:
              page.wait_for_function("document.querySelector('#stage .done')||document.querySelector('[data-ch]')||document.querySelector('#cin:not(:disabled)')",timeout=30000)
              if page.locator('#stage .done').count():break
              if page.locator('[data-ch]').count():
                assert page.locator('.choice-visual svg image').count()==2
                opts=page.locator('[data-ch]').all_text_contents();assert all('Very good' not in x and 'I liked it' not in x and 'I didn\'t like it' not in x for x in opts),opts
                selected=branch;page.locator(f'[data-ch="{branch}"]').click();continue
              id=page.evaluate('CV.lines[CV.i].id');target=page.evaluate('CV.lines[CV.i].lt')
              assert page.locator('#turn .hint.big').inner_text()=='What do you say?',(gender,branch,id,page.locator('#turn').inner_text())
              assert page.locator('#turn [data-pen]').is_hidden(),(gender,branch,id)
              if id in EXPECTED:
                image=page.locator('#msgs .lv-panel .lv-pics img').last
                image.wait_for();image.evaluate('(im)=>im.decode()')
                src=image.get_attribute('src');assert EXPECTED[id] in src,(id,src)
                cue_ids.append(id)
              elif id=='cv14:9o0':
                src=page.evaluate("()=>{const e=[...document.querySelectorAll('#msgs .lv-panel')].at(-1)?.querySelector('img,.qc-role-visual image');return e?.src||e?.getAttribute('href')||e?.getAttribute('xlink:href')||''}")
                assert 'cv14-meal-liked-price-v1' in src,src
                cue_ids.append(id)
              elif id=='cv14:9o1':
                src=page.evaluate("()=>{const e=[...document.querySelectorAll('#msgs .lv-panel')].at(-1)?.querySelector('img,.qc-role-visual image');return e?.src||e?.getAttribute('href')||e?.getAttribute('xlink:href')||''}")
                assert 'cv14-meal-not-liked-v1' in src,src
                cue_ids.append(id)
              elif id=='cv14:9o1-1':
                src=page.evaluate("()=>{const e=[...document.querySelectorAll('#msgs .lv-panel')].at(-1)?.querySelector('img,.qc-role-visual image');return e?.src||e?.getAttribute('href')||e?.getAttribute('xlink:href')||''}")
                assert 'cv14-meal-price-v1' in src,src
                cue_ids.append(id)
              else:raise AssertionError('Unexpected learner turn '+id)
              assert target and target not in page.locator('#turn').inner_text(),(id,target)
              old=page.evaluate('CV.i');page.locator('#cin').fill(target);page.locator('#btn-check').click();page.wait_for_function('old=>CV.i>old||document.querySelector("#stage .done")',arg=old)
            assert selected==branch and len(cue_ids)>=(8 if branch==0 else 9),(gender,branch,cue_ids)
            assert page.evaluate('S.me.g')==gender and not errors,(gender,errors)
            flows.append({'gender':gender,'meal_choice':branch,'cue_ids':cue_ids,'no_visible_english_model':True,'passed':True});context.close()
        context=browser.new_context(service_workers='block');page=context.new_page();page.goto(url+'?lang=es');ready(page)
        assert all(not getattr(c,'__dialogueContext',False) for c in page.evaluate('CONVS'))
        page.goto(url+'?lang=lt');ready(page);files=page.evaluate("WordamiDialogueCues.files().filter(f=>f.includes('cv14-'))")
        assert len(files)==10
        for file in files:
            page.evaluate("async f=>{const i=new Image();i.src=f;await i.decode();return i.naturalWidth===512&&i.naturalHeight===512}",file)
        browser.close()
    finally:server.shutdown();server.server_close()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES}
    report={'passed':True,'build':'3.197/269','sources_sha256':hashes,'flows':flows,'asset_count':len(files),'limits':['Four synthetic complete-conversation paths and visual controls; no human spontaneous transfer claim.','The actor-neutral scenes do not assume the learner’s gender or real weekend.']}
    (OUT/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps({'passed':True,'flows':len(flows),'assets':len(files)}))
if __name__=='__main__':main()
