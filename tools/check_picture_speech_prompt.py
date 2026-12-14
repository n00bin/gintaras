"""Image-first known-word speech, explicit meaning help and saved support boundaries."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from check_contextual_passages import INSTALL
from check_speech_answers import FAKE_SR
SETUP=INSTALL.replace("arg.guided?{mode:'aloud',notNow:null}:{notNow:today()}","{mode:'mic',notNow:null}")

def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['index.html','sw.js','lang/lt.js','lang/es.js']};rows=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True)
        for gender,mode in [('m','unaided'),('f','unaided'),('f','meaning'),('m','meaning-reload'),('f','model-reload'),('f','fresh'),('m','spanish')]:
            print('Checking '+gender+' '+mode,flush=True);c=b.new_context(service_workers='block',viewport={'width':390,'height':844});c.add_init_script(FAKE_SR);p=c.new_page();p.goto(f'http://127.0.0.1:{server.server_port}/?lang='+('es' if mode=='spanish' else 'lt'));ready(p)
            p.evaluate('g=>{S.me={g};personalise();}',gender);it=p.evaluate("()=>{const i=ITEMS.find(i=>norm(i.lt)===('kava'));return i?{id:i.id,lt:i.lt,en:i.en}:null}") if mode!='spanish' else p.evaluate("()=>{const i=ITEMS.find(i=>norm(i.lt)==='café');return {id:i.id,lt:i.lt,en:i.en}}")
            p.evaluate(SETUP,dict(id=it['id'],type='speak',fresh=mode=='fresh'));before=p.evaluate('id=>JSON.stringify(S.items[id])',it['id'])
            if mode in ['fresh','spanish']:
                assert p.locator('#saymeaning').count()==0
                assert (p.locator('#sayans').count()==0) if mode=='fresh' else p.locator('#sayans').is_hidden()
                assert it['en'] in p.locator('#stage').inner_text();rows.append(dict(gender=gender,mode=mode,passed=True));c.close();continue
            p.locator('#saymeaning').wait_for();assert p.locator('#saymeaning-text').is_hidden() and p.locator('#sayans').is_hidden();assert p.locator('#stage .picwrap img').count()>0
            if mode.startswith('meaning'):p.locator('#saymeaning').click();assert p.locator('#saymeaning-text').is_visible() and p.locator('#sayans').is_hidden();assert p.evaluate('savedPlace().queue[0].meaningHint')
            if mode=='model-reload':p.locator('#showans').click();assert p.locator('#sayans').is_visible() and p.evaluate('savedPlace().queue[0].answerShown')
            if mode.endswith('reload'):
                p.reload();ready(p);p.evaluate('resumePlace()');p.locator('#mic').wait_for();assert p.evaluate('Q.queue[Q.idx].meaningHint||Q.queue[Q.idx].answerShown')
                if mode.startswith('meaning'):assert p.locator('#saymeaning-text').is_visible()
            assert p.evaluate('id=>JSON.stringify(S.items[id])',it['id'])==before
            p.locator('#mic').click();p.evaluate("t=>testRecognizer.onresult({results:[[{transcript:t}]]})",it['lt'])
            result=p.evaluate('id=>({recall:Q.recall||0,word:structuredClone(S.items[id]),heard:Q.spkMic||0})',it['id']);assert result['heard']==1
            if mode=='unaided':assert result['recall']==1 and result['word']['lvl']==4
            else:
                assert result['recall']==0 and result['word']['lvl']==3
                initial=json.loads(before)
                for key in ['lvl','ok','bad','fs','ivl','due','up','recD','recAt']:
                    assert result['word'].get(key)==initial.get(key),(mode,key,initial.get(key),result['word'].get(key))
            rows.append(dict(gender=gender,mode=mode,passed=True,recall=result['recall']));c.close()
        b.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes}
    out=ROOT/('output/picture-speech-'+RELEASE);out.mkdir(parents=True,exist_ok=True);(out/'verification.json').write_text(json.dumps(dict(passed=True,release=RELEASE,sources_sha256=hashes,cases=rows,limits=['Synthetic recognizer transcripts; no pronunciation or human image-understanding evidence.','Lithuanian known picturable speech cards only; new-word definitions and Spanish prompts retain current behavior.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()
