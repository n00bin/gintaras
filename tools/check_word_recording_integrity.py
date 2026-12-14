"""Actual captured fake-mic comparison preserves model-vs-recall scheduling boundaries."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from check_contextual_passages import INSTALL

SETUP=INSTALL.replace("arg.guided?{mode:'aloud',notNow:null}:{notNow:today()}","{mode:'mic',notNow:null}")

def main():
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['index.html','sw.js']};rows=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True,args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--autoplay-policy=no-user-gesture-required'])
        for mode in ['known','retry','fresh-model','fresh-hidden']:
            print('Checking recorded '+mode,flush=True)
            c=b.new_context(service_workers='block',permissions=['microphone']);p=c.new_page();p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p)
            item=p.evaluate("()=>({id:ITEMS.find(i=>i.lt==='Labas').id})")
            p.evaluate(SETUP,dict(id=item['id'],type='speak',fresh=mode.startswith('fresh')))
            p.evaluate("arg=>{stopHearing();SR_BAD=true;S.sound=true;Q.queue[Q.idx].rec=true;Q.queue[Q.idx].retry=arg==='retry';if(arg==='fresh-model')rec(Q.queue[Q.idx].item.id).seen=false;renderStep();}",mode)
            before=p.evaluate('id=>structuredClone(S.items[id])',item['id'])
            p.locator('#recb').click();p.wait_for_function('!!recNow');p.wait_for_timeout(1500);p.locator('#recb').click()
            p.wait_for_function("!document.querySelector('#rate').hidden&&!document.querySelector('[data-rate=good]').disabled",timeout=30000)
            assert p.evaluate('!!recAudio?.ended')
            p.locator('[data-rate=good]').click()
            after=p.evaluate('id=>structuredClone(S.items[id])',item['id'])
            if mode=='retry':
                for k in ['lvl','ok','bad','fs','ivl','due','up','recD','recAt']:assert before.get(k)==after.get(k),(mode,k,before,after)
            elif mode=='fresh-model':assert after['lvl']==1 and not after.get('recD'),after
            elif mode=='fresh-hidden':assert after['lvl']==1 and after.get('recD'),after
            else:assert after['lvl']==4 and after.get('recD')
            logs=p.evaluate('JSON.stringify(reviewLogSince(0))');assert logs==p.evaluate("JSON.stringify(JSON.parse(localStorage.getItem(LOGKEY)||'[]'))")
            p.reload();ready(p)
            assert after==p.evaluate('id=>structuredClone(S.items[id])',item['id'])
            assert logs==p.evaluate('JSON.stringify(reviewLogSince(0))')
            rows.append(dict(mode=mode,passed=True,level=after['lvl']));c.close()
        b.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes}
    out=ROOT/('output/word-speech-'+RELEASE);out.mkdir(parents=True,exist_ok=True)
    (out/'recording-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Actual fake-device capture and full course/learner playback; self-comparison, not pronunciation assessment.']),indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(passed=True,cases=len(rows))))

if __name__=='__main__':main()
