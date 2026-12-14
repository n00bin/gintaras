from pathlib import Path
import hashlib,json,http.server,threading
from functools import partial
from playwright.sync_api import sync_playwright
R=Path.cwd();O=R/'output/tricky-recall-3.195';O.mkdir(parents=True,exist_ok=True);h=lambda:hashlib.sha256((R/'index.html').read_bytes()).hexdigest();initial=h();rows=[]
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(R)));threading.Thread(target=s.serve_forever,daemon=True).start()
try:
 with sync_playwright() as w:
  b=w.chromium.launch(channel='chrome',headless=True)
  for case in ['tricky']:
   c=b.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();p.set_default_timeout(7000)
   p.add_init_script("window.mediaCalls=[];const old=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){window.mediaCalls.push({src:this.currentSrc||this.src,at:Date.now()});return old.apply(this,arguments)};const sp=speechSynthesis.speak.bind(speechSynthesis);speechSynthesis.speak=function(u){window.mediaCalls.push({speech:u.text,at:Date.now()});return sp(u)};")
   p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');p.wait_for_function('window.gintarasReady&&window.WordamiCoursePath');p.locator('#splash').wait_for(state='detached')
   fixture=p.evaluate("""()=>{S.welcomed=true;S.toured=true;S.meAsked=1;S.signinAsked='judge';document.querySelector('#welcome').hidden=true;S.sound=true;S.autoNext=false;const l=COURSE.flatMap(u=>u.lessons).find(l=>!l.speak&&l.items.length>=4&&LESSON_TIPS[l.id]);const now=Date.now();S.lessons={};S.items={};const extras=ITEMS.filter(i=>!l.items.includes(i)).slice(0,8);for(const i of l.items)S.items[i.id]={seen:true,intro:true,lvl:3,ok:7,bad:2,lapse:1,missT:'type',ivl:7,due:now-86400000,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}};for(const i of extras)S.items[i.id]={seen:true,intro:true,lvl:3,ok:7,bad:0,lapse:0,missT:'type',ivl:7,due:now-86400000,up:'2000-01-01',fs:{s:7,d:4,t:now-7*86400000,day:'2000-01-01'}};S.lessons[l.id]=1;save();renderAll();showView('practice');window.judgeLesson=l;return {lesson:l.id,words:l.items.map(i=>({id:i.id,lt:i.lt,en:i.en})),tip:LESSON_TIPS[l.id],extraIds:extras.map(i=>i.id)};}""")
   p.evaluate('window.mediaCalls=[]')
   if case=='due-review':p.locator('#btn-review').click()
   elif case=='tricky':p.locator('#btn-tricky').click()
   else:p.evaluate('startLesson(window.judgeLesson)')
   p.wait_for_timeout(800)
   row={'case':case,'fixture':fixture,'initial':p.evaluate("({text:document.querySelector('#stage').innerText,ex:Q.queue[Q.idx].type,queue:Q.queue.map(e=>({type:e.type,id:e.item?.id,leech:e.leech})),media:window.mediaCalls})")}
   picked={word['id'] for word in fixture['words'] if p.evaluate('id=>trickyPick().some(i=>i.id===id)',word['id'])}
   queue=row['initial']['queue'];first=next(i for i,e in enumerate(queue) if e['id'] in picked)
   assert queue[first]['type']=='type',dict(first=queue[first],route=case)
   assert sum(1 for e in queue[:first] if e['id'] and e['id'] not in picked)>=4,dict(first_target=first,queue=queue)
   assert not any(e['type']=='intro' and e['id'] in picked for e in queue[:first+1]),queue
   assert not row['initial']['media'],row['initial']['media']
   assert not any(word['lt'] in row['initial']['text'] for word in fixture['words'] if word['id'] in picked),row['initial']['text']
   p.screenshot(path=str(O/(case+'-initial.png')))
   if case=='due-review':
    p.locator('#btn-check').click();p.wait_for_timeout(650);row['first_question']=p.evaluate("({text:document.querySelector('#stage').innerText,ex:Q.queue[Q.idx].type,media:window.mediaCalls})");p.screenshot(path=str(O/(case+'-question.png')))
   rows.append(row);(O/'observations.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8');c.close()
  b.close()
finally:s.shutdown()
report={'source_hashes_sha256':{'index.html':initial},'final_source_hashes_sha256':{'index.html':h()},'tested':rows,'limits':['Isolated synthetic due/previously-completed lesson records; not naturally earned learner progress.','Actual review and Tricky buttons clicked; completed lesson entered via its normal startLesson runtime.','Audio play invocations monitored, not a human listening judgement. No question graded, no scheduling or recall efficacy claim.','390x844 headless Chrome; no real onscreen keyboard or assistive technology test.']}
(R/'output/judges/core-recall-first-new-user.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps({'unchanged':initial==h(),'cases':[{ 'case':r['case'],'type':r['initial']['ex'],'media':len(r['initial']['media'])} for r in rows]}))
