"""Luggage referents, fictional family roles, short replies, clean alt and recovery."""
import hashlib,http.server,json,threading,sys
from functools import partial
from playwright.sync_api import sync_playwright
from check_moving_shopping_context import ROOT,Quiet,SETUP,ready,FOUNDATIONS_SEED,SNAP
import check_dialogue_context_flows as prior
OUT=ROOT/'output/luggage-family-3.182';OUT.mkdir(parents=True,exist_ok=True)
ALIASES=[('cv24','cv24:1','Kur mano lagaminas?'),('cv24','cv24:10','Tai mano lagaminas!'),('cv25','cv25:10o0','Aš turiu brolį.'),('cv25','cv25:10o1','Aš turiu seserį.'),('cv25','cv25:12o0','Aš turiu du vaikus.'),('cv25','cv25:12o1','Aš turiu dukrą.'),('cv25','cv25:14','Labai mieli.')]
CAPTIONS={'cv24:6':'Offered bag: left. Your practice bag: right.','cv24:8':'Offered bag: left. Your practice bag: right.','cv24:12':'Use your saved name.','cv25:10o0':'Practice sibling: a brother; cheerful.','cv25:10o1':'Practice sibling: a sister; very clever.','cv25:10o2':'Practice sibling role: none.','cv25:10o0-1':'Practice sibling: a brother; cheerful.','cv25:10o1-1':'Practice sibling: a sister; very clever.','cv25:12o0':'Practice role: parent of two children.','cv25:12o1':'Practice role: parent of a daughter.','cv25:12o2':'Practice role: no children.'}
FILES=['index.html','sw.js','lithuanian-dialogue-context.js','lang/lt.js','lang/es.js']
def main():
 hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES};parent=ROOT/'output/reference-snapshot-3.181';old=(parent/'index.html').read_text(encoding='utf8');new=(ROOT/'index.html').read_text(encoding='utf8')
 for f in ['lang/lt.js','lang/es.js','activity-core.js','unit-progress.js','unit-application.js','unit-application-content.js','course-path.js','learning-design.js','lithuanian-dialogue-audio.js']:assert (ROOT/f).read_bytes()==(parent/f).read_bytes(),f
 for a,z in [('const FW=','/* Every answer is logged'),('function grade(','/* Answers are saved'),('function replyOk(','function convTurn('),('function qcGrade(','function qcFinish('),('function makeDone(','/* (Round 10) right in another way'),("else if(ex.type==='make'){","else if(ex.type==='intro'&&functionCue")]:assert old[old.index(a):old.index(z)]==new[new.index(a):new.index(z)],a
 rows=[];s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
 try:
  with sync_playwright() as w:
   b=w.chromium.launch(channel='chrome',headless=True);errors=[]
   if '--flows' in sys.argv:
    prior.CASES=ALIASES;stories=[prior.story(b,url,o,g,branch) for o,g,branch in [('cv24','m',0),('cv24','f',1),('cv25','f',0),('cv25','m',1),('cv25','f',2),('cv25','m',2)]];b.close();result=dict(passed=True,sources_sha256=hashes,stories=stories,limits=['Six full representative paths cover both luggage conditions and all three values of each family choice; not every cross-combination or spontaneous proficiency.'])
   else:
    for width,height in [(320,568),(390,844)]:
     c=b.new_context(service_workers='block',viewport={'width':width,'height':height});p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
     targets=p.evaluate("['cv24','cv25'].flatMap(owner=>CONV_BY[owner].all.filter(l=>['m','c'].includes(l.kind)).map(l=>({owner,id:l.id,kind:l.kind})))");assert len(targets)==26,len(targets)
     for quick in [False,True]:
      for a in targets:
       if quick and a['kind']=='c':continue
       p.evaluate(SETUP,dict(**a,quick=quick));p.wait_for_function("document.querySelector('#cin')||document.querySelector('[data-ch]')");panel=p.locator('#msgs .lv-beat').last;panel.locator('.lv-pics img').evaluate_all('(xs)=>Promise.all(xs.map(i=>i.decode()))');p.wait_for_timeout(100)
       visual=panel.locator('.qc-role-visual') if panel.locator('.qc-role-visual').count() else panel.locator('.lv-pics img').last;pic=visual.bounding_box();foot=p.locator('#btn-check').bounding_box();info=dict(id=a['id'],quick=quick,width=width,picture=pic,footer=foot);p.screenshot(path=str(OUT/f'phone-{width}-{int(quick)}-{a["id"].replace(":","-")}.png'))
       assert pic['height']>=111 and pic['x']>=0 and pic['y']>=0 and pic['x']+pic['width']<=width+1,info
       if not quick:
        goals=p.locator('#lv-goals').bounding_box();assert pic['y']>=goals['y']+goals['height']-2,dict(**info,goals=goals)
       cap=panel.locator('.lv-essential');assert cap.is_visible() and cap.inner_text().strip(),info
       if a['id'] in CAPTIONS:assert CAPTIONS[a['id']] in cap.inner_text(),dict(**info,caption=cap.inner_text())
       if a['id'].startswith('cv25:10o') or a['id'].startswith('cv25:12o'):assert 'Jonas' not in cap.inner_text(),info
       assert p.evaluate("document.querySelector('#stage').scrollWidth<=document.querySelector('#stage').clientWidth+1"),info
       if a['kind']=='c':
        prompt=p.locator('#turn .hint.big');assert prompt.is_visible() and prompt.bounding_box()['width']>100;assert all(x.bounding_box()['y']+x.bounding_box()['height']<=foot['y']+1 for x in p.locator('[data-ch]').all()),info
       else:
        field=p.locator('#cin').bounding_box();assert cap.bounding_box()['y']+cap.bounding_box()['height']<=field['y']+1 and field['y']+field['height']<=foot['y']+1,info;assert p.locator('#turn [data-pen]').is_hidden();assert p.locator('#turn .hint.big').inner_text()=='What do you say?'
       if quick:assert p.evaluate('CV.card.id')==a['id']
       if quick and a['id']=='cv24:6':assert p.evaluate('CV.card.they===null&&!CV.ear') and p.locator('#msgs .msg.them').count()==0
       rows.append(dict(case='phone-picture-caption-role-and-control-fit',id=a['id'],quick=quick,width=width,passed=True))
     c.close()
    c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
    for quick in [False,True]:
     for owner,id,said in ALIASES:
      p.evaluate(SETUP,dict(owner=owner,id=id,quick=quick));p.locator('#cin').wait_for();before=p.evaluate('JSON.parse(JSON.stringify(S.items))');p.locator('#cin').fill(said);p.locator('#btn-check').click();p.wait_for_function('CV.played.length>0');assert p.evaluate('CV.played[0].res===true&&CV.played[0].contextSuccess===true'),id
      changed=p.evaluate("before=>ITEMS.filter(i=>JSON.stringify(before[i.id])!==JSON.stringify(S.items[i.id])).map(i=>({id:i.id,words:ltWords(i.lt)}))",before);spoken=p.evaluate('s=>ltWords(s)',said);assert all(any(w in spoken for w in r['words']) for r in changed),id
      omitted=p.evaluate("a=>{const full=ltWords(BYID[a.id].lt),actual=new Set(ltWords(a.said));return ITEMS.filter(i=>ltWords(i.lt).length&&ltWords(i.lt).every(w=>full.includes(w)&&!actual.has(w))).map(i=>i.id);}",dict(id=id,said=said));after=p.evaluate('ids=>Object.fromEntries(ids.map(id=>[id,S.items[id]]))',omitted);assert all(after[k]==before[k] for k in omitted),id;saved=p.evaluate(SNAP);p.reload();ready(p);assert p.evaluate(SNAP)==saved;rows.append(dict(case='source-core-actual-word-only-credit-and-once-only-save',id=id,quick=quick,changed=[r['id'] for r in changed],passed=True))
    for owner,id,said in [('cv24','cv24:3','Mažas ir baltas.'),('cv24','cv24:5o0','Senas.'),('cv24','cv24:6','Taip, šis lagaminas didelis.'),('cv24','cv24:8','Ne, jis juodas. Mano lagaminas mėlynas.'),('cv25','cv25:10o0','Aš turiu seserį.'),('cv25','cv25:10o0-1','Ji linksma.'),('cv25','cv25:10o1-1','Jis labai protingas.'),('cv25','cv25:12o0','Aš turiu tris vaikus.'),('cv25','cv25:12o1','Aš turiu seserį.')]:
     p.evaluate(SETUP,dict(owner=owner,id=id));p.locator('#cin').wait_for();before=p.evaluate('JSON.stringify(S.items)');p.locator('#cin').fill(said);p.locator('#btn-check').click();p.wait_for_timeout(350);assert p.evaluate('CV.played.length===0&&CV.mistakes===1') and p.evaluate('JSON.stringify(S.items)')==before,dict(id=id,said=said);rows.append(dict(case='wrong-size-color-referent-condition-family-count-or-gender',id=id,passed=True))
    for g in ['m','f','m']:
     p.evaluate(SETUP,dict(owner='cv24',id='cv24:12',g=g));p.locator('#cin').wait_for();assert p.evaluate("BYID['cv24:12'].lt==='Mano vardas Ava.'&&BYID['cv25:10o0-1'].lt==='Jis linksmas.'&&BYID['cv25:10o1-1'].lt==='Ji labai protinga.'&&CONV_BY.cv24.cast[0].name==='Rasa'&&CONV_BY.cv25.cast[0].name==='Jonas'");assert p.evaluate("JSON.stringify(S.me)")==json.dumps(dict(g=g,name='Ava',from_='ca',job='teacher')).replace('from_', 'from').replace(': ',':').replace(', ',','),g
     rows.append(dict(case='current-name-relative-gender-fixed-actors-and-real-profile',g=g,passed=True))
    for quick in [False,True]:
     p.evaluate(SETUP,dict(owner='cv20',id='cv20:16o1',quick=quick));p.locator('#cin').wait_for();text=p.locator('#msgs .lv-essential').last.inner_text();assert 'Birutė relays his question to you.' in text and 'Adult practice age.' in text;rows.append(dict(case='prior-age-role-keeps-required-narrator-context',quick=quick,passed=True))
    for owner,id,hidden in [('cv25','cv25:3',['Mantas','cheerful','clever','tall']),('cv25','cv25:7',['Gintarė','Kaunas']),('cv24','cv24:10',['heavy','sunkus'])]:
     p.evaluate(SETUP,dict(owner=owner,id=id,quick=True,ear=True));p.locator('#cin').wait_for();assert p.evaluate('CV.ear&&!CV.peekedEar') and p.locator('[data-ear] .earlt').is_hidden();alts=' '.join(p.locator('#msgs img').evaluate_all('(xs)=>xs.map(i=>i.alt)'));assert not any(x.lower() in alts.lower() for x in hidden),dict(id=id,alts=alts);rows.append(dict(case='incoming-details-not-preprinted-in-picture-alternatives',id=id,passed=True))
    c.close()
    c=b.new_context();p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller');p.evaluate(FOUNDATIONS_SEED)
    for owner,id in [('cv24','cv24:5o1'),('cv25','cv25:10o1'),('cv25','cv25:12o2')]:
     p.evaluate(SETUP,dict(owner=owner,id=id));p.locator('#cin').wait_for();p.locator('[data-prompt]').click();p.locator('#cin').fill('Šeima — nebaigtas atsakymas');before=p.evaluate('JSON.stringify(S.items)');c.set_offline(True);p.reload();ready(p);p.evaluate('o=>startConv(o,"text",null,cvSaved())',owner);p.locator('#cin').wait_for();assert p.locator('#cin').input_value()=='Šeima — nebaigtas atsakymas' and p.locator('[data-pen]').is_visible();assert p.evaluate('JSON.stringify(S.items)')==before;assert p.locator('#msgs .lv-essential').last.is_visible();rows.append(dict(case='selected-practice-role-help-draft-and-profile-offline',id=id,passed=True));c.set_offline(False)
    assert p.evaluate("()=>Promise.all(WordamiDialogueCues.files().map(async f=>{const i=new Image();i.src=f;await i.decode();return readyPlan().files.includes(absUrl(f))&&offlineFiles().includes(absUrl(f));})).then(a=>a.every(Boolean))");count=p.evaluate('WordamiDialogueCues.files().length');c.close()
    c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=es');ready(p);assert p.evaluate("CONVS.every(c=>!c.__dialogueContext)&&!WordamiDialogueCues.files().filter(f=>f.includes('/lt-context-')).some(f=>offlineFiles().includes(absUrl(f)))");c.close();assert not errors,errors;b.close();result=dict(passed=True,sources_sha256=hashes,cases=rows,offline_files=count,spanish_isolation=True,limits=['Mature taught/overdue fixtures and actual authored UI states, not human comprehension, pronunciation or fluency.','Quick keeps existing alternative-choice acceptance; strict selected-role negatives are story controls.','Three offline role snapshots preserve help/drafts; native phone keyboards and full accessibility conformance are outside this matrix.'])
 finally:s.shutdown()
 assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES}
 dest=OUT/('flows-verification.json' if '--flows' in sys.argv else 'verification.json');dest.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,stories=len(result.get('stories',[])),cases=len(result.get('cases',[])))))
if __name__=='__main__':main()
