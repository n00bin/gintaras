"""Actual train reply, explicit listening reveal, resume and isolation controls."""
import hashlib,http.server,json,re,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_moving_shopping_context import ROOT,Quiet,ready,FOUNDATIONS_SEED,SNAP

RELEASE=re.search(r"APP_RELEASE='([^']+)'",(ROOT/'index.html').read_text(encoding='utf8')).group(1)
OUT=ROOT/('output/train-reply-note-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
NOTE='Agnė tells you how long she works. She has not said when she finishes.'
SETUP="""a=>{stopConv();S.me={g:a.g,name:'Ava',from:'ca',job:'teacher'};personalise();S.sound=a.mode==='speak';S.autoNext=false;S.look=null;S.spMode=a.ear?'aloud':'normal';S.repliesSeeded=1;const now=Date.now(),base=()=>({lvl:4,ok:7,bad:0,due:now-86400000,ivl:7,fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}});for(const i of ITEMS)S.items[i.id]={...base(),seen:true,intro:1,st:3};S.convs.cv26={};save();const c=CONV_BY.cv26,K=cvKeys(c),flatten=ls=>ls.flatMap(l=>l.kind==='c'?[l.opts[0].line,...flatten(l.opts[0].then)]:[l]),lines=flatten(c.lines);startConv(c.id,a.mode,null,{id:c.id,mode:a.mode,i:lines.findIndex(l=>l.id===(a.resume?'cv26:15':'cv26:12')),lines:lines.map(l=>K.r.get(l)),mistakes:0,turns:0,heard:0,peeks:0,played:[],startedAt:now});}"""

def main():
 files=['index.html','sw.js','lithuanian-dialogue-context.js','lang/lt.js','lang/es.js']
 hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
 parent=ROOT/'output/reference-snapshot-3.182'
 for f in ['lang/lt.js','lang/es.js','activity-core.js','unit-progress.js','unit-application.js','unit-application-content.js','course-path.js','learning-design.js','lithuanian-dialogue-audio.js']:
  assert (ROOT/f).read_bytes()==(parent/f).read_bytes(),f
 old=(parent/'index.html').read_text(encoding='utf8');new=(ROOT/'index.html').read_text(encoding='utf8')
 for start,end in [('function whyWrong(','function check(){'),('function replyOk(','function convTurn('),('function qcGrade(','function qcFinish('),('function makeDone(','/* (Round 10) right in another way'),('function say(item,','/* In conversations you speak'),('function cvKeep(','function cvHistory(')]:
  oi=old.index(start);oz=old.index(end,oi);ni=new.index(start);nz=new.index(end,ni)
  assert oz>oi and nz>ni and old[oi:oz]==new[ni:nz],start
 rows=[];s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
 try:
  with sync_playwright() as w:
   b=w.chromium.launch(channel='chrome',headless=True);errors=[]
   for width,height in [(320,568),(390,844)]:
    c=b.new_context(service_workers='block',viewport=dict(width=width,height=height));p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
    for g in ['m','f']:
     for mode,resume in [('text',False),('speak',False),('speak',True),('text',True)]:
      p.evaluate(SETUP.replace('S.convs.cv26={};',"S.convs.cv26={text:true};spkPrefSet({mode:'aloud',notNow:null});"),dict(g=g,mode=mode,resume=resume,ear=True))
      note=p.locator('.reply-context-note');note.wait_for(state='attached');assert note.count()==1
      before=p.evaluate(SNAP);profile=p.evaluate('JSON.stringify(S.me)')
      bubble=note.locator('xpath=ancestor::div[contains(@class,"bub")]')
      assert 'Aš dirbu dvylika valandų!' in bubble.text_content() and note.inner_text()==NOTE
      if mode=='text':
       assert note.is_visible();assert note.bounding_box()['y']>=bubble.locator('.lt').bounding_box()['y']
      else:
       assert note.is_hidden()
       ear=bubble.locator('.earlt')
       if ear.count() and ear.is_hidden():
        assert NOTE not in p.locator('#msgs').inner_text();bubble.click();assert ear.is_visible() and note.is_hidden()
       prompt=bubble.locator('.reply-context-prompt');assert prompt.is_visible();prompt.click();assert note.is_visible()
       ahead=p.evaluate('CV.ahead||null');draft=p.locator('#cin').input_value() if p.locator('#cin').count() else None
       prompt.focus();prompt.press('Space');assert note.is_hidden() and prompt.get_attribute('aria-expanded')=='false'
       prompt.press('Enter');assert note.is_visible() and prompt.get_attribute('aria-expanded')=='true'
       assert p.evaluate('CV.ahead||null')==ahead
       if draft is not None:assert p.locator('#cin').input_value()==draft
      assert p.evaluate(SNAP)==before and p.evaluate('JSON.stringify(S.me)')==profile
      assert p.evaluate('CV.heard===0&&CV.checked===0&&CV.played.length===0')
      assert p.evaluate("BYID['cv26:11'].lt==='Kada baigi darbą?'&&BYID['cv26:12'].lt==='Aš dirbu dvylika valandų!'&&CONV_BY.cv26.cast[0].name==='Agnė'")
      assert p.evaluate("document.querySelector('#stage').scrollWidth<=document.querySelector('#stage').clientWidth+1")
      p.screenshot(path=str(OUT/f'{width}-{g}-{mode}-{int(resume)}.png'))
      rows.append(dict(case='actual-reply-history-and-explicit-listening-meaning-reveal',width=width,g=g,mode=mode,resumed_history=resume,no_awards=True,passed=True))
      p.evaluate('stopConv()')
    # Unrelated incoming lines retain byte-identical product markup.
    for id in ['cv26:6','cv26:14','cv25:6']:
     markup=p.evaluate("id=>{CV.c=CONV_BY[id.split(':')[0]];return theirLine(BYID[id]);}",id)
     assert 'reply-context' not in markup and NOTE not in markup
     rows.append(dict(case='unrelated-native-reply-isolation',id=id,passed=True))
    c.close()
   c=b.new_context(service_workers='block');p=c.new_page();p.goto(f'http://127.0.0.1:{s.server_port}/?lang=es');ready(p)
   assert p.evaluate("CONVS.every(c=>!c.replyContextNotes)")
   rows.append(dict(case='spanish-note-isolation',passed=True));c.close();assert not errors,errors;b.close()
 finally:s.shutdown()
 assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
 result=dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Explicit transcript/meaning reveal is guided explanation, not an independent duration-versus-time comprehension test.','Authored-resume fixtures verify history and no hearing credit; real acoustic quality, every device and human delayed recall are unproven.','Full cv26 picture/context approval requires separate evidence; this note acknowledges a native source non-answer rather than rewriting or certifying it.'])
 (OUT/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))

if __name__=='__main__':main()
