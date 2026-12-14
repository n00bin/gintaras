"""Gender-correct incoming text/recording with fixed speaker, recovery and real playback."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_moving_shopping_context import ROOT,Quiet,ready,FOUNDATIONS_SEED

OUT=ROOT/'output/laura-question-3.185';OUT.mkdir(parents=True,exist_ok=True)
PROFILE="""g=>{S.me={g,name:'Ava',from:'ca',job:'teacher'};S.sound=true;personalise();save();const c=CONV_BY.cv27,l=BYID['cv27:13'],v=castVoice(c.cast[0]);return {lt:l.lt,au:l.au||null,ht:l.ht||null,voice:v,url:audioAt(l.id,v),reply:BYID['cv27:14o0'].lt};}"""
SNAP="JSON.stringify({items:S.items,replies:S.replies,logs:reviewLogSince(0),convs:S.convs,lessons:S.lessons,cando:S.cando,xp:S.xp})"

def main():
 files=['index.html','sw.js','lithuanian-dialogue-audio.js','lang/lt.js','lang/es.js','cue-audio/lt-laura-tired-female-v1.mp3','cue-audio/lt-egle-allergy-female-v1.mp3']
 hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};parent=ROOT/'output/reference-snapshot-3.184'
 for f in ['lang/lt.js','lang/es.js','learning-design.js','course-path.js','activity-core.js','unit-progress.js','unit-application.js','unit-application-content.js','lithuanian-dialogue-context.js','cue-audio/lt-egle-allergy-female-v1.mp3']:
  assert (ROOT/f).read_bytes()==(parent/f).read_bytes(),f
 old=(parent/'index.html').read_text(encoding='utf8');new=(ROOT/'index.html').read_text(encoding='utf8')
 for start,end in [('const FW=','/* Every answer is logged'),('function grade(','/* Answers are saved'),('function whyWrong(','function check(){'),('function replyOk(','function convTurn('),('function qcGrade(','function qcFinish('),('function lvGoals(','function lvHints('),('function cvStoryRoleCue(','function qcNext('),('function theirLine(','/* the words they'),('function say(item,','/* In conversations you speak')]:
  oi=old.index(start);oz=old.index(end,oi);ni=new.index(start);nz=new.index(end,ni);assert oz>oi and nz>ni and old[oi:oz]==new[ni:nz],start
 rows=[];s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
 try:
  with sync_playwright() as w:
   b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(service_workers='block');p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);progress=p.evaluate(SNAP)
   for g in ['f','m','f','','m']:
    got=p.evaluate(PROFILE,g);assert got['voice']=='laomedeia' and got['lt']==('Gerai. Tu pavargusi?' if g=='f' else 'Gerai. Tu pavargęs?')
    assert ('cue-audio/lt-laura-tired-female-v1.mp3' in got['url'])==(g=='f') and ('pavargusi' in got['reply'])==(g=='f')
    assert (got['au']=='cue27:13' and got['ht']==got['lt'])==(g=='f')
    assert p.evaluate("BYID['cv3:9'].lt") == ('Ar jūs alergiška?' if g=='f' else 'Ar jūs alergiškas?')
    assert ('lt-egle-allergy-female-v1.mp3' in p.evaluate("audioAt('cv3:9','aoede')"))==(g=='f')
    assert p.evaluate(SNAP)==progress;rows.append(dict(case='repeat-gender-default-fixed-speakers-old-egle-and-progress',g=g,passed=True))
   got=p.evaluate(PROFILE,'f');p.reload();ready(p);assert p.evaluate("BYID['cv27:13'].lt")==got['lt']
   p.evaluate("()=>{const c=CONV_BY.cv27,K=cvKeys(c);startConv(c.id,'text',null,{id:c.id,mode:'text',i:c.lines.findIndex(l=>l.id==='cv27:14'),lines:c.lines.map(l=>K.r.get(l)),mistakes:0,turns:0,heard:0,peeks:0,played:[],startedAt:Date.now()});}")
   p.locator('[data-ch]').first.wait_for();assert got['lt'] in p.locator('#msgs').inner_text();p.screenshot(path=str(OUT/'female-incoming-question.png'));rows.append(dict(case='saved-female-gender-reload-and-real-conversation-question',passed=True))
   p.evaluate("()=>{stopAllAudio();const a=getPlayer('laomedeia','cue27');window.audioProbe={started:false};a.addEventListener('playing',()=>audioProbe.started=true,{once:true});say(BYID['cv27:13'],false,'laomedeia');}")
   p.wait_for_function('audioProbe.started&&players.laomedeia_cue27.currentTime>1.7&&players.laomedeia_cue27.paused',timeout=10000);rows.append(dict(case='real-fixed-laura-player-uses-female-clip-to-completion',passed=True))
   assert p.evaluate("async()=>{await WordamiPracticeUI.listen(BYID['cv27:13'].lt,BYID['cv27:13'],'laomedeia');return true;}");rows.append(dict(case='real-full-practice-listener-completes-paired-question',passed=True));c.close()
   c=b.new_context();p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller');p.evaluate(PROFILE,'f')
   assert p.evaluate("()=>readyPlan().files.includes(audioAt('cv27:13','laomedeia'))&&offlineFiles().includes(audioAt('cv27:13','laomedeia'))")
   p.evaluate("async()=>{await (await fetch(audioAt('cv27:13','laomedeia'))).arrayBuffer();await refreshHave();}");p.wait_for_function('haveReady');c.set_offline(True);p.reload();ready(p);p.wait_for_function('haveReady')
   assert p.evaluate("BYID['cv27:13'].lt==='Gerai. Tu pavargusi?'&&hearable(BYID['cv27:13'],'laomedeia')")
   ranged=p.evaluate("async()=>{const r=await fetch(audioAt('cv27:13','laomedeia'),{headers:{Range:'bytes=0-99'}});return {status:r.status,range:r.headers.get('Content-Range'),bytes:(await r.arrayBuffer()).byteLength};}")
   assert ranged==dict(status=206,range='bytes 0-99/8352',bytes=100),ranged
   assert p.evaluate("async()=>{await WordamiPracticeUI.listen(BYID['cv27:13'].lt,BYID['cv27:13'],'laomedeia');return true;}");rows.append(dict(case='offline-cache-range-and-real-paired-playback',**ranged,passed=True));c.set_offline(False);c.close()
   c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=es');ready(p);assert p.evaluate("!SMAP.laomedeia?.cue27&&!SMAP.aoede?.cue3&&!WordamiDialogueAudio.files().some(f=>offlineFiles().includes(absUrl(f)))");rows.append(dict(case='spanish-source-and-offline-isolation',passed=True));c.close();assert not errors,errors;b.close()
 finally:s.shutdown()
 assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
 (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Actual browser media playback, decoded generated file and fixed-voice metadata, not independent native acoustic/pronunciation certification.','Saved-gender switches and established progress fixtures, not spontaneous learner proficiency.','Original native packs and original male recordings remain unchanged; one incoming female address intentionally uses its paired sidecar.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))

if __name__=='__main__':main()
