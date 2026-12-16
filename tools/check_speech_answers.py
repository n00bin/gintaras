"""Synthetic recognizer transcripts exercise the real speech callback, not acoustics."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready

FAKE_SR="""window.SpeechRecognition=class{start(){window.testRecognizer=this;}abort(){}};"""
CASES=[
 ('english','Labas vakaras!','Good evening!','Good evening!',False),
 ('native','Labas vakaras!','Good evening!','Labas vakaras!',True),
 ('negation','Aš negaliu. Aš turiu dirbti.',None,'Aš galiu. Aš turiu dirbti.',False),
 ('long-negation','Aš nesuprantu.',None,'Aš suprantu.',False),
 ('extra-negation','Aš suprantu.',None,'Aš nesuprantu.',False),
 ('extra-no','Aš galiu.',None,'Ne, aš galiu.',False),
 ('elision','Aš mokausi.',None,'Mokausi.',True),
 ('context-elision',['Nieko ypatingo. Aš mokausi.','Aš mokausi.'],None,'Mokausi.',True),
 ('required-ask-back','Gerai, ačiū. O tau?',None,'Gerai, ačiū.',False),
 ('required-decline','Laba diena! Ne, ačiū.',None,'Laba diena!',False),
 ('phonetic-twin','Taksi.', 'Taxi.','Taxi.',True),
 ('different-number','Kaina 15 eurų.',None,'Kaina 50 eurų.',False),
 ('same-number','Kaina 15 eurų.',None,'Kaina 15 eurų.',True),
 ('repeat-missing','Ačiū, ačiū!',None,'Ačiū!',False),
 ('accents','Aš mokausi.',None,'As mokausi.',True),
 ('different-course-word','Kava.','Coffee.','Kasa.',False),
 ('different-course-word-long','Vyras.','Man.','Vynas.',False),
 ('unaccented-negation','Aš nežiūriu.',None,'As ziuriu.',False),
 ('accent-meaning','Aš jį matau.',None,'Aš ji matau.',False),
]

def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['index.html','sw.js','lang/lt.js','lang/es.js']};rows=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(service_workers='block');c.add_init_script(FAKE_SR);p=c.new_page();p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p)
        for name,target,english,said,passed in CASES:
            result=p.evaluate("""async ({target,english,said})=>{const mic=document.createElement('button'),out=document.createElement('p');let result;hear(target,mic,out,(score,text,error,hit)=>result={score,text,error,hit},english);testRecognizer.onresult({results:[[{transcript:said}]]});/* a short word waits for its second saying */for(let k=0;k<40&&!result;k++)await new Promise(r=>setTimeout(r,100));return {...result,status:out.textContent};}""",dict(target=target,english=english,said=said))
            assert (result['score']>=.75)==passed,(name,result)
            rows.append(dict(name=name,expected_pass=passed,result=result));print(name,passed,flush=True)
        # Spanish keeps the same language boundary and may not drop a negation.
        p.goto(f'http://127.0.0.1:{server.server_port}/?lang=es');ready(p)
        for target,said in [('No entiendo.','Entiendo.'),('Buenas noches.','Good evening!')]:
            score=p.evaluate("([t,s])=>matchScore(s,t)",[target,said]);assert score<.75;rows.append(dict(language='es',target=target,said=said,score=score))
        b.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes}
    out=ROOT/('output/speech-answers-'+RELEASE);out.mkdir(parents=True,exist_ok=True)
    (out/'verification.json').write_text(json.dumps(dict(passed=True,release=RELEASE,sources_sha256=hashes,cases=rows,limits=['Injected recognizer transcripts; no real audio, pronunciation or native accuracy assessment.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()
