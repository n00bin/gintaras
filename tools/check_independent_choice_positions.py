"""Actual answer-position counterstrategy, repeated-card shuffle and old lesson recovery."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/('output/independent-choice-positions-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
START="""()=>{S.sound=false;S.autoNext=false;spkPrefSet({notNow:today()});delete S.drillDay;for(const i of ITEMS)Object.assign(S.items[i.id],{lvl:3,st:3,ivl:7,due:Date.now()+86400000});startLesson(LESSON_BY['u1.u1a-1+u1a-2']||Object.values(LESSON_BY).find(l=>l.items?.length>=5));window.positionOriginalQueue=Q.queue.slice();return Q.queue.flatMap((e,k)=>e.type==='frame'&&optsNow(e.drill).length===1?[k]:[]);}"""
RENDER="""a=>{const old=Math.random;try{Math.random=()=>a.slot===0?.999:.001;Q.idx=a.k;renderStep();}finally{Math.random=old;}return [...document.querySelectorAll('#stage .opts .opt .ot')].map(x=>x.textContent);}"""
def submit(p,i):
 p.locator('#stage .opts .opt').nth(i).click();p.wait_for_function('Date.now()-Math.max(Q.shownAt||0,Q.footAt||0)>=420');p.locator('#btn-check').click()
def main():
 files=['index.html','sw.js','lang/lt.js','lang/es.js','course-path.js','learning-design.js','unit-progress.js','activity-core.js','unit-application.js','unit-application-content.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};parent=ROOT/'output/reference-snapshot-3.178'
 for f in files[2:]:assert (ROOT/f).read_bytes()==(parent/f).read_bytes(),f
 old=(parent/'index.html').read_text(encoding='utf8');new=(ROOT/'index.html').read_text(encoding='utf8')
 for a,z in [('const CAN_LVL=','let canAll=false;'),('const FW=','/* Every answer is logged'),('function grade(','/* Answers are saved'),('function replyOk(','function convTurn('),('function qcGrade(','function qcFinish('),('function keepPlace(','function dropPlace('),('function resumePlace(','function startCheck(')]:
  if z not in old:continue
  assert old[old.index(a):old.index(z)]==new[new.index(a):new.index(z)],a
 rows=[];s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
 try:
  with sync_playwright() as w:
   b=w.chromium.launch(channel='chrome',headless=True);errors=[]
   for lang in ['lt','es']:
    c=b.new_context(service_workers='block',viewport={'width':320,'height':568});p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang='+lang);ready(p);p.evaluate(FOUNDATIONS_SEED);frames=p.evaluate(START)
    if lang=='lt':assert len(frames)==2,frames
    if len(frames)<2:
     frames=p.evaluate("()=>{const ds=DRILLS.filter(d=>!d.off&&optsNow(d).length===1);if(!ds.length)return [];Q.queue=[{type:'frame',drill:ds[0]},{type:'frame',drill:ds[ds.length-1]}];window.positionOriginalQueue=Q.queue.slice();return [0,1];}")
    assert lang=='es' or len(frames)>=2,dict(lang=lang,frames=frames)
    for pair in ([(0,0),(0,1),(1,0),(1,1)] if frames else []):
     p.evaluate("()=>{Q.queue=window.positionOriginalQueue.slice();Q.correct=0;Q.wrongOnce={};Q.missN=0;Q.lastSlot=0;}");words=p.evaluate('JSON.stringify(S.items)')
     slots=[]
     for n,k in enumerate(frames[:2]):
      labels=p.evaluate(RENDER,dict(k=k,slot=pair[n]));answer=p.evaluate('persDrill(Q.queue[Q.idx].drill).ans');correct=labels.index(answer);assert correct==pair[n],dict(lang=lang,pair=pair,labels=labels)
      chosen=correct if n==0 else 1-pair[0];submit(p,chosen);accepted='Correct!' in p.locator('#fb-title').inner_text();assert accepted==(chosen==correct)
      slots.append(dict(correct=correct,chosen=chosen,accepted=accepted));assert p.evaluate('JSON.stringify(S.items)')==words
     assert p.evaluate('Q.correct')==(2 if pair[0]!=pair[1] else 1)
     p.screenshot(path=str(OUT/f'{lang}-opposite-strategy-{pair[0]}{pair[1]}.png'));rows.append(dict(case='opposite-position-strategy-fails-on-repeated-correct-slot',lang=lang,pair=pair,slots=slots,ordinary_generated=lang=='lt',passed=True))
    # The correct same-slot content response is still accepted, with no grammar-pick word awards.
    p.evaluate("()=>{Q.queue=window.positionOriginalQueue.slice();Q.correct=0;Q.wrongOnce={};Q.missN=0;}")
    for k in frames[:2]:p.evaluate(RENDER,dict(k=k,slot=0));submit(p,0);assert 'Correct!' in p.locator('#fb-title').inner_text()
    if frames:
     assert p.evaluate('Q.correct')==2;rows.append(dict(case='same-position-correct-content-accepted',lang=lang,passed=True))
    # Repeated ordinary MC cards may keep the same shuffled order, even with stale anti-repeat metadata.
    mc=p.evaluate("()=>{const item=(window.positionOriginalQueue.find(e=>['mc_lt_en','mc_en_lt','listen'].includes(e.type))||{item:Q.items[0]}).item;Q.queue=[{type:'mc_lt_en',item}];Q.lastSlot=0;return item.id;}")
    observed=[]
    for k in [0,0,0]:
     p.evaluate(RENDER,dict(k=k,slot=0));labels=p.locator('#stage .opts .ot').all_text_contents();slot=p.locator('#stage .opts .opt[data-ok="1"]').get_attribute('data-i');assert slot=='0';observed.append(labels);p.evaluate("labels=>{Q.optsSeen={[Q.queue[Q.idx].item.id]:labels.map(en=>ITEMS.find(i=>i.en===en).id).join('|')};}",labels)
    assert observed[0]==observed[1]==observed[2],dict(lang=lang,item=mc,orders=observed);rows.append(dict(case='repeated-MC-order-and-correct-slot-not-forced-to-change',lang=lang,item=mc,passed=True));c.close()
   # Genuine3.178 generated queue and saved position restore unchanged under3.179.
   c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'output/reference-snapshot-3.178/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);frames=p.evaluate(START);p.evaluate('k=>{Q.idx=k;renderStep();keepPlace();}',frames[1]);saved=p.evaluate('JSON.parse(localStorage.getItem(RESKEY))');words=p.evaluate('JSON.stringify(S.items)');p.goto(url+'?lang=lt');ready(p);p.evaluate('resumePlace()');assert p.evaluate('Q.idx')==saved['idx'] and p.evaluate('Q.correct')==saved['correct'];assert p.evaluate('JSON.parse(localStorage.getItem(RESKEY)).queue')==saved['queue'];assert p.evaluate('JSON.stringify(S.items)')==words;assert p.locator('#stage .opts .opt').count()==2;p.screenshot(path=str(OUT/'genuine-3.178-saved-frame-resume.png'));rows.append(dict(case='genuine-previous-build-generated-queue-position-and-records-preserved',passed=True));c.close();assert not errors,errors;b.close()
 finally:s.shutdown()
 assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
 (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Controlled random draws expose all binary position pairs in actual rendering; not a statistical randomness certification.','Lithuanian uses an actual generated ordinary lesson queue; Spanish has no prepared binary native drills in this fixture and is covered by actual repeated-MC rendering only.','Repeated-MC control redraws one real card; it does not suppress lesson spacing to manufacture adjacent duplicate-word questions.','Grammar frames do not award word memory; no claim that this repaired historical FSRS damage.','No human language comprehension, delayed retention or fluency outcome is inferred.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()
