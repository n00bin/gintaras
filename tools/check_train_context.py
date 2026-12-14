"""Train intentions, fixed passenger, current learner role, unknown time and recovery."""
import hashlib,http.server,json,sys,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_moving_shopping_context import ROOT,Quiet,SETUP,ready,FOUNDATIONS_SEED,SNAP
import check_dialogue_context_flows as flows
OUT=ROOT/'output/train-context-3.184';OUT.mkdir(parents=True,exist_ok=True)
FILES=['index.html','sw.js','lithuanian-dialogue-context.js','tools/dialogue_cue_alt_text.json','lang/lt.js','lang/es.js']

def main():
 hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES}
 parent=ROOT/'output/reference-snapshot-3.183';old=(parent/'index.html').read_text(encoding='utf8');new=(ROOT/'index.html').read_text(encoding='utf8')
 for f in ['lang/lt.js','lang/es.js','activity-core.js','unit-progress.js','unit-application.js','unit-application-content.js','course-path.js','learning-design.js','lithuanian-dialogue-audio.js']:
  assert (ROOT/f).read_bytes()==(parent/f).read_bytes(),f
 for start,end in [('function whyWrong(','function check(){'),('const FW=','/* Every answer is logged'),('function grade(','/* Answers are saved'),('function replyOk(','function convTurn('),('function qcGrade(','function qcFinish('),('function makeDone(','/* (Round 10) right in another way'),('function theirLine(','/* the words they'),('function say(item,','/* In conversations you speak')]:
  oi=old.index(start);oz=old.index(end,oi);ni=new.index(start);nz=new.index(end,ni)
  assert oz>oi and nz>ni and old[oi:oz]==new[ni:nz],start
 rows=[];s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
 try:
  with sync_playwright() as w:
   b=w.chromium.launch(channel='chrome',headless=True);errors=[]
   if '--flows' in sys.argv:
    flows.CASES=[];stories=[flows.story(b,url,'cv26',g,branch) for g,branch in [('f',0),('m',1),('m',0),('f',1)]];b.close();result=dict(passed=True,sources_sha256=hashes,stories=stories,limits=['Four representative authored paths cover both learner genders and both work-role branches; not spontaneous speech or human transfer.'])
   else:
    for width,height in [(320,568),(390,844)]:
     c=b.new_context(service_workers='block',viewport=dict(width=width,height=height));p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
     targets=p.evaluate("CONV_BY.cv26.all.filter(l=>['m','c'].includes(l.kind)).map(l=>({id:l.id,kind:l.kind}))")
     for quick in [False,True]:
      for target in targets:
       if quick and target['kind']=='c':continue
       p.evaluate(SETUP,dict(owner='cv26',id=target['id'],quick=quick));p.wait_for_function("document.querySelector('#cin')||document.querySelector('[data-ch]')");p.wait_for_timeout(100)
       panel=p.locator('#msgs .lv-beat').last;pic=panel.locator('.qc-role-visual') if panel.locator('.qc-role-visual').count() else panel.locator('.lv-pics img').last
       pic.locator('img').evaluate_all('(xs)=>Promise.all(xs.map(i=>i.decode()))') if pic.locator('img').count() else None
       box=pic.bounding_box();cap=panel.locator('.lv-essential');assert cap.is_visible();assert box['height']>=111 and box['x']>=0 and box['x']+box['width']<=width+1
       if not quick:
        goals=p.locator('#lv-goals').bounding_box()
        if box['y']<goals['y']+goals['height']-2:
         failure=dict(passed=False,finding='TRAIN-STORY-OUTGOING-CUE-CLIPPED',sources_sha256=hashes,id=target['id'],width=width,picture=box,goals=goals)
         (OUT/'outgoing-layout-baseline.json').write_text(json.dumps(failure,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
         raise AssertionError(failure)
       footer=p.locator('#btn-check').bounding_box();assert p.evaluate("document.querySelector('#stage').scrollWidth<=document.querySelector('#stage').clientWidth+1")
       if target['kind']=='c':
        assert all(x.bounding_box()['y']+x.bounding_box()['height']<=footer['y']+1 for x in p.locator('[data-ch]').all())
       else:
        field=p.locator('#cin').bounding_box();assert cap.bounding_box()['y']+cap.bounding_box()['height']<=field['y']+1 and field['y']+field['height']<=footer['y']+1
        assert p.locator('#turn [data-pen]').is_hidden() and p.locator('#turn .hint.big').inner_text()=='What do you say?'
       if target['id']=='cv26:3':assert 'reason is unknown' in cap.inner_text()
       if target['id']=='cv26:11':
        assert cap.inner_text()=='Agnė’s finishing time is unknown.'
        if quick:assert p.evaluate('CV.card.they===null&&!CV.ear') and p.locator('#msgs .msg.them').count()==0
        else:assert panel.get_attribute('data-story-outgoing')=='cv26:11' and panel.locator('.msg.them').count()==0 and p.locator('[data-story-outgoing="cv26:11"]').count()==1
        assert not any(x in panel.inner_text().lower() for x in ['twelve','12:00','tells you how long'])
       p.screenshot(path=str(OUT/f'phone-{width}-{int(quick)}-{target["id"].replace(":","-")}.png'));rows.append(dict(case='phone-intention-caption-input-and-outgoing-rejoin',width=width,quick=quick,id=target['id'],passed=True))
     c.close()
    c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
    for g in ['m','f','m']:
     p.evaluate(SETUP,dict(owner='cv26',id='cv26:10o0',g=g));p.locator('#cin').wait_for();assert p.evaluate("BYID['cv26:10o0'].lt")==('Aš esu mokytoja.' if g=='f' else 'Aš esu mokytojas.')
     assert 'saved work/study role' in p.locator('.lv-essential').last.inner_text();assert p.evaluate("CONV_BY.cv26.cast[0].name==='Agnė'&&BYID['cv26:2'].lt==='Ačiū. Aš labai pavargusi.'&&BYID['cv26:6'].lt==='Aš dirbu ligoninėje. Aš esu slaugytoja.'&&S.me.job==='teacher'")
     rows.append(dict(case='current-profile-gender-and-fixed-female-passenger',g=g,passed=True))
    for id,said in [('cv26:1','Ne.'),('cv26:3','Kur?'),('cv26:5','Kada tu dirbi?'),('cv26:10o0','Aš ieškau darbo.'),('cv26:11','Kur tu dirbi?')]:
     p.evaluate(SETUP,dict(owner='cv26',id=id));p.locator('#cin').wait_for();before=p.evaluate(SNAP);p.locator('#cin').fill(said);p.locator('#btn-check').click();p.wait_for_timeout(250);assert p.evaluate('CV.played.length===0&&CV.mistakes===1') and p.evaluate(SNAP)==before;rows.append(dict(case='wrong-permission-question-role-or-time-target-no-awards',id=id,passed=True))
    for id in ['cv26:5','cv26:7']:
     p.evaluate(SETUP,dict(owner='cv26',id=id,quick=True,ear=True));p.locator('#cin').wait_for();assert p.evaluate('CV.ear&&!CV.peekedEar') and p.locator('.earlt').is_hidden();alts=' '.join(p.locator('#msgs img').evaluate_all('(xs)=>xs.map(i=>i.alt)'));assert not any(x in alts.lower() for x in ['hospital','nurse','twelve','12:00','tells you how long']);rows.append(dict(case='incoming-work-details-not-preprinted-in-visual-alt',id=id,passed=True))
    for quick in [False,True]:
     p.evaluate(SETUP,dict(owner='cv24',id='cv24:6',quick=quick));p.locator('#cin').wait_for();panel=p.locator('#msgs .lv-beat').last;assert panel.locator('.lv-essential').inner_text()=='Offered bag: left. Your practice bag: right.'
     if not quick:assert panel.get_attribute('data-story-outgoing')=='cv24:6' and panel.locator('.msg.them').count()==0
     rows.append(dict(case='prior-luggage-outgoing-context-survives',quick=quick,passed=True))
     p.evaluate(SETUP,dict(owner='cv20',id='cv20:16o1',quick=quick));p.locator('#cin').wait_for();text=p.locator('#msgs .lv-essential').last.inner_text();assert 'Birutė relays his question to you.' in text and 'Adult practice age.' in text;rows.append(dict(case='prior-essential-narrator-and-age-context-survives',quick=quick,passed=True))
    c.close();c=b.new_context();p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller');p.evaluate(FOUNDATIONS_SEED)
    for id in ['cv26:10o0','cv26:10o1','cv26:11']:
     p.evaluate(SETUP,dict(owner='cv26',id=id));p.locator('#cin').wait_for();p.locator('[data-prompt]').click();p.locator('#cin').fill('Darbas — nebaigtas atsakymas');before=p.evaluate(SNAP);profile=p.evaluate('JSON.stringify(S.me)');c.set_offline(True);p.reload();ready(p);p.evaluate('startConv("cv26","text",null,cvSaved())');p.locator('#cin').wait_for();assert p.locator('#cin').input_value()=='Darbas — nebaigtas atsakymas' and p.locator('[data-pen]').is_visible() and p.locator('.lv-essential').last.is_visible();assert p.evaluate(SNAP)==before and p.evaluate('JSON.stringify(S.me)')==profile;rows.append(dict(case='selected-role-or-unknown-time-help-draft-offline',id=id,passed=True));c.set_offline(False)
    assert p.evaluate("()=>Promise.all(WordamiDialogueCues.files().map(async f=>{const i=new Image();i.src=f;await i.decode();return readyPlan().files.includes(absUrl(f))&&offlineFiles().includes(absUrl(f));})).then(xs=>xs.every(Boolean))");count=p.evaluate('WordamiDialogueCues.files().length');c.close()
    c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=es');ready(p);assert p.evaluate("CONVS.every(c=>!c.__dialogueContext&&!c.replyContextNotes)&&!WordamiDialogueCues.files().filter(f=>f.includes('/lt-context-')).some(f=>offlineFiles().includes(absUrl(f)))");rows.append(dict(case='spanish-native-and-offline-plan-isolation',passed=True));c.close();assert not errors,errors;b.close()
    result=dict(passed=True,sources_sha256=hashes,cases=rows,offline_files=count,limits=['Authored mature/taught fixtures and browser geometry/recovery, not human comprehension or native pronunciation.','The optional post-reply explanation remains guided support; this image batch does not turn the non-answer into an aligned finishing-time answer.','Full keyboard/native-device accessibility and spontaneous transfer remain beyond the scoped checks.'])
 finally:s.shutdown()
 assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES}
 (OUT/('flows-verification.json' if '--flows' in sys.argv else 'verification.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(result.get('cases',[])),stories=len(result.get('stories',[])))))

if __name__=='__main__':main()
