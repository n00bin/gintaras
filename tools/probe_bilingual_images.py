"""Record real personalization/rendering evidence without approving artwork."""
import http.server,json,threading
from functools import partial
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output/bilingual-image-audit'
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
def main():
    inventory=json.loads((OUT/'inventory.json').read_text(encoding='utf8'))
    image_checks=[]
    for a in inventory['assets']:
        if not a['exists']:continue
        with Image.open(ROOT/a['file']) as im:
            im.load();image_checks.append({'file':a['file'],'size':im.size,'mode':im.mode,'alpha_extrema':im.getchannel('A').getextrema() if 'A' in im.getbands() else None})
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    errors=[];states=[]
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch(channel='chrome',headless=True)
            for lang in ['lt','es']:
                context=browser.new_context(viewport={'width':390,'height':844},service_workers='block')
                page=context.new_page();page.on('pageerror',lambda e:errors.append(str(e)))
                page.goto(f'http://127.0.0.1:{server.server_port}/?preview=1&lang={lang}')
                page.wait_for_function('window.gintarasReady');page.locator('#splash').wait_for(state='detached')
                for gender in ['m','f','m']:
                    state=page.evaluate('''g=>{
                      S.sound=false;S.me={name:g==='f'?'Ava':'Alex',g,from:'ca',job:'teacher'};persSig=null;personalise();
                      const own=persLines().filter(([x,role])=>role==='me').map(([x])=>({id:x.id,source:x.lt0,text:x.lt,en:x.en,picture:picFor(x.lt)}));
                      return {gender:g,portrait:myFace(64),voice:myVoice(),own,
                        scenes:CONVS.filter(c=>c.live).map(c=>({id:c.id,scene:c.scene,live:c.live})),
                        brother:ITEMS.filter(i=>/^(Mi hermano es alto|Mi hermana es alta|Aš esu mokytojas)/.test(i.lt0||i.lt)).map(i=>({text:i.lt,picture:picFor(i.lt)})),
                        offline:offlineFiles().filter(f=>/pics\//.test(f))};
                    }''',gender)
                    state['lang']=lang;states.append(state)
                    page.evaluate('''state=>{
                      document.querySelector('#audit-proof')?.remove();
                      const proof=document.createElement('main');proof.id='audit-proof';proof.style.cssText='position:relative;z-index:999999;max-width:390px;padding:20px;background:#fff;color:#14264e';
                      proof.innerHTML='<h1>'+state.lang.toUpperCase()+' · '+state.gender+'</h1><p>Current learner portrait</p>'+state.portrait+
                        state.own.filter(x=>x.picture?.startsWith('art')).slice(0,24).map(x=>'<article style="display:flex;align-items:center;gap:12px;margin:16px 0"><img style="width:90px;height:90px;object-fit:contain" src="'+picFile(x.picture)+'"><div>'+esc(x.text)+'<br>'+esc(x.en)+'</div></article>').join('');
                      document.body.prepend(proof);
                    }''',state)
                    page.locator('#audit-proof img').evaluate_all('(imgs)=>Promise.all(imgs.map(i=>i.decode().catch(()=>{})))')
                    if len([s for s in states if s['lang']==lang and s['gender']==gender])==1:
                        page.locator('#audit-proof').screenshot(path=str(OUT/f'{lang}-{gender}-personalization.png'))
                context.close()
            browser.close()
    finally:server.shutdown()
    (OUT/'runtime.json').write_text(json.dumps({'states':states,'page_errors':errors,'image_checks':image_checks},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    # Supplementary assets and every selectable avatar, omitted by the earlier contact sheets.
    baseline=json.loads((ROOT/'output/image-semantic-audit/inventory.json').read_text(encoding='utf8'))
    seen={a['file'] for a in baseline['assets']+baseline['portraits']}
    extras=[a for a in inventory['assets'] if a['file'] not in seen]
    font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',14)
    for start in range(0,len(extras),30):
        canvas=Image.new('RGB',(1500,1250),'#eef2ef');draw=ImageDraw.Draw(canvas)
        for pos,a in enumerate(extras[start:start+30]):
            x=pos%6*250;y=pos//6*250
            draw.rounded_rectangle((x+4,y+4,x+246,y+246),10,fill='white')
            if a['exists']:
                with Image.open(ROOT/a['file']) as im:
                    im=im.convert('RGBA');im.thumbnail((190,185));canvas.paste(im,(x+30,y+8),im)
            draw.text((x+8,y+198),a['file'].split('/')[-1],fill='#14264e',font=font)
            draw.text((x+8,y+218),a['uses'][0]['type'],fill='#14264e',font=font)
        canvas.save(OUT/f'extras-{start//30+1:02}.jpg',quality=93)
    print(json.dumps({'decoded':len(image_checks),'states':len(states),'page_errors':errors,'supplementary_assets':len(extras)},indent=2))
if __name__=='__main__':main()
