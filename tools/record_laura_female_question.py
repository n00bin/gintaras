"""One bounded private recording for Laura addressing the saved female learner."""
import base64,hashlib,json,sys,urllib.error,urllib.request
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import make_audio as audio
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'output/laura-question-audio'
TEXT='Gerai. Tu pavargusi?'

def main():
 source=audio.course();assert source['castGv']['Laura']=='laomedeia' and source['speakers']['cv27:13']=='Laura'
 assert next(e['text'] for e in source['groups']['cv27'] if e['id']=='cv27:13')=='Gerai. Tu pavargęs?'
 # The female adjective already belongs to this exact scene's published learner reply.
 baseline=json.loads((ROOT/'output/next-context-source-3.184.json').read_text(encoding='utf8'))
 female=next(p for p in baseline['profiles'] if p['g']=='f');assert next(l['lt'] for l in female['lines'] if l['id']=='cv27:14o0')=='Taip, aš pavargusi.'
 OUT.mkdir(parents=True,exist_ok=True);dest=OUT/'lt-laura-tired-female-v1.mp3'
 if dest.exists():raise SystemExit('Private recording exists; refusing a duplicate paid request.')
 body=dict(input=dict(text=TEXT),voice=dict(languageCode='lt-LT',name='lt-LT-Chirp3-HD-Laomedeia'),audioConfig=dict(audioEncoding='MP3'))
 request=urllib.request.Request('https://texttospeech.googleapis.com/v1/text:synthesize?key='+audio.google_key(),data=json.dumps(body).encode(),headers={'Content-Type':'application/json'})
 try:
  with urllib.request.urlopen(request,timeout=40) as response:result=json.load(response)
 except urllib.error.HTTPError as error:raise SystemExit('Google TTS HTTP '+str(error.code)+'; no recording saved.') from None
 except (OSError,ValueError):raise SystemExit('Google TTS connection/response failed; no recording saved.') from None
 dest.write_bytes(base64.b64decode(result['audioContent'],validate=True));samples=audio.pcm(str(dest));duration=len(samples)/2/audio.RATE;assert .5<duration<8
 record=dict(text=TEXT,voice=body['voice'],source_line='cv27:13',named_speaker='Laura',learner_gender='f',duration_seconds=duration,sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),bytes=dest.stat().st_size,source='Existing Google Cloud TTS integration; one bounded synthesis request.',limits='Decoded generated audio, not native-speaker pronunciation certification; private and unbound.')
 (OUT/'record.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(recorded=True,duration_seconds=duration,bytes=record['bytes'])))

if __name__=='__main__':main()
