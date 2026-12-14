"""All partner-line deltas, paired meanings, real fixed-voice media and offline recovery."""
import hashlib,http.server,json,re,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_moving_shopping_context import ROOT,Quiet,ready,FOUNDATIONS_SEED

OUT=ROOT/'output/incoming-address-pairs-3.186';OUT.mkdir(parents=True,exist_ok=True)
BOUND=json.loads((ROOT/'output/incoming-address-pairs-audio/bound.json').read_text(encoding='utf8'))
PATCHES=BOUND['patches'];NEW={r['source_id']:r for r in BOUND['private_recordings']}
PROGRESS="JSON.stringify({items:S.items,replies:S.replies,logs:reviewLogSince(0),convs:S.convs,lessons:S.lessons,cando:S.cando,xp:S.xp})"
PROFILE="""g=>{stopConv();S.me={g,name:'Ava',from:'ca',job:'teacher'};S.sound=true;personalise();save();}"""
INVENTORY="""()=>CONVS.flatMap(c=>c.all.filter(l=>l.kind==='p'&&l.lt).map(l=>({id:l.id,lt:l.lt,audio:l.au||l.id,speaker:c.cast[l.who].name,voice:castVoice(c.cast[l.who])})))"""
MEDIA="""async p=>{stopAllAudio();const l=BYID[p.sourceId];await WordamiPracticeUI.listen(l.lt,l,p.voice);return true;}"""

def main():
 files=['index.html','sw.js','lang/lt.js','lang/es.js','lithuanian-dialogue-audio.js','lithuanian-partner-preparation.js']+[p['file'] for p in PATCHES]
 hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};parent=ROOT/'output/reference-snapshot-3.185'
 for f in ['lang/lt.js','lang/es.js','course-path.js','learning-design.js','activity-core.js','unit-progress.js','unit-application.js','unit-application-content.js','lithuanian-dialogue-context.js','cue-audio/lt-egle-allergy-female-v1.mp3','cue-audio/lt-laura-tired-female-v1.mp3']:
  assert (ROOT/f).read_bytes()==(parent/f).read_bytes(),f
 clean=lambda s:re.sub(r'^const (?:APP_RELEASE|APP_VERSION|WHATS_NEW)=.*$','',s,flags=re.M)
 assert clean((ROOT/'index.html').read_text(encoding='utf8'))==clean((parent/'index.html').read_text(encoding='utf8'))
 for r in NEW.values():assert hashlib.sha256((ROOT/r['original_recording']).read_bytes()).hexdigest()==r['original_recording_sha256']
 baseline={r['id']:r for r in json.loads((ROOT/'output/incoming-all-partner-lines-3.185.json').read_text(encoding='utf8'))['lines']};assert len(baseline)==554
 rows=[];s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
 try:
  with sync_playwright() as w:
   b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(service_workers='block');page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(url+'?lang=lt');ready(page);page.evaluate(FOUNDATIONS_SEED);progress=page.evaluate(PROGRESS)
   for g in ['f','m','f','','m','f']:
    page.evaluate(PROFILE,g);actual=page.evaluate(INVENTORY);assert len(actual)==554
    for a in actual:
     old=baseline[a['id']];new=NEW.get(a['id']);active=new and new['target_learner_gender']==('f' if g=='f' else 'm')
     assert a['lt']==(new['text'] if active else old['female' if g=='f' else 'male']),a
     assert a['audio']==(new['pair_id'] if active else old['female_audio' if g=='f' else 'male_audio']),a
     assert a['voice']==old['voice'] and a['speaker']==old['speaker']
    assert page.evaluate(PROGRESS)==progress;rows.append(dict(case='all554-partner-lines-six-profile-switches-exact-scoped-deltas',g=g,passed=True))
   old_records=page.evaluate("source=>{const env={};new Function('globalThis',source)(env);return env.WordamiPartnerPreparation.records();}",(parent/'lithuanian-partner-preparation.js').read_text(encoding='utf8'))
   current=page.evaluate('WordamiPartnerPreparation.records()');old_map={(r['line'],r['form']):r for r in old_records};now_map={(r['line'],r['form']):r for r in current}
   assert len(old_map)==312 and len(now_map)==324 and all(now_map[k]==v for k,v in old_map.items());rows.append(dict(case='all312-original-preparation-records-retained-only12-added',passed=True))
   for alias in BOUND['preparation_aliases']:
    patch=next(p for p in PATCHES if p['sourceId']==alias['line']);page.evaluate(PROFILE,patch['gender'])
    for form,meaning in alias['forms'].items():
     args=dict(owner=patch['owner'],line=patch['sourceId'],form=form)
     got=page.evaluate("a=>partnerPreparation(a.form,CONV_BY[a.owner],a.line)",args);assert got==dict(meaning=meaning,kind='form'),dict(args=args,got=got)
     assert page.evaluate("a=>!WordamiPartnerPreparation.get('es',a.owner,a.line,a.form)&&!WordamiPartnerPreparation.get('lt','cv999',a.line,a.form)&&!partnerPreparation(a.form,CONV_BY[a.owner],a.owner+':999')",args)
     page.evaluate(PROFILE,'m' if patch['gender']=='f' else 'f');assert page.evaluate("a=>partnerPreparation(a.form,CONV_BY[a.owner],a.line)===null",args)
     page.evaluate(PROFILE,patch['gender']);rows.append(dict(case='active-form-meaning-with-inactive-wrong-line-owner-and-es-isolation',id=patch['sourceId'],form=form,passed=True))
   # Real incoming delivery, not only a constructed text string or history fixture.
   for patch in PATCHES[2:]:
    page.evaluate(PROFILE,patch['gender']);before=page.evaluate('JSON.stringify({items:S.items,replies:S.replies,logs:reviewLogSince(0)})')
    page.evaluate("p=>{const c=CONV_BY[p.owner],K=cvKeys(c),flat=ls=>ls.flatMap(l=>l.kind==='c'?[l.opts[0].line,...flat(l.opts[0].then)]:[l]),lines=flat(c.lines);startConv(c.id,'text',null,{id:c.id,mode:'text',i:lines.findIndex(l=>l.id===p.sourceId),lines:lines.map(l=>K.r.get(l)),mistakes:0,turns:0,heard:0,peeks:0,played:[],startedAt:Date.now()});}",patch)
    page.wait_for_function("text=>[...document.querySelectorAll('#msgs .msg.them .lt')].some(e=>e.textContent===text)",arg=patch['text']);page.evaluate('stopConv()')
    assert page.evaluate('JSON.stringify({items:S.items,replies:S.replies,logs:reviewLogSince(0)})')==before
    page.screenshot(path=str(OUT/(patch['sourceId'].replace(':','-')+'-incoming.png')))
    page.evaluate("p=>{const a=getPlayer(p.voice,p.unit);window.playProbe={started:false};a.addEventListener('playing',()=>playProbe.started=true,{once:true});say(BYID[p.sourceId],false,p.voice);}",patch)
    page.wait_for_function("p=>playProbe.started&&players[p.voice+'_'+p.unit].paused&&players[p.voice+'_'+p.unit].currentTime>=p.duration-.25",arg=patch,timeout=20000)
    rows.append(dict(case='actual-incoming-ui-and-real-fixed-speaker-paired-playback',id=patch['sourceId'],g=patch['gender'],passed=True))
   # Observe the real native blob player used by the shared practice listener.
   page.evaluate("()=>{window.practiceAudioEvents=[];const Original=window.Audio;window.Audio=function(...args){const a=new Original(...args);for(const event of ['playing','timeupdate','pause','ended'])a.addEventListener(event,()=>practiceAudioEvents.push({event,time:a.currentTime,src:a.src}));return a;};window.Audio.prototype=Original.prototype;}")
   for patch in PATCHES:
    page.evaluate(PROFILE,patch['gender']);page.evaluate('practiceAudioEvents=[]');assert page.evaluate(MEDIA,patch)
    events=page.evaluate("practiceAudioEvents.filter(e=>e.src.startsWith('blob:'))");assert any(e['event']=='playing' for e in events) and any(e['time']>.25 for e in events) and any(e['event'] in ['pause','ended'] for e in events),patch['sourceId']
    rows.append(dict(case='actual-shared-practice-blob-player-completes-all11-sidecars',id=patch['sourceId'],passed=True))
   c.close();c=b.new_context();page=c.new_page();page.goto(url+'?lang=lt');ready(page);page.wait_for_function('!!navigator.serviceWorker.controller');page.evaluate(FOUNDATIONS_SEED)
   for patch in PATCHES:
    page.evaluate(PROFILE,patch['gender']);assert page.evaluate("p=>readyPlan().files.includes(audioAt(p.sourceId,p.voice))&&offlineFiles().includes(audioAt(p.sourceId,p.voice))",patch)
    page.evaluate("async p=>{await (await fetch(audioAt(p.sourceId,p.voice))).arrayBuffer();}",patch)
   page.evaluate('refreshHave()');page.wait_for_function('haveReady');page.evaluate(PROFILE,'f');c.set_offline(True);page.reload();ready(page);page.wait_for_function('haveReady')
   for patch in PATCHES:
    page.evaluate(PROFILE,patch['gender']);assert page.evaluate("p=>hearable(BYID[p.sourceId],p.voice)",patch)
    got=page.evaluate("async p=>{const r=await fetch(audioAt(p.sourceId,p.voice),{headers:{Range:'bytes=0-99'}});return {status:r.status,range:r.headers.get('Content-Range'),bytes:(await r.arrayBuffer()).byteLength};}",patch)
    size=(ROOT/patch['file']).stat().st_size;assert got==dict(status=206,range='bytes 0-99/'+str(size),bytes=100),patch['sourceId']
    rows.append(dict(case='offline-reload-all11-pairs-and-exact-cached-byte-ranges',id=patch['sourceId'],passed=True))
   for id in ['cv31:5','cv52:0','cv3:9','cv27:13']:
    patch=next(p for p in PATCHES if p['sourceId']==id);page.evaluate(PROFILE,patch['gender']);assert page.evaluate(MEDIA,patch);rows.append(dict(case='real-offline-full-practice-female-male-and-old-pair-regressions',id=id,passed=True))
   c.set_offline(False);c.close();c=b.new_context(service_workers='block');page=c.new_page();page.goto(url+'?lang=es');ready(page)
   assert page.evaluate("ps=>ps.every(p=>!SMAP[p.voice]?.[p.unit])&&!WordamiDialogueAudio.files().some(f=>offlineFiles().includes(absUrl(f)))",PATCHES);rows.append(dict(case='spanish-recording-and-offline-plan-isolation',passed=True));c.close();assert not errors,errors;b.close()
 finally:s.shutdown()
 assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
 (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,all_partner_lines=554,existing_preparation_records=312,added_preparation_records=12,sidecar_pairs=11,limits=['All authored partner-line comparisons use two profile fixtures; arbitrary name/country/job combinations and new future content need their own review.','Real browser playback, approved text/voice metadata and decoded file integrity do not certify native acoustics or human fluency.','Only finite learner-address inflections change. Named actors, third parties, noun agreement, mixed groups, original recordings and existing credit rules remain protected.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows),partner_lines=554,sidecar_pairs=11)))

if __name__=='__main__':main()
