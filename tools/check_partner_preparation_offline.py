"""New preparation module survives a cached shell reload without progress mutation."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_partner_preparation import ROOT,Quiet,RELEASE,OUT,ready
def main():
    files=['index.html','sw.js','lithuanian-partner-preparation.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context();p=c.new_page();p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000)
        p.evaluate("S.me={g:'f'};personalise();S.convs={cv10:{text:true}};save()")
        before=p.evaluate('JSON.stringify({items:S.items,replies:S.replies,convs:S.convs})');c.set_offline(True);p.reload();ready(p)
        assert p.evaluate("WordamiPartnerPreparation.records().length===312&&conversationGlossKnown('sveika',CONV_BY.cv10,'cv10:3')")
        assert p.evaluate('JSON.stringify({items:S.items,replies:S.replies,convs:S.convs})')==before
        assert p.evaluate("fetch('lithuanian-partner-preparation.js').then(r=>r.ok)")
        c.set_offline(False);c.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'offline-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,registry_entries=312,saved_profile_and_exposure_restored=True,limits=['Cached local browser; device cache eviction is outside this check.']),indent=2)+'\n',encoding='utf8');print('Offline module, female exposure and unchanged saved progress passed.')
if __name__=='__main__':main()

