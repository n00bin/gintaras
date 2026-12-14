"""Ordinary word recognition: durable results and model-assisted vs recalled evidence.

Synthetic recognizer output verifies application bookkeeping, not pronunciation.
"""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from check_contextual_passages import INSTALL,submit
from check_speech_answers import FAKE_SR

SETUP=INSTALL.replace("arg.guided?{mode:'aloud',notNow:null}:{notNow:today()}","{mode:'mic',notNow:null}")
SNAP="""()=>({correct:Q.correct,mic:Q.spkMic||0,recall:Q.recall||0,nearly:Q.nearly||0,shown:Q.shownN,word:JSON.stringify(S.items[Q.queue[Q.idx].item.id]),logs:JSON.stringify(reviewLogSince(0)),durable:JSON.stringify(JSON.parse(localStorage.getItem(LOGKEY)||'[]'))})"""

def main():
    files=['index.html','sw.js','lang/lt.js','lang/es.js']
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};rows=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        for mode in ['known','known-offline','assisted','retry','fresh','fresh-hidden','spanish','incorrect']:
            print('Checking recognised '+mode,flush=True)
            c=browser.new_context(service_workers='allow' if mode=='known-offline' else 'block',viewport={'width':390,'height':844});c.add_init_script(FAKE_SR)
            p=c.new_page();p.goto(f'http://127.0.0.1:{server.server_port}/?lang='+('es' if mode=='spanish' else 'lt'));ready(p)
            item=p.evaluate("()=>{const it=ITEMS.find(i=>i.lt==='Labas')||ITEMS.find(i=>i.lt==='Hola');return {id:it.id,lt:it.lt}}")
            p.evaluate(SETUP,dict(id=item['id'],type='speak',fresh=mode.startswith('fresh')))
            if mode=='retry':p.evaluate('Q.queue[Q.idx].retry=true;renderStep()')
            if mode=='fresh-hidden':p.evaluate('Q.queue[Q.idx].blind=true;renderStep()')
            if mode=='known-offline':p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000)
            before=p.evaluate(SNAP)
            if mode=='assisted':
                p.wait_for_function("!document.querySelector('#showans').disabled");p.locator('#showans').click()
            p.locator('#mic').click();p.evaluate("t=>testRecognizer.onresult({results:[[{transcript:t}]]})",'visiškai neteisingas atsakymas' if mode=='incorrect' else item['lt'])
            after=p.evaluate(SNAP)
            if mode=='incorrect':
                assert after['correct']==after['mic']==after['recall']==0
            else:
                assert after['mic']==1
                assert after['recall']==(1 if mode in ['known','known-offline','fresh-hidden','spanish'] else 0)
                initial=json.loads(before['word']);final=json.loads(after['word'])
                if mode in ['retry','assisted']:
                    for key in ['lvl','ok','bad','fs','ivl','due','up','recD','recAt']:
                        assert initial.get(key)==final.get(key),(mode,key,initial,final)
                elif mode=='fresh':assert initial['lvl']==0 and final['lvl']==1 and not final.get('recD')
                elif mode=='fresh-hidden':assert initial['lvl']==0 and final['lvl']==1 and final.get('recD')
                else:assert final['lvl']==4
                assert after['logs']==after['durable'],(mode,after)
            if mode=='known-offline':c.set_offline(True)
            for _ in range(2):
                p.reload();ready(p);p.evaluate('resumePlace();stopHearing()')
                restored=p.evaluate(SNAP)
                # Unanswered redraws are still presentations; accepted receipts are not.
                assert {k:v for k,v in after.items() if k!='shown'}=={k:v for k,v in restored.items() if k!='shown'},(mode,after,restored)
                if mode!='incorrect':
                    assert after['shown']==restored['shown']
                    assert p.locator('#mic').count()==0
                    assert 'saved speaking result' in p.locator('#stage').inner_text().lower()
            if mode!='incorrect':
                submit(p);assert p.locator('#mic').count()==0
            rows.append(dict(mode=mode,passed=True,recall=after['recall'],mic=after['mic']))
            c.close()
        browser.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    out=ROOT/('output/word-speech-'+RELEASE);out.mkdir(parents=True,exist_ok=True)
    (out/'verification.json').write_text(json.dumps(dict(passed=True,release=RELEASE,sources_sha256=hashes,cases=rows,limits=['Synthetic transcripts, valid saved word fixtures; no acoustic or human learning assessment.']),indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(passed=True,cases=len(rows))))

if __name__=='__main__':main()

