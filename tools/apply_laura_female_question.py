"""Bind one reviewed paired incoming address; preserve source packs and old recordings."""
import hashlib,json,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1]
j=json.loads((R/'output/judges/laura-female-question-design-3.184.json').read_text(encoding='utf8'))
assert j['status']=='CONDITIONAL_BOUNDED_DESIGN_APPROVAL'
meta=json.loads((R/'output/laura-question-audio/record.json').read_text(encoding='utf8'))
assert meta['text']=='Gerai. Tu pavargusi?' and meta['duration_seconds']==2.088
source=R/'output/laura-question-audio/lt-laura-tired-female-v1.mp3'
assert hashlib.sha256(source.read_bytes()).hexdigest()==meta['sha256'] and meta['sha256'] in json.dumps(j)
dest=R/'cue-audio/lt-laura-tired-female-v1.mp3';assert not dest.exists()
p=R/'lithuanian-dialogue-audio.js';s=p.read_text(encoding='utf8');assert s==(R/'output/reference-snapshot-3.184/lithuanian-dialogue-audio.js').read_text(encoding='utf8')
assert 'lauraProfile' not in s
s=s.replace('const originals=new WeakMap();',"const originals=new WeakMap();\nconst lauraFile='cue-audio/lt-laura-tired-female-v1.mp3',lauraId='cue27:13',lauraUnit='cue27',lauraVoice='laomedeia',lauraOriginals=new WeakMap();\nfunction lauraProfile(by,g){\n const line=by?.cv27?.all.find(l=>l.id==='cv27:13');if(!line)return;\n if(!lauraOriginals.has(line))lauraOriginals.set(line,{lt:line.lt,au:line.au,ht:line.ht});\n const old=lauraOriginals.get(line);\n if(g==='f'){line.lt='Gerai. Tu pavargusi?';line.au=lauraId;line.ht=line.lt;}\n else{line.lt=old.lt;line.au=old.au;line.ht=old.ht;}\n}")
s=s.replace('function profile(by,g){','function profile(by,g){\n lauraProfile(by,g);')
s=s.replace('return v===voice&&u===unit?file:null;','return v===voice&&u===unit?file:v===lauraVoice&&u===lauraUnit?lauraFile:null;')
s=s.replace('const files=()=>[file];','const files=()=>[file,lauraFile];')
anchor=' SMAP[voice][unit]={[id]:[0,1.368]};';assert s.count(anchor)==1
s=s.replace(anchor,anchor+"\n if(CAST_GV['Laura']!==lauraVoice||!SMAP[lauraVoice]||SMAP[lauraVoice][lauraUnit])throw Error('Laura audio voice or sidecar unit mismatch.');\n SMAP[lauraVoice][lauraUnit]={[lauraId]:[0,2.088]};")
shutil.copyfile(source,dest);p.write_text(s,encoding='utf8')
p=R/'index.html';s=p.read_text(encoding='utf8');assert "APP_RELEASE='3.184'" in s;s=s.replace("APP_RELEASE='3.184'","APP_RELEASE='3.185'").replace('const APP_VERSION=256;','const APP_VERSION=257;')
a=s.index("const WHATS_NEW='");b=s.index('\n',a);s=s[:a]+"const WHATS_NEW='Laura now addresses a saved female learner with the matching tired-form question and recording. Her own voice stays fixed, and existing male/default dialogue remains available.';"+s[b:];p.write_text(s,encoding='utf8')
p=R/'sw.js';s=p.read_text(encoding='utf8');assert 'gintaras-shell-v256' in s;p.write_text(s.replace('gintaras-shell-v256','gintaras-shell-v257'),encoding='utf8')
print('Bound reviewed female-address text/audio for Laura; actual switching/playback/offline verification pending.')
