"""Reviewed picture-led known writing, assistance, draft/result recovery and unchanged memory rules."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from check_contextual_passages import INSTALL,submit
OUT=ROOT/('output/written-picture-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
SNAP="""id=>({word:JSON.parse(JSON.stringify(S.items[id])),logs:reviewLogSince(0),correct:Q.correct,wrong:Q.wrongOnce,recall:Q.recall||0,shownN:Q.shownN,ups:Q.ups||0,nearly:Q.nearly||0,missN:Q.missN||0,queue:Q.queue.map(e=>({id:e.item?.id,type:e.type,retry:e.retry,receipt:e.writingReceipt,context:e.contextReceipt}))})"""

def main():
    files=['index.html','sw.js','written-picture-cues.js','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};rows=[]
    old=(ROOT/'output/reference-snapshot-3.167/index.html').read_text(encoding='utf8');new=(ROOT/'index.html').read_text(encoding='utf8')
    for start,end in [('const CAN_LVL=','let canAll=false;'),('const FW=','/* Every answer is logged'),('function grade(','/* Answers are saved')]:assert old[old.index(start):old.index(end)]==new[new.index(start):new.index(end)],start
    for f in ['lang/lt.js','lang/es.js','course-path.js','learning-design.js','activity-core.js']:assert (ROOT/f).read_bytes()==(ROOT/'output/reference-snapshot-3.167'/f).read_bytes(),f
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(service_workers='block',viewport={'width':320,'height':568});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p)
        ids=p.evaluate('WordamiWrittenPictures.ids()');assert len(ids)==10
        for g in ['m','f']:
          p.evaluate('g=>{S.me={g};personalise();}',g)
          for id in ids:
            p.evaluate(INSTALL,dict(id=id,type='type'));p.locator('.written-picture img').evaluate('(i)=>i.decode()');p.wait_for_timeout(180);im=p.locator('.written-picture img').bounding_box();ans=p.locator('#ans').bounding_box();foot=p.locator('#btn-check').bounding_box();head=p.locator('#sheet > .sheet-head').bounding_box();assert im['height']>=138 and im['y']>=head['y']+head['height'] and ans['y']>=im['y']+im['height'] and ans['y']+ans['height']<=foot['y'] and p.evaluate("document.querySelector('#stage').scrollWidth<=document.querySelector('#stage').clientWidth+1"),(id,im,ans,foot)
            assert ('female' in p.locator('.written-picture img').get_attribute('src'))==(g=='f')
            assert p.locator('[data-write-meaning-text]').is_hidden() and p.locator('[data-write-model-text]').is_hidden() and not p.locator('.write-letters').get_attribute('open')
            assert p.evaluate("!document.querySelector('#stage').innerText.includes(Q.queue[Q.idx].item.lt)")
            if id in ['u15a-2:0','u3c-1:2']:p.screenshot(path=str(OUT/f'{g}-{id.replace(":","-")}-320.png'))
            before=p.evaluate(SNAP,id);p.locator('#ans').fill(p.evaluate('Q.queue[Q.idx].item.lt'));submit(p);after=p.evaluate(SNAP,id);assert after['word']['lvl']==4 and after['recall']==1 and after['correct']==1 and after['queue'][0]['receipt']['kind']=='good'
            if id=='u15a-2:0':
                p.reload();ready(p);p.evaluate('resumePlace()');assert p.evaluate(SNAP,id)==after;assert p.locator('#btn-check').inner_text()=='Continue'
            rows.append(dict(case='known-picture-primary-and-ordinary-recall',g=g,id=id,passed=True))
        c.close()
        for mode in ['meaning','model','wrong','idk','contest']:
            print('Checking written '+mode,flush=True);c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate("S.me={g:'f'};personalise()");id='u15a-2:0';p.evaluate(INSTALL,dict(id=id,type='type'));before=p.evaluate(SNAP,id)
            if mode in ['meaning','model']:
                p.locator('[data-write-'+mode+']').click();p.locator('#ans').fill('Pending food draft');p.reload();ready(p);p.evaluate('resumePlace()');assert p.locator('#ans').input_value()=='Pending food draft' and p.locator('[data-write-'+mode+'-text]').is_visible() and p.evaluate('Q.queue[0].helped');p.locator('#ans').fill(p.evaluate('Q.queue[Q.idx].item.lt'));submit(p);after=p.evaluate(SNAP,id);assert after['word']==before['word'] and after['logs']==before['logs'] and after['recall']==0 and after['queue'][0]['context']['helped'];assert 'Completed with help' in p.locator('#fb-title').inner_text()
            elif mode=='idk':p.locator('#btn-idk').click();after=p.evaluate(SNAP,id);assert after['word']['lvl']==1
            else:
                p.locator('#ans').fill('Aš valgau mėsą.');submit(p);after=p.evaluate(SNAP,id);assert after['word']['lvl']==1 and after['missN']==1,(mode,after['word']['lvl'],after['missN'],p.locator('#fb-title').inner_text(),p.locator('#fb-ans').inner_text())
            p.reload();ready(p);p.evaluate('resumePlace()');restored=p.evaluate(SNAP,id);assert restored==after,{k:(after[k],restored[k]) for k in after if after[k]!=restored[k]};assert p.locator('#btn-check').inner_text()=='Continue'
            if mode=='contest':
                p.locator('#fb-ans .contest').click();after=p.evaluate(SNAP,id);assert after['word']['lvl']==3 and after['missN']==0 and after['queue'][0]['receipt']['kind']=='good';p.reload();ready(p);p.evaluate('resumePlace()');assert p.evaluate(SNAP,id)==after and p.locator('#fb-title').inner_text()=='Counted as right'
            if mode=='wrong':
                submit(p);p.locator('#stage .done').wait_for() # A one-card review leaves the miss for later, rather than immediate repetition.
            if mode in ['meaning','model']:
                submit(p);p.locator('#stage .done').wait_for();text=p.locator('#stage').inner_text();assert 'Assisted contextual practice' in text and '100%' not in text and 'Flawless' not in text
            rows.append(dict(case='help-draft-result-reload-and-counter-boundaries',mode=mode,passed=True));c.close()
        for mode in ['fresh','check','place','unreviewed','spanish']:
            c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang='+('es' if mode=='spanish' else 'lt'));ready(p)
            id='u15a-2:0' if mode not in ['unreviewed','spanish'] else p.evaluate("ITEMS.find(i=>i.lt==='kava').id") if mode=='unreviewed' else p.evaluate('ITEMS[0].id')
            p.evaluate(INSTALL,dict(id=id,type='type',fresh=mode=='fresh',mode=mode if mode in ['check','place'] else 'review'));assert p.locator('.written-picture').count()==0;rows.append(dict(case='definitions-assessments-unreviewed-and-spanish-preserved',mode=mode,passed=True));c.close()
        assert not errors,errors;b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,protected_sources=True,limits=['Ten reviewed first-person food meanings only; no blanket removal of English from ambiguous/abstract words.','Synthetic known-word/profile fixtures and browser input; no native accuracy or human proficiency claim.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))

if __name__=='__main__':main()

