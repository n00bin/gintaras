"""Six authored spoken alternatives, time/destination negatives and assisted recovery."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_transport_cues import ROOT,Quiet,RELEASE,OUT,FILES,ready,FOUNDATIONS_SEED,CASES
from check_speech_recovery import SETUP as BASE,snap
from check_speech_answers import FAKE_SR
SETUP=BASE.replace('cv16','cv23').replace('K=cvKeys(c),base=',"K=cvKeys(c),lines=id.includes('o0')?c.lines.flatMap(l=>l.kind==='c'?[l.opts[0].line,...l.opts[0].then]:[l]):c.lines,base=").replace('i:c.lines.findIndex','i:lines.findIndex').replace('lines:c.lines.map','lines:lines.map')

def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES};rows=[]
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    scenarios=[(id,text,'plain') for _,id,text in CASES]+[('cv23:9','Kada atvyksta?','helped'),('cv23:5','Kada atvyksta?','negative'),('cv23:14','Nuvežkite mane į oro uostą.','negative')]
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True)
        for id,text,mode in scenarios:
            print('Checking transport speech '+id+' '+mode,flush=True);c=b.new_context(service_workers='block');c.add_init_script(FAKE_SR);p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(id=id,help=mode=='helped'));p.locator('#mic').wait_for();before=snap(p);p.locator('#mic').click();p.evaluate("text=>testRecognizer.onresult({results:[[{transcript:text}]]})",text)
            if mode=='negative':
                after=snap(p);assert before['items']==after['items'] and before['logs']==after['logs'] and before['i']==after['i']
            else:
                p.wait_for_function('CV.played.length>0');after=snap(p);row=after['saved']['played'][-1];assert row[3]==text and row[7]=='recognised' and row[1]==(mode=='plain'),(id,row)
                actual=p.evaluate('t=>[...new Set(replyParts(t).map(p=>p.item.id))]',text);changed=[i for i in before['items'] if before['items'][i]!=after['items'][i]];assert set(changed)==(set(actual) if mode=='plain' else set()),(id,changed,actual)
                p.reload();ready(p);p.evaluate("startConv('cv23','speak',null,cvSaved())");restored=snap(p);assert restored['items']==after['items'] and restored['logs']==after['logs'] and restored['checked']==after['checked'];assert text in p.locator('#msgs .msg.me .lt').all_text_contents()
            rows.append(dict(id=id,mode=mode,passed=True));c.close()
        b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES}
    (OUT/'speech-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Controlled recognizer-output callbacks, not human acoustics or pronunciation.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))

if __name__=='__main__':main()
