"""Exercise the real bilingual teaching flow and its progress-isolation boundary."""
import http.server,json,re,subprocess,threading,sys
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output/teaching-pilot-v3';OUT.mkdir(parents=True,exist_ok=True)
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
def frozen_source():
    before=subprocess.check_output(['git','show','HEAD:index.html'],cwd=ROOT).decode('utf8')
    after=(ROOT/'index.html').read_text(encoding='utf8')
    # Frozen scheduler/session builder and CEFR/course sources must not change.
    start='function buildSession(';end='function startLesson('
    frozen=lambda text:re.sub(r'const bossItems=u=>unitItems\(u\)\.filter\(.*?;', '/* passage assessment sampling reviewed separately */',re.sub(r'function makePool\(\)\{.*?return MAKE_POOL=out;\}', '/* contextual MAKE pool reviewed separately */',text[text.index(start):text.index(end)],flags=re.S))
    assert frozen(before)==frozen(after)
    # Course access migration and honest speaking deferral have dedicated regressions in check_reference_navigation.py.
    for filename in ['lang/lt.js','lang/es.js','learning-design.js','activity-core.js']:
        assert subprocess.check_output(['git','show','HEAD:'+filename],cwd=ROOT).decode('utf8').replace('\r\n','\n')==(ROOT/filename).read_text(encoding='utf8'),filename
def phase(page,name):page.wait_for_function('(name)=>document.querySelector("#a1-practice").dataset.tpPhase===name',arg=name)
def play(page,selector='[data-tp-play]'):
    button=page.locator(selector);button.click();button.wait_for(state='visible');page.wait_for_function('(selector)=>!document.querySelector(selector).disabled',arg=selector)
def saved(page):return page.evaluate('JSON.parse(localStorage.getItem("wordami.teaching-pilot.v1."+LANG.code)).visits.at(-1)')
def expected(page,offset):return page.evaluate('(offset)=>{const v=JSON.parse(localStorage.getItem("wordami.teaching-pilot.v1."+LANG.code)).visits.at(-1);const t=WordamiTeachingPilotContent.times[(v.variant+offset)%3];return {id:t.id,text:BYID[WordamiTeachingPilotContent.cards[t.id]].lt};}',offset)
def current_trial(page,name):
    r=saved(page)['results'][name]
    return r['plan'][r.get('cursor',0)]

def transfer_text(page):return page.evaluate('(kind)=>BYID[WordamiTeachingPilotContent.cards[kind]].lt',current_trial(page,'transfer')['kind'])

def finish_listening(page,wrong_first=False):
    for i in range(3):
        assert page.locator('[data-tp-answer]').first.is_disabled()
        play(page);kind=current_trial(page,'listen')['kind']
        if wrong_first and i==0:
            page.locator(f'[data-tp-answer]:not([data-tp-answer={kind}])').first.click()
            visible_feedback(page)
        page.locator(f'[data-tp-answer={kind}]').click()
    advance(page);phase(page,'read')

def finish_reading(page):
    for i in range(2):
        person=current_trial(page,'read')['person']
        page.locator(f'[data-tp-person="{person}"]').click()
    advance(page)

def visible_feedback(page):
    out=page.locator('[data-tp-feedback]');assert out.is_visible()
    box=out.bounding_box();assert box['y']>=0 and box['y']+box['height']<=page.viewport_size['height'],box

def finish_transfer(page,wrong_first=False):
    for i in range(3):
        assert page.locator('.tp-departure').count()==0
        assert page.locator('[data-tp-answer=reply]').is_disabled()
        assert page.locator('.tp-scene img').count()==2
        play(page)
        if wrong_first and i==0:
            incorrect='Labas' if page.evaluate('LANG.code')=='lt' else 'Hola'
            if current_trial(page,'transfer')['kind']!='bye':incorrect=farewell(page)
            page.locator('#a1-practice input').fill(incorrect);page.locator('[data-tp-answer=reply]').click()
            visible_feedback(page)
        page.locator('#a1-practice input').fill(transfer_text(page));page.locator('[data-tp-answer=reply]').click()
    advance(page);phase(page,'summary')
def farewell(page):return page.evaluate('BYID[WordamiTeachingPilotContent.cards.bye].lt')
def finish_conversation(page):
    phase(page,'interact');assert saved(page)['results']['interact']['turn']==1
    assert page.locator('[data-tp-answer=reply]').is_disabled()
    play(page);page.locator('#a1-practice input').fill(farewell(page));page.locator('[data-tp-answer=reply]').click();advance(page);phase(page,'speak')
def advance(page):page.locator('[data-tp-next]').click()
def protections(page):return page.evaluate('JSON.stringify({items:S.items,lessons:S.lessons,convs:S.convs,checks:S.checks,placedTo:S.placedTo,epoch:S.epoch,me:S.me,look:S.look,voice:S.voice,activities:WordamiActivities.summary(),path:PATH,goals:WordamiLearningDesign.units})')
def launch_page(browser,url,lang,gender='f'):
    context=browser.new_context(viewport={'width':390,'height':844},permissions=['microphone'],service_workers='block')
    # Use real audio, accelerated to keep the media checks short.
    context.add_init_script('''const AudioBase=window.Audio;window.testAudio=[];window.Audio=function(...args){const a=new AudioBase(...args);a.playbackRate=3;window.testAudio.push(args[0]);return a;};window.Audio.prototype=AudioBase.prototype;window.testStreams=[];const gum=navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices);navigator.mediaDevices.getUserMedia=async spec=>{const stream=await gum(spec);window.testStreams.push(stream);return stream;};''')
    page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(url+f'?lang={lang}')
    page.wait_for_function('window.gintarasReady&&window.WordamiTeachingPilot')
    page.locator('#splash').wait_for(state='detached')
    page.evaluate('''g=>{S.sound=false;S.welcomed=true;S.toured=true;S.meAsked=1;S.signinAsked='test';S.seenVersion=APP_VERSION;S.me={name:g==='f'?'Ava':'Alex',g,from:'ca'};personalise();document.querySelector('#welcome').hidden=true;}''',gender)
    # Rendering the optional entry must not grant course access/completion.
    if page.locator('#unit-u1').get_attribute('class').find('locked')>=0:
        assert page.locator('#unit-u1 .tp-entry').count()==0
    else:assert page.locator('#unit-u1 .tp-entry').count()==1
    return context,page,errors
def complete_visit(page,lang):
    baseline=protections(page)
    if page.locator('#unit-u1 .tp-entry button').count():page.locator('#unit-u1 .tp-entry button').click()
    else:page.evaluate('WordamiTeachingPilot.open()')
    page.get_by_role('button',name='Start learning',exact=True).click();phase(page,'observe')
    assert page.locator('[data-tp-observe-next]').is_disabled()
    for kind in ['hello','morning','day','evening','bye']:play(page,f'[data-tp-model={kind}]')
    page.locator('#a1-practice').screenshot(path=str(OUT/f'{lang}-models-mobile.png'))
    page.locator('[data-tp-observe-next]').click();phase(page,'listen')
    finish_listening(page,wrong_first=True)
    # Saving & closing must resume at the same task; an unfinished response stays unfinished.
    page.get_by_role('button',name='Save & close',exact=True).click()
    page.evaluate('WordamiTeachingPilot.open()');page.get_by_role('button',name='Continue my visit',exact=True).click();phase(page,'read')
    finish_reading(page);phase(page,'build')
    target=expected(page,2)
    for word in target['text'].split():page.get_by_role('button',name=word,exact=True).click()
    page.locator('[data-tp-answer=build]').click();advance(page);phase(page,'interact')
    assert page.locator('[data-tp-answer=reply]').is_disabled()
    assert page.get_by_role('button',name='Need help?',exact=True).count()==1
    page.get_by_role('button',name='Need help?',exact=True).click()
    assert page.locator('.tp-help .tp-picture-cue img').count()==1
    assert page.locator('.tp-help').inner_text()==''
    play(page);page.locator('#a1-practice input').fill('Labas' if lang=='lt' else 'Hola');page.locator('[data-tp-answer=reply]').click();finish_conversation(page)
    assert page.locator('[data-tp-compare]').is_disabled()
    page.locator('[data-tp-record]').click();page.get_by_role('button',name='Stop recording',exact=True).wait_for()
    page.wait_for_timeout(700);page.get_by_role('button',name='Stop recording',exact=True).click()
    page.get_by_role('button',name='Play my recording',exact=True).wait_for();page.get_by_role('button',name='Play my recording',exact=True).click()
    page.wait_for_function('!document.querySelector("#a1-practice button").disabled')
    play(page);page.wait_for_function('!document.querySelector("[data-tp-compare]").disabled')
    page.locator('[data-tp-compare]').click();advance(page);phase(page,'transfer')
    finish_transfer(page)
    visit=saved(page)
    assert visit['results']['listen']['tries']==4 and not visit['results']['listen']['independent']
    assert visit['results']['listen']['samples']==3 and visit['results']['read']['samples']==2 and visit['results']['transfer']['samples']==3
    assert visit['results']['interact']['hint']==1 and not visit['results']['interact']['independent']
    assert len(visit['results']['interact']['turnResults'])==2
    assert visit['results']['transfer']['independent']
    assert visit['results']['speak']['method']=='self-comparison' and not visit['results']['speak']['independent']
    assert visit['revisitAt']-visit['completedAt']==86400000
    assert page.get_by_role('button',name='Try the later recall check',exact=True).count()==0
    assert protections(page)==baseline,'Pilot changed protected progress'
    assert page.evaluate('testStreams.every(s=>s.getTracks().every(t=>t.readyState==="ended"))')
    assert page.evaluate('document.querySelector("#a1-practice").scrollWidth<=document.querySelector("#a1-practice").clientWidth')
    page.locator('#a1-practice').screenshot(path=str(OUT/f'{lang}-summary-mobile.png'))
    # A changed visit must use a different target order and must not inherit assistance.
    page.get_by_role('button',name='Practise with changed scenes',exact=True).click()
    assert saved(page)['variant']!=(visit['variant'])
    assert not saved(page)['results'].get('observe',{}).get('models')
    page.get_by_role('button',name='Save & close',exact=True).click()
    # Simulate the passage of a day; the app must offer a check without teaching first.
    page.evaluate('''()=>{const k='wordami.teaching-pilot.v1.'+LANG.code,d=JSON.parse(localStorage.getItem(k));d.visits.pop();d.visits.at(-1).revisitAt=Date.now()-1;localStorage.setItem(k,JSON.stringify(d));}''')
    page.reload();page.wait_for_function('window.WordamiTeachingPilot');page.locator('#splash').wait_for(state='detached')
    page.evaluate('WordamiTeachingPilot.open()')
    page.get_by_role('button',name='Try a later recall check',exact=True).click();phase(page,'listen')
    assert saved(page)['mode']=='revisit'
    finish_listening(page);finish_reading(page);phase(page,'transfer');finish_transfer(page)
    assert set(saved(page)['results'])=={'listen','read','transfer'}
    return visit
def recovery_checks(browser,url,lang):
    context,page,errors=launch_page(browser,url,lang,'m')
    # A rejected audio request cannot count as a model or unlock the first exercise.
    page.evaluate('WordamiTeachingPilot.open()');page.get_by_role('button',name='Start learning',exact=True).click()
    page.route('**/audio/**',lambda route:route.abort())
    play(page,'[data-tp-model=hello]')
    assert page.locator('[data-tp-observe-next]').is_disabled()
    assert 'Audio could not play' in page.locator('#a1-practice [role=status]').inner_text()
    assert 'hello' not in saved(page)['results'].get('observe',{}).get('models',[])
    page.unroute('**/audio/**')
    page.get_by_role('button',name='Save & close',exact=True).click()
    # Resume at speaking with a denied microphone; an alternative route remains usable.
    page.evaluate('''()=>{const k='wordami.teaching-pilot.v1.'+LANG.code,d=JSON.parse(localStorage.getItem(k));d.visits.at(-1).step=5;localStorage.setItem(k,JSON.stringify(d));navigator.mediaDevices.getUserMedia=async()=>{throw new DOMException('Denied','NotAllowedError');};}''')
    page.reload();page.wait_for_function('window.WordamiTeachingPilot');page.locator('#splash').wait_for(state='detached')
    page.evaluate('navigator.mediaDevices.getUserMedia=async()=>{throw new DOMException("Denied","NotAllowedError");};WordamiTeachingPilot.open()')
    page.get_by_role('button',name='Continue my visit',exact=True).click();phase(page,'speak')
    page.locator('[data-tp-record]').click()
    assert 'microphone could not open' in page.locator('#a1-practice [role=status]').inner_text()
    assert page.locator('[data-tp-compare]').is_disabled()
    page.get_by_role('button',name='Continue without recording',exact=True).click();phase(page,'transfer')
    assert not saved(page)['results']['speak']['done']
    assert saved(page)['results']['speak']['method']=='not-recorded'
    # All help tiers are explicit, optional and persistent.
    page.get_by_role('button',name='Need help?',exact=True).click()
    page.get_by_role('button',name='Show a starting word',exact=True).click()
    page.get_by_role('button',name='Explain in English',exact=True).click()
    page.get_by_role('button',name='Show a full example',exact=True).click()
    assert saved(page)['results']['transfer']['hint']==4
    # Reopening a step must preserve the requested help tier without requiring more taps.
    page.get_by_role('button',name='Save & close',exact=True).click();page.evaluate('WordamiTeachingPilot.open()');page.get_by_role('button',name='Continue my visit',exact=True).click()
    assert page.locator('.tp-help').is_visible()
    assert page.locator('.tp-help').inner_text()==transfer_text(page)
    assert page.get_by_role('button',name='Example shown',exact=True).is_disabled()
    finish_transfer(page)
    assert not saved(page)['results']['transfer']['independent']
    assert 'Speaking · Not recorded' in page.locator('#a1-practice').inner_text()
    # Compare with the protected state after reloading: the reload's profile setup is separate.
    assert page.evaluate('Object.keys(S.items||{}).length')==0
    assert not errors,(lang,errors)
    context.close()
    return {'language':lang,'gender':'m','audio_failure_gated':True,'denied_microphone_skippable':True,'help_tiers_tracked':True}
def offline_checks(browser,url,lang):
    context=browser.new_context(viewport={'width':390,'height':844})
    context.add_init_script('''const AudioBase=window.Audio;window.Audio=function(...args){const a=new AudioBase(...args);a.playbackRate=3;return a;};window.Audio.prototype=AudioBase.prototype;''')
    page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(url+'?lang='+lang+'#teaching-pilot')
    page.wait_for_function('window.gintarasReady&&window.WordamiTeachingPilot')
    page.evaluate('navigator.serviceWorker.ready')
    page.reload();page.wait_for_function('window.gintarasReady&&!!navigator.serviceWorker.controller')
    page.locator('#splash').wait_for(state='detached')
    # Visit/download both voices before testing offline playback.
    audio=page.evaluate("['ona','leonas'].map(v=>audioUrl(v,'u1'))")
    page.evaluate('(urls)=>Promise.all(urls.map(url=>fetch(url).then(r=>{if(!r.ok)throw Error(url);return r.arrayBuffer()})))',audio)
    page.wait_for_function('''async urls=>{const cache=await caches.open('gintaras-audio-v2');return (await Promise.all(urls.map(url=>cache.match(new URL(url,location.href).href)))).every(Boolean)}''',arg=audio)
    context.set_offline(True);page.reload()
    page.wait_for_function('window.gintarasReady&&window.WordamiTeachingPilot')
    page.locator('#splash').wait_for(state='detached')
    page.get_by_role('button',name='Start learning',exact=True).click();phase(page,'observe')
    page.locator('#a1-practice img').evaluate_all('(images)=>Promise.all(images.map(i=>i.decode()))')
    for kind in ['hello','morning','day','evening','bye']:play(page,f'[data-tp-model={kind}]')
    assert not page.locator('[data-tp-observe-next]').is_disabled()
    assert not errors,errors
    context.set_offline(False);context.close()
    return {'language':lang,'offline_reload_images_and_downloaded_audio':True}
def voice_checks(browser,url):
    reports=[]
    for lang in ['lt','es']:
        for gender in ['m','f']:
            context,page,errors=launch_page(browser,url,lang,gender)
            page.evaluate('''()=>{const k='wordami.teaching-pilot.v1.'+LANG.code;localStorage.setItem(k,JSON.stringify({version:1,visits:[{id:'voice-check',contentVersion:WordamiTeachingPilotContent.version,mode:'learn',variant:1,step:4,startedAt:Date.now(),results:{}}]}));}''')
            page.reload();page.wait_for_function('window.WordamiTeachingPilot');page.locator('#splash').wait_for(state='detached')
            page.evaluate('''g=>{S.me={name:g==='f'?'Ava':'Alex',g};WordamiTeachingPilot.open();}''',gender)
            page.get_by_role('button',name='Continue my visit',exact=True).click();phase(page,'interact')
            assert 'portrait-'+('jonas' if lang=='lt' else 'diego') in page.locator('.tp-scene img').last.get_attribute('src')
            play(page)
            assert page.evaluate('testAudio.at(-1)===audioUrl("leonas","u1")')
            page.locator('#a1-practice input').fill('Labas' if lang=='lt' else 'Hola');page.locator('[data-tp-answer=reply]').click();finish_conversation(page)
            play(page)
            assert page.evaluate('(g)=>testAudio.at(-1)===audioUrl(g==="f"?"ona":"leonas","u1")',gender)
            assert not errors,errors
            reports.append({'language':lang,'gender':gender,'partner_voice_matches_portrait':True,'speaking_example_matches_saved_gender':True})
            context.close()
    return reports
def meaning_checks(browser,url):
    reports=[]
    for lang in ['lt','es']:
        context,page,errors=launch_page(browser,url,lang)
        legacy={'id':'earlier-visit','mode':'learn','variant':0,'step':7,'startedAt':1,'completedAt':2,'revisitAt':3,'results':{'read':{'tries':1,'hint':0,'done':True}}}
        current={'id':'resumed-exchange','contentVersion':page.evaluate('WordamiTeachingPilotContent.version'),'mode':'learn','variant':1,'step':4,'startedAt':4,'results':{'interact':{'turn':1,'tries':1,'hint':0,'heard':False,'done':False,'turnResults':{'0':{'tries':1,'correct':True}}}}}
        page.evaluate('(visits)=>localStorage.setItem("wordami.teaching-pilot.v1."+LANG.code,JSON.stringify({version:1,visits}))',[legacy,current])
        page.reload();page.wait_for_function('window.WordamiTeachingPilot');page.locator('#splash').wait_for(state='detached')
        baseline=protections(page);page.evaluate('WordamiTeachingPilot.open()');page.get_by_role('button',name='Continue my visit',exact=True).click();phase(page,'interact')
        assert page.locator('.tp-departure').count()==1
        assert page.locator('.tp-scene img').first.get_attribute('src').endswith('/cafe.webp')
        assert page.locator('#a1-practice').get_by_text('Listen and respond to this person.',exact=True).count()==1
        page.get_by_role('button',name='Need help?',exact=True).click()
        assert page.locator('.tp-help .tp-picture-cue img').count()==1
        assert page.locator('.tp-help').inner_text()==''
        page.locator('#a1-practice').evaluate('(e)=>e.scrollTop=0')
        page.locator('#a1-practice').screenshot(path=str(OUT/f'{lang}-farewell-mobile.png'))
        page.get_by_role('button',name='Save & close',exact=True).click();page.evaluate('WordamiTeachingPilot.open()');page.get_by_role('button',name='Continue my visit',exact=True).click()
        assert page.locator('.tp-help .tp-picture-cue img').is_visible()
        assert page.get_by_role('button',name='Show a starting word',exact=True).count()==1
        play(page);page.locator('#a1-practice input').fill('Labas' if lang=='lt' else 'Hola');page.locator('[data-tp-answer=reply]').click()
        assert saved(page)['step']==4 and not saved(page)['results']['interact']['done']
        visible_feedback(page)
        page.locator('#a1-practice').screenshot(path=str(OUT/f'{lang}-feedback-visible.png'))
        page.locator('#a1-practice input').fill(farewell(page));page.locator('[data-tp-answer=reply]').click();advance(page);phase(page,'speak')
        page.get_by_role('button',name='Continue without recording',exact=True).click();phase(page,'transfer')
        finish_transfer(page,wrong_first=True)
        assert not saved(page)['results']['transfer']['independent']
        assert not saved(page)['results']['speak']['done']
        assert protections(page)==baseline
        assert page.evaluate('JSON.parse(localStorage.getItem("wordami.teaching-pilot.v1."+LANG.code)).visits[0]')==legacy
        # An older incomplete visit is retained, but cannot resume as the revised teaching sequence.
        legacy['step']=2
        page.evaluate('(v)=>localStorage.setItem("wordami.teaching-pilot.v1."+LANG.code,JSON.stringify({version:1,visits:[v]}))',legacy)
        page.reload();page.wait_for_function('window.WordamiTeachingPilot');page.locator('#splash').wait_for(state='detached');page.evaluate('WordamiTeachingPilot.open()')
        assert page.get_by_role('button',name='Continue my visit',exact=True).count()==0
        page.get_by_role('button',name='Start with changed scenes',exact=True).click();phase(page,'observe')
        visits=page.evaluate('JSON.parse(localStorage.getItem("wordami.teaching-pilot.v1."+LANG.code)).visits')
        assert visits[0]==legacy and visits[1]['contentVersion']==page.evaluate('WordamiTeachingPilotContent.version')
        assert page.locator('[data-tp-model]').count()==5
        assert page.evaluate('document.querySelector("#a1-practice").scrollWidth<=document.querySelector("#a1-practice").clientWidth')
        assert not errors,errors
        reports.append({'language':lang,'farewell_requires_different_response':True,'farewell_alternatives_accepted':True,'picture_hint_restored':True,'earlier_visits_retained':True,'protected_progress_unchanged':True})
        context.close()
    return reports
def main():
    frozen_source()
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)))
    threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/'
    reports=[]
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch(channel='chrome',headless=True,args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--autoplay-policy=no-user-gesture-required'])
            if '--voices-only' in sys.argv:reports=voice_checks(browser,url)
            elif '--meaning-only' in sys.argv:reports=meaning_checks(browser,url)
            else:
                for lang in ['lt','es']:
                    context,page,errors=launch_page(browser,url,lang)
                    visit=complete_visit(page,lang)
                    assert not errors,(lang,errors)
                    reports.append({'language':lang,'completed_stages':list(visit['results']),'page_errors':errors,'protected_progress_unchanged':True})
                    context.close()
                    reports.append(recovery_checks(browser,url,lang))
                    reports.append(offline_checks(browser,url,lang))
                reports.extend(voice_checks(browser,url))
                reports.extend(meaning_checks(browser,url))
            browser.close()
    finally:server.shutdown()
    filename='meaning-verification.json' if '--meaning-only' in sys.argv else 'voice-verification.json' if '--voices-only' in sys.argv else 'verification.json'
    (OUT/filename).write_text(json.dumps({'passed':True,'checks':reports},indent=2)+'\n',encoding='utf8')
    print(json.dumps({'passed':True,'checks':reports},indent=2))
if __name__=='__main__':main()
