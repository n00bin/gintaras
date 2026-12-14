"""Actual-app checks for image-first CV27/7/6 cues, roles, listening and offline delivery."""
import hashlib,http.server,json,re,threading,time
from functools import partial
from playwright.sync_api import sync_playwright
from check_moving_shopping_context import ROOT,Quiet,ready,FOUNDATIONS_SEED,SETUP

OUT=ROOT/'output/home-weekend-context-3.191';OUT.mkdir(parents=True,exist_ok=True)
ASSETS=json.loads((ROOT/'output/home-weekend-art-review-v6/bound.json').read_text(encoding='utf8')) if (ROOT/'output/home-weekend-art-review-v6/bound.json').exists() else json.loads((ROOT/'output/home-weekend-art-review-v6/candidate-manifest.json').read_text(encoding='utf8'))
if isinstance(ASSETS,dict) and 'assets' in ASSETS: ASSETS=ASSETS['assets']
HOLIDAY=json.loads((ROOT/'output/cv13-holiday-art-candidates-3.190/bound.json').read_text(encoding='utf8'))['assets']
IDS=['cv27:1','cv27:3','cv27:5','cv27:10','cv27:12','cv27:16','cv27:18',
     'cv7:1','cv7:7','cv7:9','cv7:11',
     'cv6:1','cv6:3','cv6:5o1-1','cv6:6','cv6:8','cv6:11',
     'cv13:1','cv13:3','cv13:5','cv13:7','cv13:11','cv13:13']
OWNERS={i:i.split(':')[0] for i in IDS}

def main():
    release=(ROOT/'index.html').read_text(encoding='utf8');assert "const APP_RELEASE='3.191';" in release and 'const APP_VERSION=263;' in release
    parent=ROOT/'output/reference-snapshot-3.186'
    for f in ['lang/es.js','course-path.js','learning-design.js','activity-core.js','unit-progress.js','unit-application.js','unit-application-content.js','lithuanian-dialogue-audio.js']:
        assert (ROOT/f).read_bytes()==(parent/f).read_bytes(),f
    old_lt=(parent/'lang/lt.js').read_text(encoding='utf8');new_lt=(ROOT/'lang/lt.js').read_text(encoding='utf8')
    old_lt=re.sub(r'(?m)^const SMAP=.*;$','SMAP',old_lt);new_lt=re.sub(r'(?m)^const SMAP=.*;$','SMAP',new_lt)
    new_lt=new_lt.replace("['p','Puiku! Ką ten veiksi?','Great! What will you do there?']","['p','Puiku! Su kuo?','Great! With whom?']",1)
    assert new_lt==old_lt,'The only authored native-source change is the reviewed cv13 question; SMAP must be regenerated for the fixed voice.'
    old=(parent/'index.html').read_text(encoding='utf8');new=release
    def norm(src):
        for pattern in [r"const APP_RELEASE='[^']+';",r'const APP_VERSION=\d+;',r"const WHATS_NEW='[^']*';"]:
            src=re.sub(pattern,'',src,count=1)
        return src
    oldfn=next(line for line in old.splitlines() if line.startswith('function qcPictureCue('))
    newfn=next(line for line in new.splitlines() if line.startswith('function qcPictureCue('))
    assert norm(new.replace(newfn,oldfn,1))==norm(old),'Main UI differences must be limited to release labels and the post-audio story-only cue gate.'
    module=json.loads((ROOT/'output/home-weekend-art-review-v6/candidate-manifest.json').read_text(encoding='utf8'))
    art=json.loads((ROOT/'output/judges/home-weekend-context-art-v6-3.186.json').read_text(encoding='utf8'))
    assert art['status']=='PASS_BOUNDED_ART_WITH_CONTEXT' and art['manifest']['sha256']==hashlib.sha256((ROOT/art['manifest']['path']).read_bytes()).hexdigest()
    assert len(module['assets'])==28 and len(art['assets'])==28
    for a in module['assets']:
        r=next(x for x in art['assets'] if x['id']==a['id']);assert r['decision']=='PASS_BOUNDED_ART_WITH_CONTEXT'
        assert hashlib.sha256((ROOT/a['asset']).read_bytes()).hexdigest()==a['export_sha256'],a['id']
    holiday_manifest=ROOT/'output/cv13-holiday-art-candidates-3.190/candidate-manifest.json'
    holiday_art=json.loads((ROOT/'output/judges/cv13-holiday-art-final-3.190.json').read_text(encoding='utf8'))
    assert holiday_art['status']=='PASS_BOUNDED_ART' and holiday_art['manifest']['sha256']==hashlib.sha256(holiday_manifest.read_bytes()).hexdigest()
    assert len(HOLIDAY)==len(holiday_art['assets'])==8
    for a in HOLIDAY:
        r=next(x for x in holiday_art['assets'] if x['id']==a['id']);assert r['decision']=='PASS_BOUNDED_ART_WITH_CONTEXT'
        assert hashlib.sha256((ROOT/a['asset']).read_bytes()).hexdigest()==a['export_sha256'],a['id']
    sources=['index.html','sw.js','lithuanian-dialogue-context.js','lang/lt.js','lang/es.js','audio/voices_manifest.json','audio/puck_cv13.mp3','tools/dialogue_cue_alt_text.json']
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in sources};rows=[]
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=srv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{srv.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);errors=[]
        source_context=b.new_context(service_workers='block');source_page=source_context.new_page();source_page.goto(url+'?lang=lt');ready(source_page)
        source_state=source_page.evaluate("()=>{const c=CONV_BY.cv13,question=c.all.find(x=>x.id==='cv13:2'),reply=c.all.find(x=>x.id==='cv13:3');return {question:question.lt,questionEn:question.en,reply:reply.lt,replyEn:reply.en,audio:SMAP.puck.cv13['cv13:2'],speaker:c.cast[0].voice}}")
        assert source_state['question']=='Puiku! Ką ten veiksi?' and source_state['questionEn']=='Great! What will you do there?'
        assert source_state['reply']=='Aš aplankysiu draugus.' and source_state['speaker']=='leonas' and source_state['audio'][1]>0
        response=source_page.evaluate("async()=>{const [a,m]=await Promise.all([fetch('audio/puck_cv13.mp3'),fetch('audio/voices_manifest.json').then(r=>r.json())]);return {ok:a.ok,size:(await a.arrayBuffer()).byteLength,text:m.puck_cv13['cv13:2']}}")
        assert response['ok'] and response['size']>1000 and response['text']==source_state['question'],response
        rows.append(dict(case='cv13-question-answer-and-fixed-voice-audio-map',passed=True,question=source_state['question'],reply=source_state['reply'],voice='puck'))
        source_context.close()
        for width,height in [(320,568),(390,844)]:
          c=b.new_context(service_workers='block',viewport={'width':width,'height':height});p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
          targets=p.evaluate("['cv27','cv7','cv6','cv13'].flatMap(owner=>CONV_BY[owner].all.filter(l=>l.kind==='m').map(l=>({owner,id:l.id})))")
          targets=[a for a in targets if a['id'] in IDS]
          for a in targets:
            for g in (['m','f'] if a['owner'] in ('cv27','cv13') else ['m']):
              p.evaluate(SETUP,dict(owner=a['owner'],id=a['id'],g=g));p.locator('#cin').wait_for(timeout=10000)
              assert p.locator('#turn .hint.big').inner_text()=='What do you say?',(a,g,p.locator('#turn').inner_text())
              assert p.locator('#turn [data-pen]').is_hidden(),(a,g)
              cue=p.locator('#msgs .qc-cue').last;assert cue.count()==1,(a,g,p.locator('#msgs').inner_text())
              images=cue.locator('.lv-pics img');assert images.count()>=1,(a,g)
              images.evaluate_all('(xs)=>Promise.all(xs.map(i=>i.decode()))')
              alt=cue.locator('[role="img"]').get_attribute('aria-label') if cue.locator('[role="img"]').count() else ''
              caption=cue.locator('.lv-essential');assert caption.is_visible() and caption.inner_text().strip(),(a,g)
              assert not any(x in p.locator('#turn').inner_text() for x in ['Say yes','Say no','Tell her','Ask where']), (a,p.locator('#turn').inner_text())
              assert 'counter-time-v6' not in ' '.join(images.evaluate_all('(xs)=>xs.map(i=>i.src)')) if not (a['owner']=='cv6' and a['id']=='cv6:5o1-1') else True
              box=images.first.bounding_box();field=p.locator('#cin').bounding_box();assert box['width']>=70 and box['height']>=70,(a,g,box)
              assert p.evaluate("document.querySelector('#stage').scrollWidth<=document.querySelector('#stage').clientWidth+1"),(a,g,width)
              p.screenshot(path=str(OUT/f"story-{width}-{a['id'].replace(':','-')}-{g}.png"))
              rows.append(dict(case='actual-story-prompt-image-and-functional-caption',width=width,id=a['id'],g=g,alt=alt,caption=caption.inner_text(),passed=True));p.evaluate('stopConv()')
          choices=[('cv27','cv27:8'),('cv27','cv27:14'),('cv7','cv7:3'),('cv7','cv7:5'),('cv6','cv6:5'),('cv13','cv13:9')]
          for owner,id in choices:
            p.evaluate(SETUP,dict(owner=owner,id=id));p.locator('[data-ch]').first.wait_for();opts=p.locator('.choice-visual svg');assert opts.count()>=2
            for svg in opts.all():
                assert svg.evaluate('(e)=>e.querySelector("image")?.getAttribute("href")'),(owner,id)
            labels=[x.get_attribute('aria-label') for x in p.locator('[data-ch]').all()];assert all(labels),(owner,id,labels)
            assert not any(x.strip() for x in p.locator('[data-ch]').all_text_contents()),(owner,id,p.locator('#turn').inner_text())
            if owner=='cv27' and id=='cv27:8':
                refs=[x.get_attribute('href') for x in p.locator('.choice-visual image').all()];assert refs[0]!=refs[1],refs
            p.screenshot(path=str(OUT/f'choice-{width}-{id.replace(":","-")}.png'));rows.append(dict(case='image-only-semantic-choice-with-accessible-name',width=width,id=id,labels=labels,passed=True));p.evaluate('stopConv()')
          # Explicit English assistance remains opt-in; reading it awards nothing.
          p.evaluate(SETUP,dict(owner='cv27',id='cv27:5',g='f'));p.locator('#cin').wait_for();before=p.evaluate("JSON.stringify({items:S.items,replies:S.replies,logs:reviewLogSince(0),xp:S.xp})")
          p.locator('#turn [data-prompt]').click();assert p.locator('#turn [data-pen]').is_visible();assert p.evaluate("JSON.stringify({items:S.items,replies:S.replies,logs:reviewLogSince(0),xp:S.xp})")==before
          rows.append(dict(case='optional-English-help-no-credit',width=width,passed=True));c.close()
        # Keep the counterproposal art separate from the immediate, neutral reply cue.
        p=b.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
        p.evaluate(SETUP,dict(owner='cv6',id='cv6:5o1-1',g='f'));p.locator('#cin').wait_for(timeout=10000)
        source=p.evaluate("({quick:CV.quick,reply:CV.c.live.replyBeats['cv6:5o1-1'][0].join('|'),story:CV.c.live.storyReplyBeats['cv6:5o1-1'][0].join('|')})")
        assert 'cinema-invite-v6' in source['reply'] and 'counter-time-v6' not in source['reply']
        assert 'counter-time-v6' in source['story'] and 'accept-seven-v6' in source['story'] and not source['quick']
        rows.append(dict(case='counter-cue-separate-from-unrevealed-reply',passed=True));p.close()
        # In listening Quick, the 8→7 answer cue is held back; only neutral scene art appears before the reply audio.
        c=b.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
        p.evaluate(SETUP,dict(owner='cv6',id='cv6:5o1-1',g='f',ear=True,quick=True));p.locator('#cin').wait_for(timeout=10000)
        assert p.locator('#msgs [data-ear]').count()==1,'This is the intended hidden incoming listening case.'
        srcs=' '.join(p.locator('#msgs .qc-cue img').evaluate_all('(xs)=>xs.map(i=>i.src)'))
        assert 'cinema-invite-v6' in srcs and 'counter-time-v6' not in srcs and 'accept-seven-v6' not in srcs,srcs
        assert p.locator('.qc-cue .lv-essential').inner_text()=='Meeting time · respond'
        rows.append(dict(case='hidden-counter-audio-not-disclosed-by-image-hint',passed=True));c.close()
        # Cache and decode every bound dialogue image, then reload and confirm an image cue remains offline.
        c=b.new_context(viewport={'width':390,'height':844});p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000)
        required_files=[a['asset'] for a in ASSETS]+[a['asset'] for a in HOLIDAY]
        offline=p.evaluate("files=>Promise.all(files.map(async f=>{const i=new Image();i.src=f;await i.decode();const r=await fetch(f);const b=await caches.match(f);return {file:f,ok:r.ok,cached:!!b};}))",required_files)
        assert len(offline)==36 and all(x['ok'] and x['cached'] for x in offline),offline
        c.set_offline(True);p.reload();ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner='cv13',id='cv13:3',g='f',quick=True));p.locator('#cin').wait_for();assert p.locator('#msgs .qc-cue img').count()>0
        rows.append(dict(case='all36-exact-image-cache-and-offline-quick-reload',files=len(offline),passed=True));c.set_offline(False);c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=es');ready(p)
        assert p.evaluate("CONVS.every(c=>!c.__dialogueContext)||CONVS.every(c=>['cv27','cv7','cv6','cv13'].includes(c.id)?c.live?.compact:!c.live)")
        assert p.evaluate("!WordamiDialogueCues.files().filter(f=>f.includes('lt-dialogue-')&&(f.includes('-v6.webp')||['holiday-seaside-v1','visit-friends-v1','one-week-v1','no-train-choose-bus-v1','invite-yes-fun-v1','invite-think-v1','tomorrow-work-v1','good-luck-bye-v1'].some(k=>f.includes(k)))).some(f=>offlineFiles().includes(absUrl(f)))")
        rows.append(dict(case='Spanish-course-context-and-cache-isolation',passed=True));assert not errors,errors;c.close();b.close()
    finally:srv.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in sources}
    verification={'passed':True,'build':'3.191/263','sources_sha256':hashes,'cases':rows,'errors':errors,'limits':['Actual browser UI, typed source replies, loaded images, profile fixtures and cache behavior are bounded software evidence; images do not prove comprehension or spontaneous speaking.','Concise captions identify every required communicative act; scene images carry the main semantic cue and English model help remains explicit and optional.','The exact seven crop bounds and each candidate image are hash-bound. Phone tests use320×568and390×844; no native-device accessibility matrix.','The cinema 8→7 answer image is shown in story only after the counterproposal is revealed in the story; Quick listening uses neutral scene art before any incoming content is revealed.','The cv13 question/reply/audio are corrected and eight art-reviewed images show the authored holiday actions; sunny season, one-week duration, next-day and farewell cues require the visible functional captions.','Spanish receives no Lithuanian dialogue context. Native CEFR path, FSRS and earned progress are source-guarded.']}
    (OUT/'verification.json').write_text(json.dumps(verification,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps({'passed':True,'cases':len(rows),'bound_images':36,'offline_images':36}))

if __name__=='__main__':main()
