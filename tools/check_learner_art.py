"""Verify learner artwork, reconstructed story history and offline gender switches."""
import hashlib, http.server, json, re, subprocess, threading
from functools import partial
from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
from check_teaching_pilot import frozen_source

ROOT=Path(__file__).resolve().parents[1]
APP=(ROOT/'index.html').read_text(encoding='utf8')
RELEASE=re.search(r"const APP_RELEASE='([^']+)'",APP).group(1)
BUILD=re.search(r'const APP_VERSION=(\d+)',APP).group(1)
OUT=ROOT/('output/learner-art-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass

def ready(page):
    page.wait_for_function('window.gintarasReady&&window.WordamiLearnerArt')
    page.locator('#splash').wait_for(state='detached')

def setup(page):
    page.evaluate("S.sound=false;S.welcomed=true;S.toured=true;S.meAsked=1;S.signinAsked='art-test';S.seenVersion=APP_VERSION;document.querySelector('#welcome').hidden=true;")

def protected(page):
    return page.evaluate('JSON.stringify({items:S.items,lessons:S.lessons,convs:S.convs,checks:S.checks,placedTo:S.placedTo,epoch:S.epoch})')

def gallery(page):
    page.evaluate('''()=>{document.querySelector('#art-proof')?.remove();const main=document.createElement('main');main.id='art-proof';main.style.cssText='position:relative;z-index:999999;background:#fff8ee;padding:20px;color:#14264e';main.innerHTML='<h1>'+LANG.code+' learner artwork</h1>'+myFace(80)+'<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px">'+WordamiLearnerArt.files('lt').filter(f=>/female.*webp/.test(f)&&!f.includes('portrait')).map(f=>'<section style="min-width:0">'+lvPanel([f.split('/').pop().replace('.webp','').replace('-female-v1','')],f.split('/').pop())+'</section>').join('')+'</div>';document.body.prepend(main);main.querySelectorAll('img').forEach(i=>{i.style.maxWidth='100%';i.style.height='auto';});}''')
    page.locator('#art-proof img').evaluate_all('(images)=>Promise.all(images.map(i=>i.decode()))')

def profile_checks(browser,url,language):
    context=browser.new_context(viewport={'width':390,'height':844},service_workers='block')
    page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(url+'?lang='+language,wait_until='domcontentloaded');ready(page);setup(page)
    before=protected(page);states=[]
    for name,g in [('',None),('','f'),('','m'),('Ava','f'),('Alex','m'),('Ava','f'),('Alex','m')]:
        state=page.evaluate('''([name,g])=>{S.me={name,g};S.look=null;personalise();const out=document.createElement('div');out.innerHTML=myFace(64);return {name,g,src:out.querySelector('img').getAttribute('src'),scenes:WordamiLearnerArt.files('lt').filter(f=>!f.includes('female')&&!f.includes('portrait')).map(f=>lvPic(f.split('/').pop().replace('.webp',''))),offline:offlineFiles(),ready:readyPlan().files};}''',[name,g])
        assert state['src'].endswith('portrait-learner-female-v1.webp' if g=='f' else 'portrait-learner.webp')
        assert all(('-female-v1.webp' in scene)==(g=='f') for scene in state['scenes'])
        for file in page.evaluate('WordamiLearnerArt.files(LANG.code)'):
            assert any(f.endswith('/'+file) for f in state['offline']),file
            assert any(f.endswith('/'+file) for f in state['ready']),file
        states.append({'name':name,'gender':g,'portrait':state['src']})
    for g in ['m','f']:
        assert page.evaluate('''g=>{S.me={g};S.look=artCode(1,1);const before=S.look;const html=myFace(64);personalise();return S.look===before&&html===faceHtml(before,null,64);}''',g)
    assert protected(page)==before
    page.evaluate("S.look=null;S.me={g:'f',name:'Ava'};personalise()")
    gallery(page);page.locator('#art-proof').screenshot(path=str(OUT/f'{language}-female-mobile.png'))
    assert not errors,errors
    context.close()
    return {'language':language,'profile_states':states,'custom_avatar_preserved':True,'progress_unchanged':True,'page_errors':errors}

def resume_checks(browser,url):
    context=browser.new_context(viewport={'width':390,'height':844},service_workers='block')
    page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(url+'?lang=lt',wait_until='domcontentloaded');ready(page);setup(page)
    results=[]
    for g in ['m','f']:
        for branch in [0,1]:
            for checkpoint in ['cafe2-two-cups','cafe2-phone-rings','cafe2-hurry']:
                result=page.evaluate('''({g,branch,checkpoint})=>{
                  stopConv();S.me={g,name:g==='f'?'Ava':'Alex'};S.look=null;personalise();stepUnlocked=()=>true;
                  const c=CONV_BY.cv1,lines=c.lines.flatMap(l=>l.kind==='c'?[l.opts[branch%l.opts.length].line,...l.opts[branch%l.opts.length].then]:[l]);
                  const i=lines.findIndex(l=>l.pics?.includes(checkpoint))+1;if(i<1)throw Error(checkpoint);
                  const K=cvKeys(c),res={id:c.id,mode:'text',i,lines:lines.map(l=>K.r.get(l)),mistakes:2,turns:4,heard:0,peeks:1,played:[],startedAt:Date.now()};
                  startConv('cv1','text',null,res);stopConv();
                  const expected=[...c.live.pics,...lines.slice(0,i).flatMap(l=>l.kind==='a'?(l.opts[l.ok].pics||[l.opts[l.ok].pic]):l.kind==='t'?(l.pics||[]):c.live.beats[l.id]?.[0]||[])].map(n=>'pics/art-v2/'+WordamiLearnerArt.scene(n,g)+'.webp');
                  const actual=[...document.querySelectorAll('#msgs .lv-pics img')].map(im=>im.getAttribute('src'));
                  const saved=cvSaved();return {g,branch,checkpoint,expected,actual,savedI:saved.i,savedLines:saved.lines,expectedLines:res.lines,mistakes:saved.mistakes,turns:saved.turns,peeks:saved.peeks};
                }''',{'g':g,'branch':branch,'checkpoint':checkpoint})
                assert result['actual']==result['expected'],result
                assert result['savedI']>0 and result['savedLines']==result['expectedLines']
                assert (result['mistakes'],result['turns'],result['peeks'])==(2,4,1)
                results.append(result)
        page.locator('#msgs img').evaluate_all('(imgs)=>Promise.all(imgs.map(i=>i.decode()))')
        page.locator('#msgs .lv-panel').last.scroll_into_view_if_needed()
        page.screenshot(path=str(OUT/f'lt-{g}-resumed-story.png'))
    # Actual reload uses the same saved conversation keys, then redraws with a changed profile.
    page.reload(wait_until='domcontentloaded');ready(page);setup(page)
    page.evaluate("stepUnlocked=()=>true;S.me={g:'f',name:'Ava'};personalise();startConv('cv1','text',null,cvSaved());stopConv();")
    assert page.locator('#msgs img[src*="cafe2-"]:not([src*="female-v1"])').count()==0
    assert page.locator('#msgs img[src*="female-v1"]').count()>0
    assert not errors,errors
    context.close()
    return {'branches_and_checkpoints':results,'actual_reload_restored_panels':True,'page_errors':errors}

def offline_checks(browser,url,language):
    context=browser.new_context(viewport={'width':390,'height':844})
    page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(url+'?lang='+language,wait_until='domcontentloaded');ready(page)
    page.evaluate('navigator.serviceWorker.ready');page.reload(wait_until='domcontentloaded');ready(page)
    page.wait_for_function('!!navigator.serviceWorker.controller')
    context.set_offline(True);page.reload(wait_until='domcontentloaded');ready(page);setup(page)
    files=page.evaluate('WordamiLearnerArt.files(LANG.code)')
    assert page.evaluate('(files)=>Promise.all(files.map(async f=>{const r=await fetch(f);if(!r.ok)return false;const im=new Image();im.src=f;await im.decode();return true})).then(v=>v.every(Boolean))',files)
    for g in ['f','m','f']:
        page.evaluate('(g)=>{S.me={g};S.look=null;personalise();}',g)
        assert ('female-v1' in page.evaluate('myFace(64)'))==(g=='f')
    assert not errors,errors
    context.set_offline(False);context.close()
    return {'language':language,'offline_reload_all_learner_assets_decoded':True,'gender_switch_offline':True,'page_errors':errors}

def asset_checks():
    records=[]
    for file in sorted((ROOT/'docs/art-direction/learner-records').glob('*.json')):
        r=json.loads(file.read_text(encoding='utf8'))
        reference=r['references'][0]
        assert subprocess.check_output(['git','show','HEAD:'+reference],cwd=ROOT)==(ROOT/reference).read_bytes(),reference
        with Image.open(ROOT/r['asset']) as im:
            im.load();assert im.size==(512,512) and im.mode=='RGBA' and im.getchannel('A').getextrema()==(0,255)
        records.append({'id':r['id'],'asset':r['asset'],'sha256':hashlib.sha256((ROOT/r['asset']).read_bytes()).hexdigest()})
    assert len(records)==13
    # Review sheets at actual cue sizes on light/dark surfaces; source artwork is untouched.
    for background in ['#fff8ee','#14264e']:
        sheet=Image.new('RGB',(780,((len(records)+2)//3)*196),background);draw=ImageDraw.Draw(sheet)
        for i,r in enumerate(records):
            x=(i%3)*260;y=(i//3)*196
            with Image.open(ROOT/r['asset']) as im:
                for size,offset in [(112,0),(56,130)]:
                    preview=im.copy();preview.thumbnail((size,size));sheet.paste(preview,(x+offset,y+16),preview)
            draw.text((x+4,y+142),r['id'].replace('cafe2-','').replace('-female-v1',''),fill='white' if background=='#14264e' else 'black')
        sheet.save(OUT/('review-dark.png' if background=='#14264e' else 'review-light.png'))
    return records

def main():
    frozen_source();assets=asset_checks()
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)))
    threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/'
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch(channel='chrome',headless=True)
            checks={'profiles':[profile_checks(browser,url,language) for language in ['lt','es']],
                'resume':resume_checks(browser,url),'offline':[offline_checks(browser,url,language) for language in ['lt','es']]}
            browser.close()
    finally:server.shutdown()
    result={'passed':True,'build':RELEASE+' / '+BUILD,'assets':assets,'checks':checks,
        'limits':['Headless mobile viewport; no real phone or human learning claim.','History checks use valid synthetic saved branches/checkpoints; course gate bypass is isolated to test contexts.','Only learner portrait and Lithuanian cafe panels are repaired; remaining image-audit findings stay open.']}
    (OUT/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps({'passed':True,'assets':len(assets),'profile_languages':2,'resume_cases':len(checks['resume']['branches_and_checkpoints']),'offline_languages':2}))
if __name__=='__main__':main()
