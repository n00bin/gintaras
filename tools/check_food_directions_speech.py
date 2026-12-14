"""Actual speech callback with controlled recognizer transcripts; not acoustic assessment."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_food_directions_cues import ROOT,Quiet,RELEASE,OUT,FILES,ready,FOUNDATIONS_SEED,CASES
from check_speech_recovery import SETUP,snap
from check_speech_answers import FAKE_SR

def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES};rows=[]
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    scenarios=[(owner,id,text,'plain') for owner,id,text in CASES]+[('cv22','cv22:16','Paduok druską, prašau.','helped'),('cv3','cv3:1','Staliuką trims, prašau.','negative'),('cv22','cv22:16','Sąskaitą, prašau.','negative')]
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True)
        for owner,id,text,mode in scenarios:
            print('Checking spoken '+id+' '+mode,flush=True);c=b.new_context(service_workers='block');c.add_init_script(FAKE_SR);p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP.replace('cv16',owner),dict(id=id,help=mode=='helped'));p.locator('#mic').wait_for();before=snap(p);p.locator('#mic').click();p.evaluate("text=>testRecognizer.onresult({results:[[{transcript:text}]]})",text)
            if mode=='negative':
                after=snap(p);assert before['items']==after['items'] and before['logs']==after['logs'] and before['i']==after['i']
            else:
                p.wait_for_function('CV.played.length>0');after=snap(p);row=after['saved']['played'][-1];assert row[3]==text and row[7]=='recognised' and row[1]==(mode=='plain'),(id,row)
                actual=p.evaluate('t=>[...new Set(replyParts(t).map(p=>p.item.id))]',text);changed=[i for i in before['items'] if before['items'][i]!=after['items'][i]];assert set(changed)==(set(actual) if mode=='plain' else set()),(id,changed,actual)
                p.reload();ready(p);p.evaluate('owner=>startConv(owner,"speak",null,cvSaved())',owner);restored=snap(p);assert restored['items']==after['items'] and restored['logs']==after['logs'] and restored['checked']==after['checked'];assert text in p.locator('#msgs .msg.me .lt').all_text_contents()
            rows.append(dict(id=id,mode=mode,passed=True));c.close()
        b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES}
    (OUT/'speech-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Injected recognizer transcripts, not human sound, pronunciation or fluency assessment.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))

if __name__=='__main__':main()
