"""Requested sentence help stays available and cannot become independent after reload."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
OUT=ROOT/('output/sentence-support-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
START="""lang=>{S.sound=false;S.autoNext=false;spkPrefSet({notNow:today()});S.items={};for(const i of ITEMS.filter(i=>lang==='es'||i.unit.id==='u1'))S.items[i.id]={seen:true,intro:1,lvl:3,st:3,ok:5,bad:0,ivl:7,due:Date.now()+86400000};S.lessons={};S.made={};S.drillDay={};const lessons=lang==='lt'?[LESSON_BY['u1a-0']]:Object.values(LESSON_BY).filter(l=>l.items?.length&&!l.speak);for(const l of lessons){startLesson(l);const k=Q.queue.findIndex(e=>e.type==='make');if(k<0)continue;Q.idx=k;renderStep();keepPlace();return {lesson:l.id,idx:k};}throw Error('No actual generated MAKE task for '+lang);}"""
def prepare(p,lang):
 info=p.evaluate(START,lang)
 for _ in range(10):
  if p.locator('#ans').count():break
  assert p.evaluate('Q.queue[Q.idx].type') in ['maketip','intro','tip']
  p.wait_for_function('Date.now()-Math.max(Q.shownAt||0,Q.footAt||0)>=730');p.locator('#btn-check').click()
 p.locator('#ans').wait_for();p.evaluate('keepPlace()');return info
def bank(p,visible):
 assert p.locator('#mkwords').is_visible()==visible
 if visible:
  assert p.locator('#mkwords b').all_text_contents()
  expected=p.evaluate("Q.queue[Q.idx].sent.lt.replace(/[.,!?]/g,'').split(/\\s+/).map(x=>x.toLowerCase()).sort()")
  assert sorted(p.locator('#mkwords b').all_text_contents())==expected
def submit(p,wrong=False):
 text='xxxxxxxxxx' if wrong else p.evaluate('Q.queue[Q.idx].sent.lt');p.locator('#ans').fill(text);p.wait_for_function('Date.now()-Math.max(Q.shownAt||0,Q.footAt||0)>=420');p.locator('#btn-check').click()
 return p.evaluate('()=>({correct:Q.correct,helped:!!Q.queue[Q.idx].helped,made:(S.made||{})[Q.queue[Q.idx].sent.id]||null,feedback:document.querySelector("#foot").innerText})')
def main():
 files=['index.html','sw.js','lang/lt.js','lang/es.js','course-path.js','learning-design.js','activity-core.js','unit-progress.js','unit-application.js','unit-application-content.js','lithuanian-dialogue-context.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};parent=ROOT/'output/reference-snapshot-3.180';old=(parent/'index.html').read_text(encoding='utf8');new=(ROOT/'index.html').read_text(encoding='utf8')
 for f in files[2:]:assert (ROOT/f).read_bytes()==(parent/f).read_bytes(),f
 for a,z in [('const FW=','/* Every answer is logged'),('function grade(','/* Answers are saved'),('function makeDone(','/* (Round 10) right in another way'),('function keepPlace(','function dropPlace('),('function resumePlace(','/* New words become future reviews'),('function shuffle(a)','function sample(a,n)')]:
  assert old[old.index(a):old.index(z)]==new[new.index(a):new.index(z)],a
 rows=[];s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
 try:
  with sync_playwright() as w:
   b=w.chromium.launch(channel='chrome',headless=True);errors=[]
   for lang in ['lt','es']:
    for mode in ['help-immediate-reload','help-draft-reload','help-offline-reload','no-help-control','help-wrong-reply','no-help-reload']:
     c=b.new_context(viewport={'width':320,'height':568});p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang='+lang);ready(p);info=prepare(p,lang);before=p.evaluate('JSON.stringify(S.items)');assisted=mode.startswith('help-');bank(p,False)
     if assisted:
      p.locator('#mkhint').click();assert p.evaluate('savedPlace().queue[Q.idx].helped===true');bank(p,True);assert p.evaluate('JSON.stringify(S.items)')==before
     draft='rašau ñ — nebaigta' if mode=='help-draft-reload' else ''
     if draft:p.locator('#ans').fill(draft);p.wait_for_function('s=>savedPlace().draft?.v===s',arg=draft)
     if 'reload' in mode:
      if 'offline' in mode:p.wait_for_function('!!navigator.serviceWorker.controller');c.set_offline(True)
      p.reload();ready(p);p.evaluate('resumePlace()');p.locator('#ans').wait_for()
      if draft:p.wait_for_function('s=>document.querySelector("#ans").value===s',arg=draft)
      assert p.evaluate('!!Q.queue[Q.idx].helped')==assisted;bank(p,assisted);assert p.evaluate('JSON.stringify(S.items)')==before
     got=submit(p,'wrong' in mode);assert got['helped']==assisted
     if 'wrong' in mode:assert got['correct']==0 and got['made'] is None
     elif assisted:assert got['correct']==1 and got['made'] is None and 'words to look at' in got['feedback']
     else:assert got['correct']==1 and got['made']
     assert p.evaluate('JSON.stringify(S.items)')==before;p.screenshot(path=str(OUT/(lang+'-'+mode+'.png')));rows.append(dict(case=mode,lang=lang,lesson=info['lesson'],result=got,passed=True));c.set_offline(False);c.close()
   # Old saved helped=true is retained after update, now with visible bank and actual delayed draft restoration.
   c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'output/reference-snapshot-3.180/?lang=lt');ready(p);prepare(p,'lt');p.locator('#mkhint').click();p.locator('#ans').fill('Senas juodraštis — ąčę');p.wait_for_function('savedPlace().queue[Q.idx].helped===true&&savedPlace().draft?.v==="Senas juodraštis — ąčę"');saved=p.evaluate('savedPlace().queue');before=p.evaluate('JSON.stringify(S.items)');p.goto(url+'?lang=lt');ready(p);p.evaluate('resumePlace()');p.wait_for_function('document.querySelector("#ans")?.value==="Senas juodraštis — ąčę"');bank(p,True);assert p.evaluate('savedPlace().queue')==saved;got=submit(p);assert got['made'] is None and got['correct']==1 and p.evaluate('JSON.stringify(S.items)')==before;rows.append(dict(case='genuine-3.180-helped-queue-draft-and-credit-preserved',passed=True));c.close()
   c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);prepare(p,'lt');p.locator('#mkhint').click();first=p.evaluate('Q.idx');second=p.evaluate('k=>Q.queue.findIndex((e,i)=>i>k&&e.type==="make")',first);assert second>first;p.evaluate('k=>{Q.idx=k;renderStep();}',second);p.locator('#ans').wait_for();assert not p.evaluate('!!Q.queue[Q.idx].helped');bank(p,False);assert p.locator('#mkhint').is_visible();rows.append(dict(case='help-stays-with-its-generated-sentence-not-next-task',passed=True));c.close();assert not errors,errors;b.close()
 finally:s.shutdown()
 assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
 (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Actual generated sentence tasks selected from prepared/taught fixtures; not full lesson completion or learner outcomes.','S.made is the existing daily independent-sentence novelty marker, not a CEFR level, word-memory award or full proficiency claim.','Old saves that lost assistance before it was ever stored cannot be inferred or repaired retrospectively.','Word-bank order can reshuffle on redraw; the same source word multiset and assistance remain available.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()
