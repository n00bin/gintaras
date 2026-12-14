"""Actual-app checks for CV7 blank-calendar, music and basketball decision cues."""
import hashlib,http.server,json,threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
from check_moving_shopping_context import ROOT,Quiet,ready,FOUNDATIONS_SEED,SETUP

OUT=ROOT/'output/cv7-recall-check-3.198'
FILES=['index.html','sw.js','lithuanian-dialogue-context.js','tools/dialogue_cue_alt_text.json','lang/lt.js','lang/es.js']
TARGETS={'cv7:1':'cv7-no-plans-ask-back-v1','cv7:7':'cv7-positive-music-listening-v1'}

def check_reply(page,owner,line_id,expected):
    page.evaluate(SETUP,dict(owner=owner,id=line_id,g='f'))
    box=page.locator('#turn #cin');box.wait_for(timeout=10000)
    assert page.locator('#turn .hint.big').inner_text()=='What do you say?'
    assert page.locator('#turn [data-pen]').is_hidden()
    assert page.locator('#turn').inner_text().find(expected)<0
    cue=page.locator('#msgs .qc-cue').last;assert cue.count()==1
    images=cue.locator('.lv-pics img');assert images.count()>=1
    images.evaluate_all('(xs)=>Promise.all(xs.map(i=>i.decode()))')
    src=' '.join(images.evaluate_all('(xs)=>xs.map(i=>i.src)'))
    assert expected in src,(line_id,src,expected)
    answer=page.evaluate('CV.lines[CV.i].lt');assert answer and answer not in page.locator('#turn').inner_text()
    box.fill(answer);page.locator('#btn-check').click();page.wait_for_function('CV.played.length>0')
    assert page.evaluate('CV.played[0].res===true'),(line_id,page.locator('#turn').inner_text())
    return {'line_id':line_id,'cue':expected,'typed_model_after_attempt':True}

def main():
    OUT.mkdir(parents=True,exist_ok=True);hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES};rows=[];errors=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/'
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        for width,height in [(320,568),(390,844)]:
          for gender in ['m','f']:
            context=browser.new_context(service_workers='block',viewport={'width':width,'height':height});page=context.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.goto(url+'?lang=lt');ready(page);page.evaluate(FOUNDATIONS_SEED)
            for line_id,cue in TARGETS.items():
              row=check_reply(page,'cv7',line_id,cue);row.update(width=width,height=height,gender=gender);rows.append(row);page.evaluate('stopConv()')
            page.evaluate(SETUP,dict(owner='cv7',id='cv7:3',g=gender));page.locator('[data-ch]').first.wait_for();assert page.locator('[data-ch]').count()==2
            for branch in [0,1]:
              context2=browser.new_context(service_workers='block',viewport={'width':width,'height':height});p=context2.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner='cv7',id='cv7:3',g=gender));p.locator('[data-ch]').first.wait_for();p.locator(f'[data-ch="{branch}"]').click();p.locator('#turn #cin').wait_for(timeout=10000)
              cue=p.locator('#msgs .qc-cue').last;image=cue.locator('.qc-role-visual');assert image.count()==1
              svg=image.locator('svg');viewbox=svg.get_attribute('viewBox');assert viewbox=='80 150 380 240',viewbox
              pic=image.bounding_box();field=p.locator('#cin').bounding_box();footer=p.locator('#btn-check').bounding_box();assert pic['width']>=100 and pic['height']>=70 and field['y']>=pic['y']+pic['height'] and field['y']+field['height']<=footer['y']+1,(pic,field,footer)
              image.screenshot(path=str(OUT/f'basketball-{gender}-{branch}-{width}.png'))
              answer=p.evaluate('CV.lines[CV.i].lt');assert answer not in p.locator('#turn').inner_text() and p.locator('#turn [data-pen]').is_hidden()
              p.locator('#cin').fill(answer);p.locator('#btn-check').click();p.wait_for_function('CV.played.length>0');assert p.evaluate('CV.played[0].res===true')
              rows.append({'line_id':'cv7:3o'+str(branch),'width':width,'height':height,'gender':gender,'full_choice_crop':viewbox,'passed':True});context2.close()
            assert page.evaluate('S.me.g')==gender and not errors,(gender,errors);context.close()
        context=browser.new_context(service_workers='block');page=context.new_page();page.goto(url+'?lang=es');ready(page);assert all(not getattr(c,'__dialogueContext',False) for c in page.evaluate('CONVS'));browser.close()
    finally:server.shutdown();server.server_close()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES}
    report={'passed':True,'build':'3.198/270','sources_sha256':hashes,'cases':rows,'errors':errors,'limits':['Direct fresh-profile pages use synthetic completion fixtures; they do not establish delayed retention or spontaneous speech.','The picture cues are actor-neutral and do not store hobby preferences.']}
    (OUT/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps({'passed':True,'cases':len(rows),'mobile_widths':[320,390]}))

if __name__=='__main__':main()
