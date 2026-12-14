"""Record only the nine independently reviewed address variants, once each."""
import base64,hashlib,json,sys,urllib.error,urllib.request
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import make_audio as audio
R=Path(__file__).resolve().parents[1];O=R/'output/incoming-address-pairs-audio'
PROPOSAL='output/judges/incoming-learner-address-3.185/proposed-paired-text.json'
SECOND='output/judges/incoming-address-pairs-design-3.185.json'

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 proposal=json.loads((R/PROPOSAL).read_text(encoding='utf8'));second=json.loads((R/SECOND).read_text(encoding='utf8'))
 assert proposal['status']=='EXPLICIT_CANDIDATES_REQUIRE_SECOND_TEXT_REVIEW' and second['status']=='CONDITIONAL_DESIGN_ACCEPT'
 assert sha(R/proposal['source_audit'])==proposal['source_audit_sha256']
 for f,h in second['source_sha256'].items():assert sha(R/f)==h,f
 reviewed={p['source_id']:p for p in second['pairs']};assert len(reviewed)==len(proposal['candidates'])==9
 source=audio.course();native={e['id']:e['text'] for group in source['groups'].values() for e in group};O.mkdir(parents=True,exist_ok=True);records=[]
 # Validate the whole reviewed batch before issuing any paid requests.
 for c in proposal['candidates']:
  r=reviewed[c['source_id']];g=c['target_learner_gender']
  assert r['paired_sentence']==c['proposed_native_text'] and r['original_sentence']==c['current_male']==native[c['source_id']]
  assert r['affected_saved_gender'] in ([g] if g=='f' else ['m','m/default'])
  assert r['actual_voice']==c['fixed_voice_code'] and r['speaker']==c['fixed_speaker']
 review_hashes={PROPOSAL:sha(R/PROPOSAL),SECOND:sha(R/SECOND),proposal['source_audit']:sha(R/proposal['source_audit'])}
 for c in proposal['candidates']:
  id=c['source_id'];r=reviewed[id];g=c['target_learner_gender'];text=c['proposed_native_text'];voice=c['fixed_voice_code'];speaker=c['fixed_speaker'];owner=id.split(':')[0]
  assert r['paired_sentence']==text and r['original_sentence']==c['current_male']==native[id]
  assert r['affected_saved_gender'] in ([g] if g=='f' else ['m','m/default']) and r['actual_voice']==voice and r['speaker']==speaker
  assert hashlib.sha256(text.encode()).hexdigest()==r['paired_utf8_sha256'] and source['speakers'][id]==speaker
  assert source['castGv'].get(speaker,voice)==voice
  original=R/'audio'/(voice+'_'+owner+'.mp3');assert original.is_file()
  stem='lt-address-'+id.replace(':','-')+'-'+g+'-v1';dest=O/(stem+'.mp3');meta=O/(stem+'.json')
  google='lt-LT-Chirp3-HD-'+audio.VOICES.get(voice,voice[0].upper()+voice[1:])
  if dest.exists() or meta.exists():
   assert dest.exists() and meta.exists(),'Incomplete previous recording: refusing an accidental duplicate paid call.'
   record=json.loads(meta.read_text(encoding='utf8'));assert record['text']==text and record['google_voice']==google and record['sha256']==sha(dest)
   assert record['original_recording_sha256']==sha(original)
   print('Retained already recorded '+id+' '+g,flush=True)
  else:
   body=dict(input=dict(text=text),voice=dict(languageCode='lt-LT',name=google),audioConfig=dict(audioEncoding='MP3'))
   req=urllib.request.Request('https://texttospeech.googleapis.com/v1/text:synthesize?key='+audio.google_key(),data=json.dumps(body).encode(),headers={'Content-Type':'application/json'})
   try:
    with urllib.request.urlopen(req,timeout=40) as response:result=json.load(response)
   except urllib.error.HTTPError as error:raise SystemExit('Google TTS HTTP '+str(error.code)+' for '+id+'; no new recording saved for this line.') from None
   except (OSError,ValueError):raise SystemExit('Google TTS connection/response failed for '+id+'; no new recording saved for this line.') from None
   dest.write_bytes(base64.b64decode(result['audioContent'],validate=True));samples=audio.pcm(str(dest));duration=len(samples)/2/audio.RATE;assert .5<duration<30
   record=dict(source_id=id,owner=owner,target_learner_gender=g,fixed_speaker=speaker,fixed_voice_code=voice,google_voice=google,text=text,original_text=native[id],private_file=dest.relative_to(R).as_posix(),candidate_file='cue-audio/'+dest.name,pair_id='cue'+owner[2:]+':'+id.split(':')[1],unit='cue'+owner[2:],duration_seconds=duration,bytes=dest.stat().st_size,sha256=sha(dest),original_recording=original.relative_to(R).as_posix(),original_recording_sha256=sha(original),source_review_sha256=review_hashes,provenance='One bounded existing Google Cloud TTS request; no original recording rewritten.',limits='Generated recording decoded; not independent native acoustic certification; private and unbound.')
   meta.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print('Recorded '+id+' '+g+' '+str(duration)+'s',flush=True)
  records.append(record)
  (O/'recordings.json').write_text(json.dumps(dict(status='PRIVATE_RECORDED_NOT_BOUND',source_review_sha256=review_hashes,records=records),ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 print(json.dumps(dict(private_recordings=len(records),production_bindings_changed=False)))

if __name__=='__main__':main()
