"""Quick picture/profile bindings, mixed-card reset and offline pending help/draft recovery."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_quick_picture_context import ROOT,Quiet,RELEASE,OUT,ready,FOUNDATIONS_SEED,SETUP
def main():
    files=['index.html','sw.js','lithuanian-dialogue-context.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};rows=[]
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context();p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000);p.evaluate(FOUNDATIONS_SEED)
        census=p.evaluate("()=>{const cards=Object.values(replyCards()),supported=cards.filter(k=>qcPictureCue(k));return{total:cards.length,supported:supported.length,chapters:[...new Set(supported.map(k=>k.c.id))],noPartnerRoles:supported.filter(k=>!k.they).map(k=>k.id)};}")
        assert not census['noPartnerRoles'],census
        for g in ['m','f','m']:
            p.evaluate(SETUP,dict(id='cv3:10o0',g=g));p.locator('#cin').wait_for();src=p.locator('.qc-role-visual image').get_attribute('href');assert src==p.evaluate("WordamiDialogueCues.image('dialogue:allergy',S.me.g).file"),src
            assert p.evaluate("S.me.g") ==g;rows.append(dict(case='current-gender-role-render',g=g,src=src,passed=True))
        p.evaluate(SETUP,dict(id='cv3:3o1',g='f'));p.locator('#cin').wait_for();p.locator('[data-prompt]').click();p.locator('#cin').fill('Saved water draft')
        before=p.evaluate('JSON.stringify({items:S.items,replies:S.replies})');c.set_offline(True);p.reload();ready(p);p.locator('#cin').wait_for()
        assert p.locator('#cin').input_value()=='Saved water draft' and p.locator('[data-pen]').is_visible()
        assert p.locator('.qc-role-visual').get_attribute('aria-label')=='Sparkling water'
        assert p.evaluate('JSON.stringify({items:S.items,replies:S.replies})')==before
        assert p.evaluate("()=>Promise.all(WordamiDialogueCues.files().map(async f=>{const i=new Image();i.src=f;await i.decode();return(await fetch(f)).ok;})).then(r=>r.every(Boolean))")
        p.screenshot(path=str(OUT/'offline-female-sparkling-draft.png'));rows.append(dict(case='offline-selected-role-help-draft-without-awards',passed=True));c.set_offline(False)
        p.evaluate("()=>{CV.timers.forEach(clearTimeout);const k=Object.values(replyCards()).find(k=>k.they&&!qcPictureCue(k));S.replies[k.id]={...S.replies[CV.card.id]};CV.queue=[k];CV.i=0;CV.base=1;qcNext();}");p.locator('#cin').wait_for();p.wait_for_function("!document.querySelector('#typing')");assert p.evaluate("!CV.pictureCue&&!document.querySelector('#stage .chat').classList.contains('qc-context')");rows.append(dict(case='mixed-round-removes-picture-layout-for-unsupported-card',passed=True));c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=es');ready(p);assert p.evaluate('Object.values(replyCards()).every(k=>qcPictureCue(k)===null)');rows.append(dict(case='spanish-cue-isolation',passed=True));c.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'recovery-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,census=census,limits=['Coverage counts existing authored visual support; they do not approve all505cards or supply missing scenes.','Offline browser/profile fixtures do not establish human retention or full device behavior.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows),census=census)))
if __name__=='__main__':main()
