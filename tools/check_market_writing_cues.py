"""Market question pictures, saved optional help, unchanged validation and offline recovery."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/('output/market-writing-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
CASES=[('u16c-1:0','lt-market-stock-apples-v2.webp',4,[0,0,1,1]),('u16c-1:1','lt-market-stock-cheese-v2.webp',4,[1,0,0,1]),('u16c-1:2','lt-market-apple-price-v1.webp',5,[0,0,1,1]),('u16c-1:4','lt-market-cash-only-confirmation-v1.webp',5,[0,1,1,0])]
KEY="'wordami.topic.v1.'+LANG.code+'.unit-u16'"
STATE='JSON.parse(localStorage.getItem('+KEY+'))'
SETUP="""a=>{S.me={g:a.g||'f',name:'',from:'us'};personalise();if(a.assessment)WordamiUnitSkills.beginTestout(['u16'],{});else delete S.unitSkillTestout;const t=WordamiUnitApplicationContent.find(t=>t.id==='unit-u16'),plan=t.selection?a.plan:undefined,tasks=t.build(0,plan),id=WordamiActivities.begin('a1.unit-u16'),names=['read-1','read-2','listen-1','listen-2','write-1','write-2'];if(!id)throw Error('Fixture prerequisites');for(let i=0;i<a.step;i++){if(tasks[i].skill==='listening')WordamiActivities.record(id,names[i],{type:'audio_complete'});WordamiActivities.record(id,names[i],{type:'answer',correct:true});}if(a.legacyHelp)WordamiActivities.record(id,names[a.step],{type:'hint'});const s={attemptId:id,signature:'cards-v1:'+JSON.stringify(Object.values(t.sources).map(ref=>BYID[ref.cardId].id)),variant:0,step:a.step,...(plan?{plan}:{})};localStorage.setItem('wordami.topic.v1.'+LANG.code+'.unit-u16',JSON.stringify(s));save();history.replaceState(null,'','#a1-unit-u16');}"""
def state(p):return p.evaluate(STATE)
def task(p):return p.evaluate('()=>{const s='+STATE+";return WordamiUnitApplicationContent.find(t=>t.id==='unit-u16').build(s.variant,s.plan)[s.step];}")
def item(p):return p.evaluate('()=>{const s='+STATE+";const t=WordamiUnitApplicationContent.find(t=>t.id==='unit-u16'),q=t.build(s.variant,s.plan)[s.step],i=BYID[t.sources[q.accept[0]].cardId];return{id:i.id,lt:i.lt,en:i.en};}")
def seed(p,case=CASES[0],**kwargs):
    p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(step=case[2],plan=case[3],**kwargs));p.reload();ready(p);p.locator('#a1-practice').get_by_role('textbox').wait_for()
def memory(p):return p.evaluate('JSON.stringify({items:S.items,xp:S.xp})')
def main():
    files=['index.html','sw.js','unit-application.js','market-writing-cues.js','activity-core.js','unit-application-content.js','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};parent=ROOT/'output/reference-snapshot-3.175';rows=[]
    for f in ['activity-core.js','unit-application-content.js','native-application-content.js','lang/lt.js','lang/es.js','course-path.js','learning-design.js']:assert (ROOT/f).read_bytes()==(parent/f).read_bytes(),f
    old=(parent/'unit-application.js').read_text(encoding='utf8');new=(ROOT/'unit-application.js').read_text(encoding='utf8')
    for start,end in [('function checkWritten(','function hint('),('function answer(','function draw(')]:assert old[old.index(start):old.index(end)]==new[new.index(start):new.index(end)],start
    approved=json.loads((ROOT/'output/market-writing-art-review/approved.json').read_text(encoding='utf8'))
    for a in approved['assets']:assert hashlib.sha256((ROOT/a['candidate_asset']).read_bytes()).hexdigest()==a['export_sha256']
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True,args=['--autoplay-policy=no-user-gesture-required']);errors=[]
        for width,height in [(320,568),(390,844)]:
            for g in ['m','f']:
                for case in CASES:
                    c=b.new_context(service_workers='block',viewport={'width':width,'height':height});p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);seed(p,case,g=g);d=p.locator('#a1-practice');i=item(p);assert i['id']==case[0]
                    im=d.locator('.market-writing-cue img');im.evaluate('(i)=>i.decode()');assert im.get_attribute('src').endswith(case[1]);assert i['lt'] not in d.inner_text() and i['en'] not in d.inner_text();assert d.locator('[data-market-meaning]').is_hidden() and d.locator('[data-market-model]').is_hidden()
                    picture=im.bounding_box();field=d.get_by_role('textbox').bounding_box();check=d.get_by_role('button',name='Check reply',exact=True).bounding_box();bounds=dict(id=i['id'],width=width,picture=picture,field=field,check=check)
                    assert picture['y']>=0 and picture['y']+picture['height']<=field['y']+1 and check['y']+check['height']<=height-5,bounds
                    assert d.evaluate('e=>e.scrollWidth<=e.clientWidth+1'),bounds;p.screenshot(path=str(OUT/f'phone-{width}-{g}-{i["id"].replace(":","-")}.png'));rows.append(dict(case='prepared-picture-primary-no-full-translation-phone',card=i['id'],width=width,g=g,passed=True));c.close()
        for help in ['meaning','model','legacy-combined']:
            c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);seed(p,legacyHelp=help=='legacy-combined');d=p.locator('#a1-practice');i=item(p);d.get_by_role('textbox').fill('Saved market question — šįryt');words=memory(p)
            if help!='legacy-combined':d.get_by_role('button',name='Meaning hint' if help=='meaning' else 'Course example',exact=True).click()
            assert d.locator('[data-market-meaning]').is_visible()==(help!='model');assert d.locator('[data-market-model]').is_visible()==(help!='meaning')
            before=p.evaluate('id=>WordamiActivities.attempt(id)',state(p)['attemptId']);assert before['tasks']['write-1']['assisted'] and before['tasks']['write-1']['tries']==0
            p.reload();ready(p);d.get_by_role('textbox').wait_for();assert d.get_by_role('textbox').input_value()=='Saved market question — šįryt';assert memory(p)==words and p.evaluate('id=>WordamiActivities.attempt(id)',state(p)['attemptId'])==before
            assert d.locator('[data-market-meaning]').is_visible()==(help!='model') and d.locator('[data-market-model]').is_visible()==(help!='meaning')
            d.get_by_role('textbox').fill(i['lt']);d.get_by_role('button',name='Check reply',exact=True).click();assert state(p)['step']==5;after=p.evaluate('id=>WordamiActivities.attempt(id)',state(p)['attemptId']);assert after['tasks']['write-1']['assisted'] and after['tasks']['write-1']['correct'];assert memory(p)==words
            assert p.evaluate("WordamiActivities.summary().find(r=>r.skill==='writing').unaided") ==0;assert d.locator('[data-market-meaning]').is_hidden() and d.locator('[data-market-model]').is_hidden();rows.append(dict(case='saved-separate-or-legacy-support-draft-and-assisted-result',help=help,passed=True));c.close()
        # Actual full required activity paths cover all four picture targets after real reception.
        for plan in [[0,0,1,1],[1,1,0,0]]:
            c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate("plan=>{const t=WordamiUnitApplicationContent.find(t=>t.id==='unit-u16');t.selection={...t.selection,create:()=>plan};WordamiPracticeUI.openActivity('a1.unit-u16');}",plan);d=p.locator('#a1-practice');d.get_by_role('button',name='Start activity',exact=True).click();words=memory(p)
            while state(p)['step']<6:
                q=task(p)
                if q['skill']=='listening':
                    assert all(x.is_disabled() for x in d.locator('[data-topic-choice]').all());d.get_by_role('button',name='Play recording',exact=True).click();p.wait_for_function("[...document.querySelectorAll('#a1-practice [data-topic-choice]')].every(b=>!b.disabled)",timeout=20000)
                if 'options' in q:d.locator('[data-topic-choice="'+q['answer']+'"]').click()
                else:
                    i=item(p);assert d.locator('.market-writing-cue img').count()==1;d.get_by_role('textbox').fill(i['lt']);d.get_by_role('button',name='Check reply',exact=True).click()
            assert memory(p)==words and not p.evaluate("WordamiActivities.status('a1.unit-u16-speaking').finished");assert not d.evaluate("e=>e.classList.contains('market-writing')");rows.append(dict(case='actual-two-reading-two-audio-two-picture-writing-speaking-pending',plan=plan,passed=True));c.close()
        # Existing strict checks still have pictures, no requested help and no new native model.
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);seed(p,assessment=True);d=p.locator('#a1-practice');assert d.locator('.market-writing-cue img').count()==1 and not d.get_by_role('button',name='Meaning hint',exact=True).count() and not d.get_by_role('button',name='Course example',exact=True).count();i=item(p);wrong=p.evaluate("BYID['u16c-1:1'].lt");d.get_by_role('textbox').fill(wrong);d.get_by_role('button',name='Check reply',exact=True).click();assert state(p)['step']==4 and 'Try again' in d.inner_text();assert not p.evaluate("WordamiActivities.attempt("+STATE+".attemptId).tasks['write-1'].assisted");rows.append(dict(case='formal-check-no-help-and-wrong-product-remains-wrong',passed=True));c.close()
        c=b.new_context();p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000);seed(p,CASES[3]);d=p.locator('#a1-practice');d.get_by_role('button',name='Meaning hint',exact=True).click();d.get_by_role('textbox').fill('Saved payment question');words=memory(p);c.set_offline(True);p.reload();ready(p);d.get_by_role('textbox').wait_for();assert d.get_by_role('textbox').input_value()=='Saved payment question' and d.locator('[data-market-meaning]').is_visible() and d.locator('[data-market-model]').is_hidden();assert memory(p)==words
        assert p.evaluate("()=>Promise.all(WordamiMarketWriting.files().map(async f=>{const i=new Image();i.src=f;await i.decode();return(await fetch(f)).ok&&readyPlan().files.includes(absUrl(f))&&offlineFiles().includes(absUrl(f));})).then(a=>a.every(Boolean))");p.screenshot(path=str(OUT/'offline-cash-meaning-draft.png'));rows.append(dict(case='offline-four-assets-module-meaning-draft-no-word-change',passed=True));c.set_offline(False);c.close()
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=es');ready(p);seed(p);d=p.locator('#a1-practice');assert not d.locator('.market-writing-cue').count();assert p.evaluate("WordamiMarketWriting.files().every(f=>!readyPlan().files.includes(absUrl(f))&&!offlineFiles().includes(absUrl(f)))");d.get_by_role('button',name='Show a hint',exact=True).click();text=d.locator('p.a1-small').all_text_contents();p.reload();ready(p);d.get_by_role('textbox').wait_for();assert all(t in d.inner_text() for t in text if '—' in t);rows.append(dict(case='spanish-original-prompt-no-lt-pictures-saved-generic-help',passed=True));c.close();assert not errors,errors;b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,art_review='output/judges/market-writing-art-3.175.json',limits=['Phone/cue/helper controls seed prior taught reception; two separate full activity paths use actual recorded audio.','Picture tasks remain prepared constrained writing with unchanged validators, not free-production or fluency assessment.','No microphone, native-speaker or long-term learning result is claimed.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()
