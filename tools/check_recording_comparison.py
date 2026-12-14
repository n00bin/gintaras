"""Captured fake microphone audio checks current-recording playback gates, not speech quality."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
from check_speech_recovery import SETUP

def main():
    files=['index.html','sw.js','activities.js','foundation-ui.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};rows=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True,args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--autoplay-policy=no-user-gesture-required'])
        for mode in ['full','paused-and-replaced']:
            print('Checking '+mode,flush=True);c=b.new_context(service_workers='block',permissions=['microphone'],viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
            setup=SETUP.replace('S.sound=false','S.sound=true').replace('save();startConv','SR_BAD=true;save();startConv');p.evaluate(setup,dict(id='cv16:3',help=False));p.locator('#recb').wait_for();p.locator('#recb').click();p.wait_for_function('!!recNow');p.wait_for_timeout(5000);p.locator('#recb').click()
            p.wait_for_function('!!recAudio&&!recAudio.paused&&!recAudio.ended&&recAudio.currentTime>.1',timeout=30000)
            during=p.evaluate('({time:recAudio.currentTime,duration:recAudio.duration,ended:recAudio.ended,proved:CV.proved||0})');assert during['time']<during['duration'] and not during['ended'] and p.locator('#crate').count()==0
            if mode=='paused-and-replaced':
                p.evaluate('recAudio.pause()');p.wait_for_function("document.querySelector('#srout').textContent.includes('did not finish')");assert p.locator('#crate').count()==0
                p.locator('#mine').click();p.wait_for_function('!!recAudio&&!recAudio.paused&&!recAudio.ended&&recAudio.currentTime>.1');p.locator('#recb').click();p.wait_for_function('!!recNow');assert p.locator('#crate').count()==0
                p.wait_for_timeout(1200);p.locator('#recb').click()
            p.wait_for_function('!!recAudio?.ended',timeout=30000);p.locator('#crate [data-crate=yes]').wait_for();p.wait_for_function("!document.querySelector('#crate [data-crate=yes]').disabled")
            assert p.evaluate('recAudio.ended&&!recNow');p.locator('#crate [data-crate=yes]').click();p.wait_for_function("CV.played.some(p=>p.ln.id==='cv16:3')")
            result=p.evaluate("({played:CV.played.find(p=>p.ln.id==='cv16:3').res,proved:CV.proved,checked:CV.checked,heard:CV.heard})");assert result['proved']==2 and result['checked']==1 and result['heard']==3 and result['played']==(mode=='full'),result
            assert not errors,errors;rows.append(dict(mode=mode,passed=True,during_own_playback=during,result=result));c.close()
        b.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes}
    out=ROOT/('output/recording-comparison-'+RELEASE);out.mkdir(parents=True,exist_ok=True);(out/'verification.json').write_text(json.dumps(dict(passed=True,release=RELEASE,sources_sha256=hashes,cases=rows,limits=['Actual Chrome capture of a fake microphone device and real course MP3 playback, not native speech or pronunciation validation.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()
