"""Final mobile response feedback, focus and save-error visibility."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_implied_meaning import prepare,CURRENT
def main():
    files=['index.html','implied-meaning.js','implied-meaning-content.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};out=ROOT/('output/implied-meaning-'+RELEASE);out.mkdir(parents=True,exist_ok=True);rows=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True)
        for width,height,mode in [(320,568,'correct'),(390,844,'correct'),(320,568,'wrong'),(390,844,'quota')]:
            c=b.new_context(service_workers='block',viewport={'width':width,'height':height});c.add_init_script('const NativeAudio=Audio;window.Audio=function(...a){const p=new NativeAudio(...a);p.playbackRate=4;return p;};window.Audio.prototype=NativeAudio.prototype;');p=c.new_page();prepare(p,f'http://127.0.0.1:{server.server_port}/?lang=lt');d=p.locator('#a1-practice');d.get_by_role('button',name='Try changing situations',exact=True).click();cur=p.evaluate(CURRENT)
            if cur['t']['mode']=='listening':d.get_by_role('button',name='Play the message',exact=True).click();p.wait_for_function("[...document.querySelectorAll('.implied-options button')].every(b=>!b.disabled)")
            before_results=p.evaluate(CURRENT)['v']['results']
            if mode=='quota':p.evaluate("()=>{const set=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k==='wordami.implied-meaning.v1.lt')throw new DOMException('quota','QuotaExceededError');return set.call(this,k,v);};}")
            label=cur['label'] if mode!='wrong' else next(x for x in d.locator('.implied-options button').all_text_contents() if x!=cur['label']);d.get_by_role('button',name=label,exact=True).click()
            p.wait_for_function('()=>{const n=document.getElementById("implied-feedback"),r=n.getBoundingClientRect();return !!n.textContent&&r.top>=0&&r.bottom<=innerHeight;}')
            if mode=='correct':
                advance=d.get_by_role('button',name='Continue',exact=True);assert advance.evaluate('(n)=>document.activeElement===n&&n.getAttribute("aria-describedby")==="implied-feedback"');rect=advance.bounding_box();assert rect['y']>=0 and rect['y']+rect['height']<=height
            else:assert d.get_by_role('button',name='Continue',exact=True).count()==0
            if mode=='quota':assert 'could not be saved' in d.locator('#implied-feedback').inner_text() and p.evaluate(CURRENT)['v']['results']==before_results
            d.screenshot(path=str(out/f'feedback-{width}x{height}-{mode}.png'));rows.append(dict(width=width,height=height,mode=mode,passed=True));c.close()
        b.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes};(out/'layout-verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()
