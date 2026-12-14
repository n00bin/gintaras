"""Live About me changes preserve stable taught-card gates and pending unit work."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/('output/profile-activity-bindings-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
class FixtureFiles(Quiet):
    # Public packages intentionally omit recordings; serve the unchanged local clips at the old app's prefix.
    def translate_path(self,path):
        from pathlib import Path
        resolved=Path(super().translate_path(path));base=ROOT/'output/reference-snapshot-3.174/audio'
        return str(ROOT/'audio'/resolved.relative_to(base)) if resolved.is_relative_to(base) else str(resolved)
CORE="JSON.stringify({items:Object.fromEntries(ITEMS.map(i=>[i.id,S.items[i.id]||null])),lessons:S.lessons,convs:S.convs,cando:S.cando,xp:S.xp,logs:reviewLogSince(0),activities:WordamiActivities.summary()})"
def profile(p,g,name=''):
    d=p.locator('#a1-practice')
    if d.is_visible():d.get_by_role('button',name='Save & close',exact=True).click()
    p.evaluate('openMeForm()');p.locator('#me-name').fill(name);p.locator('.me-pop [data-g="'+g+'"]').click();p.locator('.me-pop [data-save]').click();p.locator('.me-pop').wait_for(state='detached')
def state(p,topic):return p.evaluate('t=>JSON.parse(localStorage.getItem("wordami.topic.v1.lt."+t))',topic)
def task(p,topic):return p.evaluate('t=>{const s=JSON.parse(localStorage.getItem("wordami.topic.v1.lt."+t));return WordamiUnitApplicationContent.find(x=>x.id===t).build(s.variant,s.plan)[s.step];}',topic)
def open_topic(p,topic):p.evaluate("t=>WordamiPracticeUI.openActivity('a1.'+t)",topic)
def reception(p,topic):
    d=p.locator('#a1-practice')
    while state(p,topic)['step']<4:
        q=task(p,topic)
        if q['skill']=='listening':
            assert all(x.is_disabled() for x in d.locator('[data-topic-choice]').all());d.get_by_role('button',name='Play recording',exact=True).click();p.wait_for_function("[...document.querySelectorAll('#a1-practice [data-topic-choice]')].every(b=>!b.disabled)",timeout=20000)
        d.locator('[data-topic-choice="'+q['answer']+'"]').click()
def main():
    files=['index.html','sw.js','activity-core.js','unit-application.js','unit-application-content.js','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};parent=ROOT/'output/reference-snapshot-3.174';rows=[]
    for f in ['unit-application-content.js','course-path.js','learning-design.js','native-application-content.js','lang/lt.js','lang/es.js']:assert (ROOT/f).read_bytes()==(parent/f).read_bytes(),f
    old=(parent/'index.html').read_text(encoding='utf8');new=(ROOT/'index.html').read_text(encoding='utf8');clean=lambda s:'\n'.join(l for l in s.splitlines() if not l.startswith(('const APP_RELEASE=','const APP_VERSION=','const WHATS_NEW=')));assert clean(old)==clean(new)
    old=(parent/'activity-core.js').read_text(encoding='utf8');new=(ROOT/'activity-core.js').read_text(encoding='utf8');assert old[old.index('function find('):]==new[new.index('function find('):],'Evidence/assessment engine changed'
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(FixtureFiles,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True,args=['--autoplay-policy=no-user-gesture-required']);errors=[]
        for lang in ['lt','es']:
            c=b.new_context(service_workers='block');p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang='+lang);ready(p);p.evaluate(FOUNDATIONS_SEED);before=p.evaluate(CORE)
            for g,name in [('f',''),('m',''),('f','Ava'),('m','Ava'),('f','Amelia'),('m','')]:
                profile(p,g,name);gates=p.evaluate("WordamiUnitApplicationCatalogue.flatMap(t=>[t.id,t.id+'-speaking']).map(id=>({id,...WordamiActivities.requirements(id),lessons:undefined}))");assert all(q['ready'] for q in gates),[q for q in gates if not q['ready']];assert p.evaluate(CORE)==before;rows.append(dict(case='actual-live-profile-all-application-and-speaking-prerequisites',language=lang,g=g,name=name,activities=len(gates),passed=True))
            # Untaught cards still gate the same source identities after a live change.
            p.evaluate('S.items={};save()');profile(p,'f','Ava');assert p.evaluate("WordamiUnitApplicationCatalogue.every(t=>!WordamiActivities.requirements(t.id).ready&&!WordamiActivities.requirements(t.id+'-speaking').ready)")
            rows.append(dict(case='untaught-source-cards-remain-gated-after-live-profile-change',language=lang,passed=True));c.close()
        # Upgrade a real prior-build unfinished writing visit, then change profile and reload.
        c=b.new_context();p=c.new_page();p.goto(url+'output/reference-snapshot-3.174/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);open_topic(p,'first-meeting');d=p.locator('#a1-practice');d.get_by_role('button',name='Start activity',exact=True).click();reception(p,'first-meeting');draft='Labas — nebaigtas įrašas.';d.get_by_role('textbox').fill(draft);legacy=state(p,'first-meeting');attempt=p.evaluate('id=>WordamiActivities.attempt(id)',legacy['attemptId']);before=p.evaluate(CORE)
        p.goto(url+'?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000);open_topic(p,'first-meeting');migrated=state(p,'first-meeting');assert migrated['signature'].startswith('cards-v1:');assert dict(migrated,signature=legacy['signature'])==legacy;assert d.get_by_role('textbox').input_value()==draft and p.evaluate(CORE)==before;assert p.evaluate('id=>WordamiActivities.attempt(id)',legacy['attemptId'])==attempt
        rows.append(dict(case='genuine-previous-build-writing-metadata-migration-no-progress-change',passed=True))
        for g,name in [('f','Amelia'),('m','Ava'),('f','')]:
            before=p.evaluate(CORE);profile(p,g,name);open_topic(p,'first-meeting');assert state(p,'first-meeting')==migrated and d.get_by_role('textbox').input_value()==draft;assert p.evaluate(CORE)==before
            d.get_by_role('button',name='Save & close',exact=True).click();p.reload();ready(p);open_topic(p,'first-meeting');assert state(p,'first-meeting')==migrated and d.get_by_role('textbox').input_value()==draft;assert p.evaluate(CORE)==before;rows.append(dict(case='pending-plan-draft-attempt-survive-live-profile-and-reload',g=g,name=name,passed=True))
        c.set_offline(True);p.reload();ready(p);open_topic(p,'first-meeting');assert state(p,'first-meeting')==migrated and d.get_by_role('textbox').input_value()==draft;p.screenshot(path=str(OUT/'offline-female-pending-writing.png'));rows.append(dict(case='offline-profile-and-stable-card-visit-recovery',passed=True));c.set_offline(False)
        # Stable prerequisite binding must still enforce actual card study and unknown-source failures.
        d.get_by_role('button',name='Save & close',exact=True).click();p.evaluate("()=>{const i=ITEMS.find(i=>(i.lt0||i.lt)==='Mano vardas Tomas');S.items[i.id]={};save();}");profile(p,'m','Ava');req=p.evaluate("WordamiActivities.requirements('a1.first-meeting')");assert not req['ready'] and 'Mano vardas Ava' in req['missing'];assert req['lessons'];rows.append(dict(case='one-untaught-current-name-card-still-gates-and-links-current-lesson',passed=True))
        p.evaluate("WordamiActivities.define({id:'fixture.unknown',version:1,requiredPhrases:['Bandymo frazė neegzistuoja'],tasks:[{id:'r',skill:'reading',method:'comprehension'}]})");assert not p.evaluate("WordamiActivities.requirements('fixture.unknown').ready");rows.append(dict(case='unresolved-ordinary-phrase-remains-gated',passed=True));c.close();assert not errors,errors;b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Synthetic taught/untaught prerequisites followed by actual About me saves and real unit reading/listening/writing interruption; not a human learning result.','Public snapshots omit MP3s; the local HTTP fixture serves unchanged workspace recordings at the previous app audio prefix.','Legacy visits migrate only when their existing phrase signature matches the current registered source form; unmatched/corrupt signatures are not guessed.','Stored evidence, activity versions, source IDs, FSRS and CEFR awards remain unchanged.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()
