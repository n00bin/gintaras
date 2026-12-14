"""Native/context checkpoints, finite shorter replies, branch/profile cues and durable help."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_dialogue_context import ROOT,Quiet,RELEASE,ready,FOUNDATIONS_SEED,SETUP,snap
OUT=ROOT/('output/food-directions-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
CASES=[('cv22','cv22:16','Paduok druską, prašau.'),('cv22','cv22:20','Labai skanu!'),('cv3','cv3:1','Staliuką dviem, prašau.'),('cv3','cv3:13','Skanu, ačiū!'),('cv3','cv3:20','Gerai!'),('cv4','cv4:0','Atsiprašau!')]
FILES=['index.html','sw.js','lithuanian-dialogue-context.js','lithuanian-dialogue-audio.js','lang/lt.js','lang/es.js']

def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES};rows=[]
    for f in ['lang/lt.js','lang/es.js','course-path.js','learning-design.js','activity-core.js']:
        assert (ROOT/f).read_bytes()==(ROOT/'output/reference-snapshot-3.165'/f).read_bytes(),f
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
        checkpoints=p.evaluate("['cv22','cv3','cv4'].flatMap(owner=>CONV_BY[owner].lines.filter(l=>['m','c'].includes(l.kind)).map(l=>({owner,id:l.id,kind:l.kind})))")
        assert len(checkpoints)==29
        for arg in checkpoints:
            print('Checking native checkpoint '+arg['id'],flush=True);p.evaluate(SETUP,arg);p.wait_for_function("document.querySelector('#cin')||document.querySelector('[data-ch]')")
            p.locator('#msgs .lv-pics img').evaluate_all('(imgs)=>Promise.all(imgs.map(i=>i.decode()))')
            if arg['kind']=='m':assert p.locator('#turn [data-pen]').is_hidden() and p.locator('#turn .hint.big').inner_text()=='What do you say?'
            else:
                assert p.locator('.choice-visual svg').count()==2
                assert not any(t.strip().replace('✓','') for t in p.locator('[data-ch]').all_text_contents())
            assert not p.evaluate("[...document.images].some(i=>i.src.includes('dialogue:'))")
            rows.append(dict(case='native-primary',**arg,passed=True));p.evaluate('stopConv()')
        for g in ['m','f']:
            p.evaluate(SETUP,dict(owner='cv22',id='cv22:22',g=g))
            assert ('female' in p.locator('[data-ch="1"] image').get_attribute('href'))==(g=='f')
            p.evaluate('stopConv()');p.evaluate(SETUP,dict(owner='cv3',id='cv3:10',g=g))
            assert ('female' in p.locator('[data-ch="0"] image').get_attribute('href'))==(g=='f')
            assert p.evaluate("BYID['cv3:9'].lt") == ('Ar jūs alergiška?' if g=='f' else 'Ar jūs alergiškas?')
            assert p.evaluate("BYID['cv22:4'].lt")==('Malonu! Ar esi alkana?' if g=='f' else 'Malonu! Ar esi alkanas?')
            rows.append(dict(case='profile-cues-and-paired-question',g=g,passed=True));p.evaluate('stopConv()')
        assert p.evaluate("CONV_BY.cv22.live.beats['cv22:15'][0][0]==='dialogue:salt-request-v1'&&CONV_BY.cv3.live.beats['cv3:0'][0][0]==='dialogue:table-two-v1'&&CONV_BY.cv4.live.beats['cv4:3'][0][0]==='dialogue:straight-left-station-v1'&&CONV_BY.cv4.live.beats['cv4:8'][0][0]==='dialogue:here-there-station-v1'")
        assert not errors,errors;c.close()
        for owner,id,text in CASES:
          for quick in [False,True]:
            if quick and id=='cv4:0':continue # First-turn attention opener has no preceding partner message for Quick.
            print('Checking shorter reply '+id+' '+str(quick),flush=True);c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner=owner,id=id,quick=quick));p.locator('#cin').wait_for();before=snap(p,id)
            actual=p.evaluate('t=>[...new Set(replyParts(t).map(p=>p.item.id))]',text)
            copied=p.evaluate("t=>{const line=CV.quick?CV.card.they:CV.prevP;return !!line&&(' '+norm(line.lt)+' ').includes(' '+norm(t)+' ');}",text)
            p.locator('#cin').fill(text);p.locator('#btn-check').click();p.wait_for_function('CV.played.length>0');after=snap(p,id)
            if quick:assert after['graded']==1 and after['right']==1 and after['reply']['lvl']==4,(id,after['graded'],after['right'],after['reply'])
            else:assert after['reply']==before['reply'] and after['played'][-1]['res'] is True and after['played'][-1]['contextSuccess'] is True,(id,after['played'])
            changed=[i for i in before['items'] if before['items'][i]!=after['items'][i]];assert set(changed)==(set() if copied else set(actual)),(id,changed,actual,copied)
            assert after['played'][-1]['said']==text
            p.reload();ready(p);restored=snap(p,id);assert restored['items']==after['items'] and restored['logs']==after['logs'] and restored['reply']==after['reply']
            rows.append(dict(case='shorter-reply-supplied-words-history-reload',id=id,quick=quick,passed=True));c.close()
        for owner,id,text in [('cv3','cv3:1','Staliuką trims, prašau.'),('cv22','cv22:16','Sąskaitą, prašau.'),('cv4','cv4:2','Kur restoranas?')]:
            c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner=owner,id=id));p.locator('#cin').wait_for();before=snap(p,id);p.locator('#cin').fill(text);p.locator('#btn-check').click();after=snap(p,id);assert after['items']==before['items'] and after['reply']==before['reply'] and after['mistakes']==1;rows.append(dict(case='meaning-changing-negative',id=id,passed=True));c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner='cv22',id='cv22:16'));p.locator('#cin').wait_for();p.locator('[data-prompt]').click();p.locator('#cin').fill('Pending salt reply');before=snap(p,'cv22:16');p.reload();ready(p);p.evaluate("startConv('cv22','text',null,cvSaved())");p.locator('#cin').wait_for();assert p.locator('#cin').input_value()=='Pending salt reply' and p.locator('[data-pen]').is_visible();p.locator('#cin').fill('Paduok druską, prašau.');p.locator('#btn-check').click();after=snap(p,'cv22:16');assert before['items']==after['items'] and before['reply']==after['reply'];rows.append(dict(case='requested-help-and-draft-reload-no-memory-boost',passed=True));c.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES}
    (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Known-word/overdue fixtures and typed responses; not spontaneous learner language or retention evidence.','Quick excludes the first attention opener without a previous native partner line.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))

if __name__=='__main__':main()
