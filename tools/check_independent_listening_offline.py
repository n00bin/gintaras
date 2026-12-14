"""Cached new visit keeps its exact listening allocation and playback gate after reload."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_independent_listening_plan import ROOT,Quiet,RELEASE,OUT,ready,FOUNDATIONS_SEED,STATE,task,click,opening
def main():
    files=['index.html','sw.js','unit-application-content.js','unit-application.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True,args=['--autoplay-policy=no-user-gesture-required']);c=b.new_context();p=c.new_page();p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000);p.evaluate(FOUNDATIONS_SEED);opening(p);click(p,task(p));saved=p.evaluate(STATE)
        # Cache the exact forthcoming source recording, without answering or marking this task heard.
        p.evaluate("""async()=>{const s=JSON.parse(localStorage.getItem('wordami.topic.v1.lt.unit-u34')),t=WordamiUnitApplicationContent.find(t=>t.id==='unit-u34'),q=t.build(s.variant,s.plan)[2];await WordamiPracticeUI.listen(BYID[t.sources[q.audio].cardId].lt);}""")
        words=p.evaluate('JSON.stringify(S.items)');c.set_offline(True);p.reload();ready(p);p.locator('#a1-practice').wait_for(state='visible');assert p.evaluate(STATE)==saved;click(p,task(p));q=task(p);d=p.locator('#a1-practice');assert all(x.is_disabled() for x in d.locator('[data-topic-choice]').all())
        d.get_by_role('button',name='Play recording',exact=True).click();p.wait_for_function("[...document.querySelectorAll('#a1-practice [data-topic-choice]')].every(b=>!b.disabled)",timeout=20000);click(p,q);assert p.evaluate(STATE)['step']==3 and p.evaluate(STATE)['plan']==saved['plan'];assert p.evaluate('JSON.stringify(S.items)')==words
        p.screenshot(path=str(OUT/'offline-saved-plan-next-listening.png'));c.set_offline(False);c.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'offline-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,saved_plan_preserved=True,real_cached_recording_gate=True,no_word_awards=True,limits=['One cached local-browser visit and exact forthcoming recording; no promise all course audio is cached before download.']),indent=2)+'\n',encoding='utf8');print('Saved independent plan and real cached listening gate passed offline.')
if __name__=='__main__':main()
