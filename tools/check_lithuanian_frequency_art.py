"""Check four exact frequency bindings, original art preservation and profile/language scope."""
import hashlib,http.server,json,subprocess,threading
from functools import partial
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet
from check_reference_navigation import ready,protected
CASES=[('u28c-1:0','always',8),('u28c-1:2','sometimes',4),('u28c-1:3','rarely',1),('u28c-1:4','never',0)]
OUT=ROOT/'output/frequency-art-3.144'
def main():
    for card,meaning,count in CASES:
        r=json.loads((ROOT/f'docs/art-direction/lt-frequency-records/lt-frequency-{meaning}-v1.json').read_text(encoding='utf8'))
        assert r['review_status']=='approved' and r['marked_occasions']==count
        assert hashlib.sha256((ROOT/r['asset']).read_bytes()).hexdigest()==r['reviewed_sha256']
        with Image.open(ROOT/r['asset']) as im:assert im.size==(512,512) and im.mode=='RGBA' and im.getpixel((0,0))[3]==0
        old=f'pics/art-v2/{meaning}.webp'
        assert (ROOT/old).read_bytes()==subprocess.check_output(['git','show','HEAD:'+old],cwd=ROOT)
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        c=browser.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);baseline=protected(p)
        for g in ['m','f','m']:
            p.evaluate('g=>{S.me={g};personalise();}',g)
            for card,meaning,count in CASES:
                expected='art-v2/lt-frequency-'+meaning+'-v1'
                assert p.evaluate('id=>picFor(BYID[id].lt)',card)==expected
                assert p.evaluate('file=>WordamiLithuanianArt.files().includes(file)',f'pics/{expected}.webp')
            assert protected(p)==baseline
        assert not errors,errors
        p.goto(f'http://127.0.0.1:{server.server_port}/?lang=es');ready(p)
        assert p.evaluate("['siempre','a veces','rara vez','nunca'].every(text=>!picFor(text)?.includes('lt-frequency-'))")
        c.close();browser.close()
    finally:server.shutdown()
    OUT.mkdir(parents=True,exist_ok=True)
    result={'passed':True,'stable_bindings':4,'profile_switches':3,'original_art_unchanged':True,'spanish_not_rebound':True,'earned_progress_unchanged':True,'review_scope':'Assistant visual comparison of exact exports at 170/112/56 px in light/dark; numerical mark counts are schematic, not proficiency or frequency definitions. Offline decode is covered by the full Lithuanian art test.'}
    (OUT/'verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
