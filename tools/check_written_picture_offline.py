"""Offline shell/module and all20 reused written-cue files, with a restored draft/help."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_written_picture_cues import ROOT,Quiet,RELEASE,OUT,ready,INSTALL

def main():
    files=['index.html','sw.js','written-picture-cues.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(viewport={'width':390,'height':844});p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000)
        scope=json.loads((ROOT/'output/written-picture-art-review/scope.json').read_text(encoding='utf8'));assets=[a[g] for a in scope['assets'] for g in ['male','female']];assert len(assets)==20
        p.evaluate("S.me={g:'f'};personalise()");p.evaluate(INSTALL,dict(id='u15a-2:0',type='type'));p.locator('[data-write-meaning]').click();p.locator('#ans').fill('Saved offline food draft')
        c.set_offline(True);p.reload();ready(p);p.evaluate('resumePlace()');assert p.locator('#ans').input_value()=='Saved offline food draft' and p.locator('[data-write-meaning-text]').is_visible()
        assert p.evaluate("assets=>Promise.all(assets.map(async f=>{const im=new Image();im.src=f;await im.decode();return (await fetch(f)).ok&&readyPlan().files.includes(absUrl(f))&&offlineFiles().includes(absUrl(f));})).then(a=>a.every(Boolean))",assets)
        p.screenshot(path=str(OUT/'offline-female-draft.png'));c.set_offline(False);c.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'offline-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,offline_files=20,draft_and_assistance_restored=True,limits=['Headless cached browser/local storage; device eviction or native mobile keyboard behavior is not assessed.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,offline_files=20)))

if __name__=='__main__':main()
