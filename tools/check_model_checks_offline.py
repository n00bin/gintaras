"""Verify the authored checks load before the app and recover receipts offline."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_model_situation_checks import ROOT,Quiet,RELEASE,ready,SETUP,submit
def main():
    files=['index.html','sw.js','model-situation-checks.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};out=ROOT/('output/model-checks-'+RELEASE);out.mkdir(parents=True,exist_ok=True)
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000)
        text=p.evaluate("async()=>{const r=await caches.match(new URL('model-situation-checks.js',location.href));return r?await r.text():null;}");assert text and hashlib.sha256(text.encode('utf8')).hexdigest()==hashes['model-situation-checks.js']
        c.set_offline(True);p.reload();ready(p);id='u105d-1:2';p.evaluate(SETUP,dict(id=id,type='mc_lt_en',question=0))
        before=p.evaluate('id=>JSON.stringify(S.items[id])',id)
        p.locator('#stage .opt[data-ok="1"]').click();submit(p)
        accepted=p.evaluate('({receipt:Q.queue[0].contextReceipt,correct:Q.correct,shownN:Q.shownN})')
        p.reload();ready(p);p.evaluate('resumePlace()')
        restored=p.evaluate('({receipt:Q.queue[0].contextReceipt,correct:Q.correct,shownN:Q.shownN})')
        assert accepted==restored,{'accepted':accepted,'restored':restored}
        assert before==p.evaluate('id=>JSON.stringify(S.items[id])',id),'Offline recovery changed the memory record'
        assert 'saved practice result' in p.locator('#stage').inner_text().lower()
        assert not errors,errors;p.locator('#sheet').screenshot(path=str(out/'offline-saved-result.png'));c.close();b.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};(out/'offline-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cached_script_hash_matches=True,offline_semantic_question=True,offline_receipt_and_spacing_counter_preserved=True,memory_unchanged=True,page_errors=errors),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True)))
if __name__=='__main__':main()
