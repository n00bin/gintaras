"""Bounded actual-app checks for image hints, visual branches and isolation in cv29/cv30."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_moving_shopping_context import ROOT,Quiet,ready,FOUNDATIONS_SEED,SETUP

OUT=ROOT/'output/home-weekend-context-3.194';OUT.mkdir(parents=True,exist_ok=True)
BOUND=json.loads((ROOT/'output/cv29-cv30-art-candidates-3.191/bound.json').read_text(encoding='utf8'))
NAMES=[x['asset_key'] for x in BOUND['assets']]
IDS=[x['source_binding'] for x in json.loads((ROOT/'output/judges/cv29-cv30-art-review-3.192.json').read_text(encoding='utf8'))['assets']]
CHOICES=[('cv29','cv29:5'),('cv30','cv30:3'),('cv30','cv30:8')]
FILES=['index.html','sw.js','lithuanian-dialogue-context.js','lang/lt.js','lang/es.js','tools/dialogue_cue_alt_text.json']
BUILD='3.194/266'
BOUND_BUILD='3.192/264'

def main():
    assert BOUND['build']==BOUND_BUILD and BOUND['status']=='BOUND_PENDING_ACTUAL_APP_REVIEW'
    review=json.loads((ROOT/BOUND['art_review']).read_text(encoding='utf8'))
    manifest=ROOT/BOUND['manifest'];assert review['manifest']['sha256']==hashlib.sha256(manifest.read_bytes()).hexdigest()
    art=json.loads(manifest.read_text(encoding='utf8'));assert len(art['assets'])==16
    for x in BOUND['assets']:
        assert x['asset_key'] in NAMES
        assert hashlib.sha256((ROOT/x['asset']).read_bytes()).hexdigest()==x['export_sha256']
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES};rows=[];errors=[]
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=srv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{srv.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True)
        for width,height in [(320,568),(390,844)]:
          c=b.new_context(service_workers='block',viewport={'width':width,'height':height});p=c.new_page();p.on('pageerror',lambda e:errors.append(e.stack or str(e)));p.goto(url+'?lang=lt')
          try: ready(p)
          except Exception as exc:
            diagnostic=p.evaluate("async()=>{let text=await fetch('lang/lt.js').then(r=>r.text());try{new Function(text);return {compile:'ok',chars:text.length};}catch(e){return {compile:e.toString(),stack:e.stack};}}")
            raise AssertionError({'ready_error':str(exc),'page_errors':errors,'language_diagnostic':diagnostic,'title':p.title(),'splash':p.locator('#splash').inner_text() if p.locator('#splash').count() else 'missing'}) from exc
          p.evaluate(FOUNDATIONS_SEED)
          source=p.evaluate("()=>['cv29','cv30'].map(id=>{let c=CONV_BY[id];return {id,cast:c.cast.map(x=>[x.name,x.voice]),ids:c.all.filter(x=>x.kind==='m').map(x=>x.id),live:!!c.__dialogueContext,beats:Object.keys(c.live.beats),replies:Object.keys(c.live.replyBeats),images:c.live.pics}})")
          assert all(x['live'] for x in source) and len(source[0]['ids'])==7 and len(source[1]['ids'])==9,source
          assert 'Agree about next time' in p.evaluate("BYID['cv30:10'].hint") and 'Promise' not in p.evaluate("BYID['cv30:10'].hint")
          for id in IDS:
            owner=id.split(':')[0]
            for g in ['m','f']:
              p.evaluate(SETUP,dict(owner=owner,id=id,g=g));p.locator('#cin').wait_for(timeout=10000)
              assert p.locator('#turn .hint.big').inner_text()=='What do you say?',(id,g,p.locator('#turn').inner_text())
              cue=p.locator('#msgs .qc-cue').last;assert cue.count()==1,(id,g,p.locator('#msgs').inner_text())
              images=cue.locator('.lv-pics img');role_images=cue.locator('.qc-role-visual image')
              assert images.count()+role_images.count()>=1,(id,g)
              if images.count():
                images.evaluate_all('(xs)=>Promise.all(xs.map(i=>i.decode()))')
                assert all('lt-dialogue-' in i for i in images.evaluate_all('(xs)=>xs.map(i=>i.src)')),(id,g)
                imgalt=images.first.get_attribute('alt');assert imgalt and imgalt!='Conversation context',(id,g,imgalt)
              else:
                role_images.evaluate_all('(xs)=>Promise.all(xs.map(i=>{const n=new Image();n.src=i.getAttribute("href");return n.decode()}))')
                imgalt=cue.locator('.qc-role-visual').get_attribute('aria-label')
              caption=cue.locator('.lv-essential');assert caption.is_visible() and caption.inner_text().strip(),(id,g)
              assert p.evaluate("document.querySelector('#stage').scrollWidth<=document.querySelector('#stage').clientWidth+1")
              rows.append(dict(case='image-context-before-reply-actor-neutral-profile',id=id,g=g,width=width,files=images.count()+role_images.count(),alt=imgalt,caption=caption.inner_text(),passed=True))
              p.evaluate('stopConv()')
          for owner,cid in CHOICES:
            p.evaluate("a=>{stopConv();S.me={g:'f',name:'Ava'};personalise();const c=CONV_BY[a.owner],K=cvKeys(c),ln=c.all.find(x=>x.id===a.id),now=Date.now();S.replies={};S.convs[a.owner]={};save();startConv(c.id,'text',null,{id:c.id,mode:'text',i:0,lines:[K.r.get(ln)],mistakes:0,turns:0,heard:0,peeks:0,played:[],startedAt:now});}",dict(owner=owner,id=cid))
            buttons=p.locator('[data-ch]');p.locator('[data-ch]').first.wait_for(timeout=10000);assert buttons.count()==2
            assert not any(t.strip() for t in buttons.all_text_contents()),(owner,cid,buttons.all_text_contents())
            assert all(x.get_attribute('aria-label') for x in buttons.all()),(owner,cid)
            assert all(x.locator('.choice-visual image').count()==1 for x in buttons.all()),(owner,cid)
            for x in buttons.all():
              x.locator('.choice-visual image').evaluate('(i)=>{const n=new Image();n.src=i.getAttribute("href");return n.decode()}')
            rows.append(dict(case='image-only-semantic-choice-accessible-name',owner=owner,id=cid,labels=[x.get_attribute('aria-label') for x in buttons.all()],passed=True));p.evaluate('stopConv()')
          # On both gender profiles, actor names and casts stay fixed while the illustrated learner role is neutral.
          for g in ['m','f']:
            p.evaluate(SETUP,dict(owner='cv30',id='cv30:10',g=g));p.locator('#cin').wait_for()
            assert p.evaluate("CONV_BY.cv30.cast[0].name==='Rūta'&&CONV_BY.cv29.cast[0].name==='Jonas'")
            assert p.locator('#msgs .qc-cue img').first.get_attribute('src').endswith('next-time-apology-v1.webp')
            rows.append(dict(case='gender-selection-keeps-fixed-cast-and-neutral-cue',g=g,passed=True));p.evaluate('stopConv()')
          # Optional English assistance remains opt-in and does not change saved learning state.
          p.evaluate(SETUP,dict(owner='cv29',id='cv29:1',g='f'));p.locator('#cin').wait_for();before=p.evaluate("JSON.stringify({items:S.items,replies:S.replies,logs:reviewLogSince(0),xp:S.xp})")
          p.locator('#turn [data-prompt]').click();assert p.locator('#turn [data-pen]').is_visible()
          assert p.evaluate("JSON.stringify({items:S.items,replies:S.replies,logs:reviewLogSince(0),xp:S.xp})")==before
          rows.append(dict(case='optional-English-hint-no-credit',passed=True));c.close()
        # Actual Quick chat receives the image before answer entry, without displaying English as its primary prompt.
        c=b.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
        for id in IDS:
          owner=id.split(':')[0];p.evaluate(SETUP,dict(owner=owner,id=id,g='m',quick=True));p.locator('#cin').wait_for(timeout=10000)
          assert p.locator('#turn .hint.big').inner_text()=='What do you say?',(id,p.locator('#turn').inner_text())
          cue=p.locator('#msgs .qc-cue').last;assert cue.count()==1 and cue.locator('.lv-pics img,.qc-role-visual image').count()>=1,(id,p.locator('#msgs').inner_text())
          cue.locator('.lv-pics img').evaluate_all('(xs)=>Promise.all(xs.map(i=>i.decode()))')
          cue.locator('.qc-role-visual image').evaluate_all('(xs)=>Promise.all(xs.map(i=>{const n=new Image();n.src=i.getAttribute("href");return n.decode()}))')
          rows.append(dict(case='quick-chat-picture-hint-before-answer',id=id,passed=True));p.evaluate('stopConv()')
        c.close()
        # Spanish context stays isolated.
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=es');ready(p)
        assert p.evaluate("!CONV_BY.cv29.__dialogueContext&&!CONV_BY.cv30.__dialogueContext")
        rows.append(dict(case='Spanish-context-isolation',passed=True));assert not errors,errors;c.close();b.close()
    finally:srv.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES}
    verification={'passed':True,'build':BUILD,'sources_sha256':hashes,'art_manifest_sha256':review['manifest']['sha256'],'cases':rows,'errors':errors,'limits':['Browser fixtures, UI and asset decode establish bounded software behavior, not durable recall, natural speaking or CEFR attainment.','All generated scene art is actor-neutral and both learner-gender profiles retain the named Lithuanian speakers.','Picture cues precede answers in the tested story and Quick chat paths; the existing first-encounter scaffold and opt-in English support remain intact.','CEFR sequencing, spaced repetition, saved progress, grading and Spanish source data are guarded separately.']}
    (OUT/'verification.json').write_text(json.dumps(verification,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps({'passed':True,'build':BUILD,'cases':len(rows),'image_bindings':len(BOUND['assets'])}))
if __name__=='__main__':main()
