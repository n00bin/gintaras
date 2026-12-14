"""Current profile recordings stay available only inside their authorised unit assessment."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from check_profile_activity_bindings import profile
OUT=ROOT/('output/profile-assessment-audio-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
STATE="JSON.parse(localStorage.getItem('wordami.topic.v1.lt.unit-u20'))"
TASK="()=>{const s="+STATE+";return WordamiUnitApplicationContent.find(t=>t.id==='unit-u20').build(s.variant,s.plan)[s.step];}"
def start(p,heard):
    p.evaluate("h=>{S.items={};S.sound=true;WordamiUnitSkills.beginTestout(['u20'],{});const t=WordamiUnitApplicationContent.find(t=>t.id==='unit-u20');t.selection={...t.selection,create:()=>[0,0,h,0]};save();WordamiPracticeUI.openActivity('a1.unit-u20');}",heard)
    d=p.locator('#a1-practice');d.get_by_role('button',name='Start activity',exact=True).click()
    for _ in range(2):q=p.evaluate(TASK);d.locator('[data-topic-choice="'+q['answer']+'"]').click()
    assert p.evaluate(STATE)['step']==2 and p.evaluate('Object.keys(S.items).length')==0
def play(p):
    d=p.locator('#a1-practice');assert all(b.is_disabled() for b in d.locator('[data-topic-choice]').all());d.get_by_role('button',name='Play recording',exact=True).click();p.wait_for_function("[...document.querySelectorAll('#a1-practice [data-topic-choice]')].every(b=>!b.disabled)",timeout=20000)
def main():
    files=['index.html','sw.js','unit-progress.js','activity-core.js','unit-application.js','unit-application-content.js','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};parent=ROOT/'output/reference-snapshot-3.176';rows=[]
    for f in ['activity-core.js','unit-application.js','unit-application-content.js','activities.js','course-path.js','learning-design.js','lang/lt.js','lang/es.js','market-writing-cues.js']:assert (ROOT/f).read_bytes()==(parent/f).read_bytes(),f
    old=(parent/'index.html').read_text(encoding='utf8');new=(ROOT/'index.html').read_text(encoding='utf8');clean=lambda s:'\n'.join(l for l in s.splitlines() if not l.startswith(('const APP_RELEASE=','const APP_VERSION=','const WHATS_NEW=')));assert clean(old)==clean(new)
    old=(parent/'unit-progress.js').read_text(encoding='utf8');new=(ROOT/'unit-progress.js').read_text(encoding='utf8');clean=lambda s:'\n'.join(l for l in s.splitlines() if not l.startswith(('function canAssessPhrase(','// A supported profile change')));assert clean(old)==clean(new),'Other unit-credit/assessment rules changed'
    assert (parent/'sw.js').read_text(encoding='utf8').replace('gintaras-shell-v248','gintaras-shell-v249')==(ROOT/'sw.js').read_text(encoding='utf8')
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True,args=['--autoplay-policy=no-user-gesture-required']);errors=[]
        for heard,card in [(0,'u20b-1:1'),(1,'u20b-1:2')]:
            c=b.new_context();p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000);oldMale=p.evaluate('id=>BYID[id].lt',card);profile(p,'f');female=p.evaluate('id=>BYID[id].lt',card);assert female!=oldMale;start(p,heard);base=p.evaluate(STATE)
            for g,name in [('f',''),('m',''),('f','Ava')]:
                profile(p,g,name);p.evaluate("WordamiPracticeUI.openActivity('a1.unit-u20')");assert p.evaluate(STATE)==base;current=p.evaluate('id=>BYID[id].lt',card);assert p.evaluate('t=>WordamiUnitSkills.canAssessPhrase(t)',current);assert not p.evaluate('t=>WordamiUnitSkills.canAssessPhrase(t)',oldMale if g=='f' else female)
                assert p.evaluate("WordamiUnitPlacement.find(e=>e.activityId==='a1.unit-u20').sourceCardIds.every(id=>WordamiUnitSkills.canAssessPhrase(BYID[id].lt))")
                assert not p.evaluate("WordamiUnitSkills.canAssessPhrase('Labas')||WordamiUnitSkills.canAssessPhrase('neegzistuojantis žodis')")
                play(p);attempt=p.evaluate('id=>WordamiActivities.attempt(id)',base['attemptId']);assert attempt['tasks']['listen-1']['audioCompleted'] and attempt['tasks']['listen-1']['tries']==0 and not attempt['tasks']['listen-1']['correct'];assert p.evaluate('Object.keys(S.items).length')==0
                rows.append(dict(case='actual-live-profile-authorised-recording-and-full-playback-gate',card=card,g=g,name=name,current=current,passed=True))
            p.reload();ready(p);p.evaluate("WordamiPracticeUI.openActivity('a1.unit-u20')");assert p.evaluate(STATE)==base;play(p);rows.append(dict(case='same-pending-attempt-plan-after-profile-reload-with-real-replay',card=card,passed=True))
            # Cached playback after offline reload still requires completion before answers enable.
            c.set_offline(True);p.reload();ready(p);p.evaluate("WordamiPracticeUI.openActivity('a1.unit-u20')");assert p.evaluate(STATE)==base;play(p);assert p.evaluate('Object.keys(S.items).length')==0;p.screenshot(path=str(OUT/(card.replace(':','-')+'-offline-listen.png')));c.set_offline(False);rows.append(dict(case='current-profile-cached-recording-offline-completion-gate',card=card,passed=True))
            d=p.locator('#a1-practice');q=p.evaluate(TASK);d.locator('[data-topic-choice="'+q['answer']+'"]').click();assert p.evaluate(STATE)['step']==3;assert p.evaluate('Object.keys(S.items).length')==0;assert p.evaluate("UNIT_BY.u20.lessons.every(l=>crowns(l.id)===0)");rows.append(dict(case='actual-answer-recorded-without-early-word-or-testout-credit',card=card,passed=True))
            # A different unit and no active check cannot use this untaught-card allowance.
            d.get_by_role('button',name='Save & close',exact=True).click();p.evaluate("WordamiUnitSkills.beginTestout(['u16'],{});save()");assert not p.evaluate('t=>WordamiUnitSkills.canAssessPhrase(t)',female)
            denied=p.evaluate("async t=>{try{await WordamiPracticeUI.listen(t);return null;}catch(e){return e.message;}}",female);assert denied=='missing card';p.evaluate('delete S.unitSkillTestout;save()');assert not p.evaluate('t=>WordamiUnitSkills.canAssessPhrase(t)',female) and not p.evaluate("WordamiActivities.requirements('a1.unit-u20').ready")
            assert p.evaluate("async t=>{try{await WordamiPracticeUI.listen(t);return false;}catch(e){return e.message==='missing card';}}",female);rows.append(dict(case='other-active-unit-and-no-active-check-keep-untaught-recordings-blocked',card=card,passed=True));c.close()
        assert not errors,errors;b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['The vocabulary test-out phase is an explicit fixture; current unit recordings, answer gates, profile saves and cached playback are exercised through actual UI/media.','Teacher and student forms are tested with empty word records; no spontaneous comprehension, native pronunciation or fluency score is inferred.','Only the source-text authorisation predicate changes; existing credit, evidence, schedule, IDs and activity validators remain unchanged.']),ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()
