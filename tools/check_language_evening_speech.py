"""Short recognised response, requested help and opposite meaning on Laura's real turn."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from check_speech_recovery import SETUP as BASE_SETUP,snap
from check_speech_answers import FAKE_SR
from curriculum_fixtures import FOUNDATIONS_SEED

def main():
    files=['index.html','sw.js','lithuanian-language-evening-story.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};rows=[]
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True)
        for mode in ['plain','helped','opposite']:
            print('Checking Laura speech '+mode,flush=True)
            c=b.new_context(service_workers='block');c.add_init_script(FAKE_SR);p=c.new_page();p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
            p.evaluate(BASE_SETUP.replace('cv16','cv17'),dict(id='cv17:13',help=mode=='helped'));p.locator('#mic').wait_for();before=snap(p)
            text='Suprantu.' if mode=='opposite' else 'Nesuprantu.'
            p.locator('#mic').click();p.evaluate("text=>testRecognizer.onresult({results:[[{transcript:text}]]})",text);after=snap(p)
            if mode=='opposite':assert before['items']==after['items'] and before['logs']==after['logs'] and before['i']==after['saved']['i']
            else:
                assert after['saved']['i']==before['i']+1 and after['saved']['checked']==2 and after['saved']['heard']==3
                row=after['saved']['played'][-1];assert row[3]==text and row[7]=='recognised' and row[1]==(mode=='plain')
                actual=p.evaluate('t=>[...new Set(replyParts(t).map(p=>p.item.id))]',text);changed=[id for id in before['items'] if before['items'][id]!=after['items'][id]]
                assert set(changed)==(set(actual) if mode=='plain' else set())
                p.reload();ready(p);p.evaluate("startConv('cv17','speak',null,cvSaved())");restored=snap(p)
                assert restored['items']==after['items'] and restored['logs']==after['logs'] and restored['checked']==2 and restored['heard']==3
                assert text in p.locator('#msgs .msg.me .lt').all_text_contents()
            rows.append(dict(mode=mode,passed=True));c.close()
        b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    out=ROOT/('output/language-evening-'+RELEASE);out.mkdir(parents=True,exist_ok=True)
    (out/'speech-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Injected recognizer outputs and valid saved-turn fixtures; no acoustic or pronunciation assessment.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))

if __name__=='__main__':main()
