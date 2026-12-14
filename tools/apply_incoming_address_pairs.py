"""Bind exact reviewed sidecars and finite meanings, retaining existing pair behavior."""
import hashlib,json,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1];O=R/'output/incoming-address-pairs-audio'
def read(p):return json.loads((R/p).read_text(encoding='utf8'))
def sha(p):return hashlib.sha256((R/p).read_bytes()).hexdigest()

def main():
 j=read('output/judges/incoming-address-audio-3.185.json');assert j['status']=='PASS_BOUNDED_AUDIO_INTEGRITY'
 manifest=read('output/incoming-address-pairs-audio/recordings.json');assert len(manifest['records'])==9
 assert sha(j['manifest']['path'])==j['manifest']['sha256']
 review=read('output/judges/incoming-address-pairs-design-3.185.json');assert review['status']=='CONDITIONAL_DESIGN_ACCEPT'
 for p,h in manifest['source_review_sha256'].items():assert sha(p)==h,p
 for p in ['lithuanian-dialogue-audio.js','lithuanian-partner-preparation.js']:
  assert (R/p).read_bytes()==(R/'output/reference-snapshot-3.185'/p).read_bytes(),p
 patches=[dict(owner='cv3',sourceId='cv3:9',speaker='Eglė',voice='aoede',gender='f',original='Ar jūs alergiškas?',text='Ar jūs alergiška?',id='cue3:9',unit='cue3',file='cue-audio/lt-egle-allergy-female-v1.mp3',duration=1.368),dict(owner='cv27',sourceId='cv27:13',speaker='Laura',voice='laomedeia',gender='f',original='Gerai. Tu pavargęs?',text='Gerai. Tu pavargusi?',id='cue27:13',unit='cue27',file='cue-audio/lt-laura-tired-female-v1.mp3',duration=2.088)]
 # Validate the complete public binding before copying any files.
 for r in manifest['records']:
  assert sha(r['private_file'])==r['sha256'] and r['sha256'] in json.dumps(j),r['source_id']
  assert sha(r['original_recording'])==r['original_recording_sha256'] and not (R/r['candidate_file']).exists()
  patches.append(dict(owner=r['owner'],sourceId=r['source_id'],speaker=r['fixed_speaker'],voice=r['fixed_voice_code'],gender=r['target_learner_gender'],original=r['original_text'],text=r['text'],id=r['pair_id'],unit=r['unit'],file=r['candidate_file'],duration=r['duration_seconds']))
 assert len({p['sourceId'] for p in patches})==len(patches)==11
 for r in manifest['records']:shutil.copyfile(R/r['private_file'],R/r['candidate_file'])
 template=(R/'tools/incoming_address_registry_template.js').read_text(encoding='utf8');assert template.count('__PATCHES__')==1
 (R/'lithuanian-dialogue-audio.js').write_text(template.replace('__PATCHES__',json.dumps(patches,ensure_ascii=False,separators=(',',':'))),encoding='utf8')
 aliases=review['preparation_design']['aliases'];assert sum(len(a['forms']) for a in aliases)==12
 entries={a['line']:{w:[meaning,'form'] for w,meaning in a['forms'].items()} for a in aliases}
 p=R/'lithuanian-partner-preparation.js';s=p.read_text(encoding='utf8');at=s.index('function get(')
 block='/* Exact paired learner-address forms; original meanings and exposure rules remain. */\nconst addressForms='+json.dumps(entries,ensure_ascii=False,separators=(',',':'))+';\nfor(const [line,forms] of Object.entries(addressForms))Object.assign(entries[line]||(entries[line]={}),forms);\n'
 s=s[:at]+block+s[at:];p.write_text(s,encoding='utf8')
 p=R/'index.html';s=p.read_text(encoding='utf8');assert "APP_RELEASE='3.185'" in s;s=s.replace("APP_RELEASE='3.185'","APP_RELEASE='3.186'").replace('const APP_VERSION=257;','const APP_VERSION=258;')
 a=s.index("const WHATS_NEW='");b=s.index('\n',a);s=s[:a]+"const WHATS_NEW='Incoming dialogue now matches your saved gender in nine more situations, with paired recordings in each character’s own voice and matching word meanings.';"+s[b:];p.write_text(s,encoding='utf8')
 p=R/'sw.js';s=p.read_text(encoding='utf8');assert 'gintaras-shell-v257' in s;p.write_text(s.replace('gintaras-shell-v257','gintaras-shell-v258'),encoding='utf8')
 bound=dict(build='3.186/258',status='BOUND_PENDING_ACTUAL_APP_REVIEW',patches=patches,preparation_aliases=aliases,private_recordings=manifest['records'],audio_review='output/judges/incoming-address-audio-3.185.json',design_review='output/judges/incoming-address-pairs-design-3.185.json')
 (O/'bound.json').write_text(json.dumps(bound,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print('Bound nine reviewed incoming address variants and twelve finite meaning aliases; actual app review pending.')

if __name__=='__main__':main()
