"""Final copy-only delta plus actual role, language-evening and mood-choice controls."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_dialogue_context import ROOT,Quiet,OUT,ready,FOUNDATIONS_SEED,SETUP

def main():
    before=(OUT/'index-before-choice-copy.html').read_bytes();after=(ROOT/'index.html').read_bytes()
    assert hashlib.sha256(before).hexdigest()=='8388f1af209d713966ed00433814172e444bc5c17b1a4c71f13eb0d14070404e'
    assert before.count(b'Choose your mood.')==1 and after==before.replace(b'Choose your mood.',b'Choose an option.'),'Final source must differ only by the reviewed literal'
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['index.html','sw.js','lithuanian-dialogue-context.js']};rows=[]
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();p.goto(f'http://127.0.0.1:{s.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
        for owner,id,count in [('cv2','cv2:11',2),('cv17','cv17:11',2),('cv16','cv16:1',3)]:
            p.evaluate(SETUP,dict(owner=owner,id=id));p.locator('[data-ch]').first.wait_for();assert p.locator('[data-ch]').count()==count
            assert p.locator('#turn .note').last.inner_text()=='Choose an option.'
            p.locator('#sheet').screenshot(path=str(OUT/(owner+'-final-choice-copy.png')));rows.append(dict(owner=owner,options=count,passed=True));p.evaluate('stopConv()')
        c.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes}
    (OUT/'final-copy-verification.json').write_text(json.dumps(dict(passed=True,parent_index_sha256=hashlib.sha256(before).hexdigest(),sources_sha256=hashes,only_literal_changed=True,cases=rows,limits=['This final hash check covers the copy-only delta; full integrity/flow evidence remains bound to the preserved parent hash.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows),only_literal_changed=True)))

if __name__=='__main__':main()
