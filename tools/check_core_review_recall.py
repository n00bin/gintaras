from pathlib import Path
import sys,json,hashlib,http.server,threading
from functools import partial
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'tools'))
from check_moving_shopping_context import Quiet,ready,FOUNDATIONS_SEED
O=R/'output/core-review-recall-3.195';O.mkdir(parents=True,exist_ok=True)
files=['index.html','lang/lt.js','sw.js','course-path.js','learning-design.js','activity-core.js'];H=lambda:{f:hashlib.sha256((R/f).read_bytes()).hexdigest() for f in files};hashes=H();rep=dict(source_sha256=hashes,routes=[],errors=[])
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(R)));threading.Thread(target=s.serve_forever,daemon=True).start()
try:
 with sync_playwright() as w:
  b=w.chromium.launch(channel='chrome',headless=True)
  for route,bad,leech in [('review-clean',False,False),('review-prior-misses',True,False),('review-leech',True,True),('completed-lesson-leech',True,True),('completed-lesson-clean',False,False)]:
   c=b.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();p.add_init_script("(()=>{window.reviewAudio=[];const A=window.Audio;window.Audio=function(...args){const a=new A(...args);a.addEventListener('playing',()=>reviewAudio.push({src:a.currentSrc,time:a.currentTime,event:'playing'}));return a;};window.Audio.prototype=A.prototype;})();");p.on('pageerror',lambda e:rep['errors'].append(str(e)));p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
   ids=p.evaluate("a=>{const now=Date.now(),l=COURSE.find(u=>u.id==='u1').lessons.find(l=>!l.speak);window.reviewLessonId=l.id;window.reviewSayEvents=[];const originalSay=say;say=function(...args){reviewSayEvents.push({id:args[0]?.id,text:args[0]?.lt,screen:Q?.queue[Q.idx]?.type,time:performance.now()});return originalSay(...args);};S.sound=true;S.autoNext=false;S.listenDebt=[];S.warmLast=[];S.seenVersion=APP_VERSION;spkPrefSet({mode:'mic',notNow:null});for(const i of ITEMS)S.items[i.id]={seen:true,intro:1,lvl:5,st:3,ok:10,bad:0,ivl:30,due:now+30*864e5,up:today(),prodD:today(),warmD:today()};for(const i of l.items)S.items[i.id]={seen:true,intro:1,lvl:3,st:2,ok:7,bad:a.bad?1:0,ivl:7,due:now-864e5,up:'2000-01-01',fs:{s:7,d:4,t:now-7*864e5,day:'2000-01-01'}};if(a.leech)S.items[l.items[0].id].lapse=4;S.lessons[l.id]=1;S.lessonsDone=10;save();Math.random=()=>0.35;stopAllAudio();reviewAudio=[];renderAll();return l.items.map(i=>({id:i.id,lt:i.lt,en:i.en}));}",dict(bad=bad,leech=leech))
   if route.startswith('review'):
    p.evaluate("showView('practice');renderPractice()");p.locator('#btn-review').click()
   else:
    p.evaluate("ALL_PARTS=true;OPEN_UNITS.add('u1');renderTree();showView('learn')");p.locator('[data-lesson-id="'+p.evaluate('reviewLessonId')+'"]').click()
   row=dict(route=route,known_targets=ids,queue=p.evaluate("Q.queue.map(x=>({type:x.type,id:x.item?.id,leech:!!x.leech,miss:x.miss}))"),prequestion=[])
   for n in range(7):
    ex=p.evaluate("({type:Q.queue[Q.idx].type,id:Q.queue[Q.idx].item?.id,lt:Q.queue[Q.idx].item?.lt,idx:Q.idx})");p.wait_for_timeout(850);screen=dict(**ex,visible=p.locator('#stage').inner_text(),audio=p.evaluate('reviewAudio.slice()'),say_calls=p.evaluate('reviewSayEvents.slice()'));row['prequestion'].append(screen);p.screenshot(path=str(O/(route+'-'+str(n)+'-'+ex['type']+'.png')))
    if n==0 and route.startswith('review'):
     assert ex['type']=='revtip',dict(route=route,first=screen)
     assert not any(target['lt'] in screen['visible'] for target in ids),dict(route=route,visible=screen['visible'])
     assert not screen['say_calls'] and not screen['audio'],dict(route=route,audio=screen['audio'],say_calls=screen['say_calls'])
    if route=='review-leech' and ex['type']=='intro':raise AssertionError('Leech review disclosed a word before recall')
    if route.startswith('completed-lesson') and n==0:
     assert 'Quick reminder' not in screen['visible'],dict(route=route,visible=screen['visible'])
     if leech:assert ex['type']!='intro',dict(route=route,first=screen)
    if ex['type'] in ['revtip','intro','tip','maketip','spkask']:
     if ex['type']=='spkask':break
     p.locator('#btn-check').click();continue
    if ex['type'] in ['type','dictate','cloze']:
     before=p.evaluate('id=>structuredClone(S.items[id])',ex['id']);answer=p.evaluate('Q.queue[Q.idx].word||Q.queue[Q.idx].item.lt');p.locator('#ans').fill(answer);p.locator('#btn-check').click();p.wait_for_timeout(450);after=p.evaluate('id=>structuredClone(S.items[id])',ex['id']);row['graded']=dict(ex=ex,before=before,after=after,helped=p.evaluate('!!Q.queue[Q.idx].helped'),feedback=p.locator('#foot').inner_text(),memory_advanced=before.get('due')!=after.get('due') or before.get('fs')!=after.get('fs'));p.screenshot(path=str(O/(route+'-graded.png')));break
    break
   rep['routes'].append(row);c.close()
  b.close()
finally:s.shutdown();rep['source_stable']=hashes==H();(O/'observations.json').write_text(json.dumps(rep,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
assert rep['source_stable'] and not rep['errors'];print(json.dumps([{'route':r['route'],'screens':[(x['type'],x.get('id')) for x in r['prequestion']],'graded':r.get('graded',{}).get('memory_advanced')} for r in rep['routes']],ensure_ascii=False))
