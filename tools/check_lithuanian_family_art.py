"""Family target identity, learner choice, original content and offline coverage."""
import copy,hashlib,http.server,json,subprocess,threading,xml.etree.ElementTree as ET
from functools import partial
from PIL import Image
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
from check_teaching_pilot import frozen_source
OUT=ROOT/('output/family-art-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
IDS={'u4a-1:2':'sister','u4a-1:3':'brother','u4x2:0':'aunt','u4x2:1':'uncle','u4x2:2':'male-cousin','u4x2:3':'female-cousin'}
def main():
    frozen_source();ns='{http://www.w3.org/2000/svg}';records=[]
    for p in sorted((ROOT/'docs/art-direction/lt-family-records').glob('*-v2.json')):
        d=json.loads(p.read_text(encoding='utf8'));assert d['review_status']=='approved';file=ROOT/d['asset'];assert hashlib.sha256(file.read_bytes()).hexdigest()==d['reviewed_sha256']
        with Image.open(file) as im:assert im.size==(512,512) and im.mode=='RGBA' and im.getchannel('A').getextrema()==(0,255)
        ref=ROOT/d['references'][0];assert hashlib.sha256(ref.read_bytes()).hexdigest()==d['reference_sha256']
        original=ET.fromstring(ref.read_text(encoding='utf8'));derived=ET.fromstring((ROOT/d['native_source']).read_text(encoding='utf8'));assert not derived.findall('.//'+ns+'text');own=next(g for g in derived.findall(ns+'g') if g.get('data-self')=='1');del own.attrib['data-self']
        if d['gender']=='female':own.remove(own[0])
        old=next(g for g in original.findall(ns+'g') if g.get('transform')==own.get('transform'));own.append(copy.deepcopy(old.find(ns+'text')));assert ET.tostring(original)==ET.tostring(derived),'Relative or topology changed'
        # Published original pictures stay byte-identical, including Spanish shared uses.
        assert subprocess.check_output(['git','show','HEAD:'+d['references'][1]],cwd=ROOT)==(ROOT/d['references'][1]).read_bytes()
        records.append(d)
    assert len(records)==12
    hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['index.html','sw.js','lithuanian-learner-art.js']};checks=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True);c=browser.new_context(service_workers='allow',viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED)
        before=p.evaluate("JSON.stringify({items:S.items,lessons:S.lessons,convs:S.convs,replies:S.replies})")
        for g in ['m','f','m']:
            rows=p.evaluate("""g=>{S.me={g,name:'Ava',job:'teacher'};personalise();return Object.entries(WordamiLithuanianArt.familyBindings).map(([id,meaning])=>({id,meaning,picture:picFor(BYID[id].lt),lt:BYID[id].lt,en:BYID[id].en,audio:BYID[id].au||id}));}""",g)
            assert {x['id']:x['meaning'] for x in rows}==IDS
            for x in rows:assert x['picture']=='art-v2/lt-family-'+x['meaning']+'-'+('female' if g=='f' else 'male')+'-v2'
            assert p.evaluate("JSON.stringify({items:S.items,lessons:S.lessons,convs:S.convs,replies:S.replies})")==before
            assert p.evaluate("()=>Promise.all(Object.keys(WordamiLithuanianArt.familyBindings).map(async id=>{const im=new Image();im.src='pics/'+picFor(BYID[id].lt)+'.webp';await im.decode();return im.naturalWidth===512;})).then(x=>x.every(Boolean))")
            checks.append({'gender':g,'rows':rows,'progress_unchanged':True})
        p.evaluate("()=>navigator.serviceWorker.ready");p.reload();ready(p);p.wait_for_function('!!navigator.serviceWorker.controller')
        files=[d['asset'] for d in records]
        assert p.evaluate("async files=>{const cache=await caches.open('gintaras-pics-v1');return (await Promise.all(files.map(f=>cache.match(absUrl(f))))).every(Boolean);}",files),'Family files missing from actual service-worker install cache'
        assert p.evaluate("files=>files.every(f=>readyPlan().files.includes(absUrl(f))&&offlineFiles().includes(absUrl(f)))",files)
        c.set_offline(True);p.reload();ready(p)
        for g in ['f','m']:
            assert p.evaluate("""async g=>{S.me={g};personalise();return (await Promise.all(Object.keys(WordamiLithuanianArt.familyBindings).map(async id=>{const im=new Image();im.src='pics/'+picFor(BYID[id].lt)+'.webp';await im.decode();return im.naturalWidth===512;}))).every(Boolean);}""",g)
        assert not errors,errors;c.set_offline(False);c.close()
        c=browser.new_context(service_workers='block');p=c.new_page();p.goto(f'http://127.0.0.1:{server.server_port}/?lang=es');ready(p)
        for g in ['m','f']:assert p.evaluate("g=>{S.me={g};personalise();return !Object.values(PERSONAL_PICTURES).some(x=>String(x).includes('/lt-family-'));}",g)
        c.close();browser.close()
    finally:server.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in hashes}
    (OUT/'verification.json').write_text(json.dumps({'passed':True,'release':RELEASE,'sources_sha256':hashes,'assets':records,'profiles':checks,'offline_assets':12,'offline_gender_switch':True,'spanish_untouched':True,'limits':['Family topology is schematic; diagrams do not define the learner actual household.','The separate UI key explains yellow self versus framed relative without naming the answer.','Small thumbnails are supplementary; full lesson size is required for detailed interpretation.','Software/visual checks do not prove learner retention or native accuracy.']},ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps({'passed':True,'assets':12,'meanings':6,'offline_gender_switch':True}))
if __name__=='__main__':main()
