"""Check stable Lithuanian artwork bindings, profile switches and offline availability."""
import hashlib,http.server,json,re,subprocess,threading
from functools import partial
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright
from check_teaching_pilot import frozen_source
ROOT=Path(__file__).resolve().parents[1]
APP=(ROOT/'index.html').read_text(encoding='utf8')
RELEASE=re.search(r"const APP_RELEASE='([^']+)'",APP).group(1)
BUILD=int(re.search(r'const APP_VERSION=(\d+)',APP).group(1))
OUT=ROOT/('output/lithuanian-learner-art-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
REGISTRY=(ROOT/'lithuanian-learner-art.js').read_text(encoding='utf8')
BINDINGS=dict(re.findall(r'''["']([^"']+)["']\s*:\s*["']([^"']+)["']''',REGISTRY.split('const bindings=Object.freeze({',1)[1].split('});',1)[0]))
IDENTITY=dict(re.findall(r'''["']([^"']+)["']\s*:\s*["']([^"']+)["']''',REGISTRY.split('const identityBindings=Object.freeze({',1)[1].split('});',1)[0])) if 'const identityBindings=Object.freeze({' in REGISTRY else {}
CUES=dict(re.findall(r'''["']([^"']+)["']\s*:\s*["']([^"']+)["']''',REGISTRY.split('const cueBindings=Object.freeze({',1)[1].split('});',1)[0])) if 'const cueBindings=Object.freeze({' in REGISTRY else {}
FAMILY=dict(re.findall(r'''["']([^"']+)["']\s*:\s*["']([^"']+)["']''',REGISTRY.split('const familyBindings=Object.freeze({',1)[1].split('});',1)[0])) if 'const familyBindings=Object.freeze({' in REGISTRY else {}
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass

def ready(page):
    page.wait_for_function('window.gintarasReady&&window.WordamiLithuanianArt')
    page.locator('#splash').wait_for(state='detached')

def assets():
    rows=[]
    meanings=set(BINDINGS.values())
    expected=set(re.findall(r'''["']:[ \t]*["']([^"']+)["']''',REGISTRY.split('const femaleAssets=Object.freeze({',1)[1].split('});',1)[0])) if 'const femaleAssets=Object.freeze({' in REGISTRY else {'lt-'+meaning+'-female-v1' for meaning in meanings}
    for path in sorted((ROOT/'docs/art-direction/lt-learner-records').glob('*.json')):
        r=json.loads(path.read_text(encoding='utf8'));file=ROOT/r['asset'];reference=r['references'][0]
        if r['id'] not in expected:continue # Generated drafts do not count as approved or integrated assets.
        assert r.get('review_status')=='approved',r['id']
        assert r.get('reviewed_sha256')==hashlib.sha256(file.read_bytes()).hexdigest(),r['id']
        assert subprocess.check_output(['git','show','HEAD:'+reference],cwd=ROOT)==(ROOT/reference).read_bytes()
        with Image.open(file) as im:
            im.load();assert im.size==(512,512) and im.mode=='RGBA'
            alpha=im.getchannel('A');assert alpha.getextrema()==(0,255)
            assert all(alpha.getpixel(p)==0 for p in [(0,0),(511,0),(0,511),(511,511)]),r['id']
        rows.append({'id':r['id'],'asset':r['asset'],'sha256':hashlib.sha256(file.read_bytes()).hexdigest()})
    assert {r['id'] for r in rows}==expected
    font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',12)
    for theme,color in [('light','#fff8ee'),('dark','#14264e')]:
        sheet=Image.new('RGB',(900,((len(rows)+2)//3)*175),color);draw=ImageDraw.Draw(sheet)
        for i,r in enumerate(rows):
            x=i%3*300;y=i//3*175
            with Image.open(ROOT/r['asset']) as im:
                for size,offset in [(112,16),(56,155)]:
                    cue=im.copy();cue.thumbnail((size,size));sheet.paste(cue,(x+offset,y+5),cue)
            draw.text((x+8,y+130),r['id'][3:].replace('-female-v1',''),font=font,fill='white' if theme=='dark' else 'black')
        sheet.save(OUT/f'review-{theme}.png')
    return rows

def identity_assets():
    rows=[]
    for meaning in sorted(set(IDENTITY.values())):
        r=json.loads((ROOT/f'docs/art-direction/lt-identity-records/{meaning}.json').read_text(encoding='utf8'));asset=ROOT/r['asset']
        assert r.get('review_status')=='approved' and r.get('reviewed_sha256')==hashlib.sha256(asset.read_bytes()).hexdigest(),meaning
        with Image.open(asset) as im:
            assert im.size==(512,512) and im.mode=='RGBA';alpha=im.getchannel('A');assert alpha.getextrema()==(0,255)
            assert all(alpha.getpixel(point)==0 for point in [(0,0),(511,0),(0,511),(511,511)])
        rows.append({'id':meaning,'asset':r['asset'],'sha256':r['reviewed_sha256']})
    return rows

def profile_checks(browser,url):
    context=browser.new_context(viewport={'width':390,'height':844},service_workers='block')
    page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(url+'?lang=lt',wait_until='domcontentloaded');ready(page)
    page.evaluate("S.sound=false;S.welcomed=true;S.toured=true;S.meAsked=1;S.signinAsked='art-test';S.seenVersion=APP_VERSION;document.querySelector('#welcome').hidden=true;")
    baseline=page.evaluate('JSON.stringify({items:S.items,lessons:S.lessons,convs:S.convs,replies:S.replies,checks:S.checks,placedTo:S.placedTo,epoch:S.epoch})')
    third=page.evaluate("ITEMS.filter(i=>/^(Jis|Ji|brolis|sesuo|vyras|moteris)\\b/.test(i.lt)&&!Object.hasOwn(WordamiLithuanianArt.familyBindings||{},i.id)).map(i=>[i.id,picFor(i.lt)])")
    states=[]
    for name,g,job in [('', 'm',''),('', 'f',''),('Ava','f','teacher'),('Alex','m','student'),('Ava','f','student'),('Alex','m','teacher')]:
        result=page.evaluate('''([name,g,job])=>{
          S.me={name,g,job,from:'ca'};personalise();
          const rows=Object.entries(WordamiLithuanianArt.bindings).map(([id,meaning])=>{const item=BYID[id];if(!item)throw Error('Missing item '+id);return {id,meaning,text:item.lt,picture:picFor(item.lt),audio:item.au||item.id};});
          return {g,name,job,rows,femaleAssets:WordamiLithuanianArt.femaleAssets||{},identityRows:Object.entries(WordamiLithuanianArt.identityBindings||{}).map(([id,meaning])=>({id,meaning,picture:picFor(BYID[id].lt)})),teacher:picFor(BYID['u20b-1:1'].lt),student:picFor(BYID['u20b-1:2'].lt),third:ITEMS.filter(i=>/^(Jis|Ji|brolis|sesuo|vyras|moteris)\\b/.test(i.lt)&&!Object.hasOwn(WordamiLithuanianArt.familyBindings||{},i.id)).map(i=>[i.id,picFor(i.lt)])};
        }''',[name,g,job])
        assert len(result['rows'])==len(BINDINGS)
        for row in result['rows']:
            expected='art-v2/'+(result['femaleAssets'].get(row['meaning'],'lt-'+row['meaning']+'-female-v1') if g=='f' else row['meaning'])
            assert row['picture']==expected,row
        assert len(result['identityRows'])==len(IDENTITY)
        assert all(row['picture']=='art-v2/'+row['meaning'] for row in result['identityRows'])
        assert result['third']==third
        assert result['teacher']=='art-v2/es-teacher-woman' if g=='f' else result['teacher']=='art-v2/i-am-a-teacher-v3'
        assert result['student']=='art-v2/a1x-studente' if g=='f' else result['student']=='art-v2/i-am-a-student'
        states.append(result)
    assert page.evaluate('JSON.stringify({items:S.items,lessons:S.lessons,convs:S.convs,replies:S.replies,checks:S.checks,placedTo:S.placedTo,epoch:S.epoch})')==baseline
    page.evaluate("S.me={g:'f',name:'Ava'};personalise();const p=document.createElement('main');p.id='lt-art-proof';p.style.cssText='position:relative;z-index:999999;background:#fff8ee;color:#14264e;padding:16px';p.innerHTML='<h1>Lithuanian learner pictures</h1>'+Object.keys(WordamiLithuanianArt.bindings).map(id=>{const i=BYID[id];return '<article style=\"margin:16px 0\">'+picHtml(i.lt,'big')+'<p>'+esc(i.lt)+'</p></article>'}).join('');document.body.prepend(p);")
    page.locator('#lt-art-proof img').evaluate_all('(imgs)=>Promise.all(imgs.map(i=>i.decode()))')
    page.locator('#lt-art-proof').screenshot(path=str(OUT/'lt-female-real-renderer.png'))
    # Reapplying artwork alone must not mutate content/audio/profile data.
    assert page.evaluate("()=>{const ids=Object.keys(WordamiLithuanianArt.bindings),snapshot=()=>JSON.stringify(ids.map(id=>{const i=BYID[id];return {id:i.id,lt:i.lt,en:i.en,au:i.au,ht:i.ht,alt:i.alt,hint:i.hint};})),before=snapshot();WordamiLithuanianArt.apply(BYID,'f',PERSONAL_PICTURES);return before===snapshot();}")
    assert not errors,errors
    context.close()
    return {'states':states,'unrelated_third_person_pictures_unchanged':True,'protected_progress_unchanged':True,'page_errors':errors}

def offline_checks(browser,url):
    context=browser.new_context(viewport={'width':390,'height':844})
    page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(url+'?lang=lt',wait_until='domcontentloaded');ready(page)
    page.evaluate('navigator.serviceWorker.ready');page.reload(wait_until='domcontentloaded');ready(page)
    page.wait_for_function('!!navigator.serviceWorker.controller')
    context.set_offline(True);page.reload(wait_until='domcontentloaded');ready(page)
    assert page.evaluate('!!window.WordamiPatternApplication&&WordamiPatternApplicationContent.units.length===3')
    page.evaluate("WordamiPatternApplication.openUnit('u60')")
    assert page.locator('#a1-practice').is_visible()
    page.get_by_role('button',name='Save & close',exact=True).click()
    assert page.evaluate('''()=>Promise.all(WordamiLithuanianArt.files().map(async file=>{const im=new Image();im.src=file;await im.decode();return (await fetch(file)).ok;})).then(r=>r.every(Boolean))''')
    for g in ['f','m','f']:
        result=page.evaluate("g=>{S.me={g};personalise();return picFor(BYID['u15b-1:4'].lt);}",g)
        assert ('female-v' in result)==(g=='f')
    assert page.evaluate("WordamiLithuanianArt.files().every(file=>offlineFiles().includes(absUrl(file))&&readyPlan().files.includes(absUrl(file)))")
    assert not errors,errors
    context.set_offline(False);context.close()
    return {'offline_assets_decoded':len(set(BINDINGS.values()))*2+len(set(IDENTITY.values()))+len(set(CUES.values()))+len(set(FAMILY.values()))*2,'offline_gender_switch':True,'pattern_scripts_loaded_and_opened_offline':True,'ready_and_full_download_coverage':True,'page_errors':errors}

def spanish_boundary(browser,url):
    context=browser.new_context(service_workers='block');page=context.new_page()
    page.goto(url+'?lang=es',wait_until='domcontentloaded');ready(page)
    # Loading the shared app must not apply Lithuanian replacements to Spanish.
    for g in ['m','f','m']:
        assert page.evaluate("g=>{S.me={g};personalise();return !Object.values(PERSONAL_PICTURES).some(x=>typeof x==='string'&&x.startsWith('art-v2/lt-'));}",g)
    context.close();return {'spanish_content_untouched':True}

def main():
    frozen_source();records=assets();neutral=identity_assets()
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)))
    threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/'
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch(channel='chrome',headless=True)
            checks={'profiles':profile_checks(browser,url),'offline':offline_checks(browser,url),'language_boundary':spanish_boundary(browser,url)}
            browser.close()
    finally:server.shutdown()
    result={'passed':True,'release':RELEASE,'build':BUILD,'assets':records,'identity_assets':neutral,'checks':checks,
        'scope':str(len(records))+' reviewed female meanings, '+str(len(set(IDENTITY.values())))+' actor-free identity cues and '+str(len(BINDINGS)+len(IDENTITY))+' stable IDs; remaining Lithuanian work remains open.',
        'limits':['Headless browser and visual QA do not establish native accuracy or learning gains.','The wider profile-bank, family, frequency and storybook repair queues are not approved by this test.']}
    (OUT/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps({'passed':True,'assets':len(records),'bound_ids':len(BINDINGS)+len(IDENTITY),'extra_cues':len(CUES),'profile_states':6,'offline_files':len(set(BINDINGS.values()))*2+len(set(IDENTITY.values()))+len(set(CUES.values()))+len(set(FAMILY.values()))*2}))
if __name__=='__main__':main()
