"""Reproduce and guard whole-course navigation, honest speaking deferral and path migration."""
import http.server,json,re,subprocess,threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
from curriculum_fixtures import FOUNDATIONS_SEED
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'output/reference-loop-2026-11-29';OUT.mkdir(parents=True,exist_ok=True)
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
def ready(p):
    p.wait_for_function('window.gintarasReady&&window.WordamiCoursePath&&window.WordamiUnitSkills')
    p.locator('#splash').wait_for(state='detached')
    p.evaluate("S.sound=false;S.welcomed=true;S.toured=true;S.meAsked=1;S.signinAsked='test';S.seenVersion=APP_VERSION;document.querySelector('#welcome').hidden=true;")
def protected(p):return p.evaluate('JSON.stringify({items:S.items,lessons:S.lessons,convs:S.convs,xp:S.xp,replies:S.replies,checks:S.checks})')
def main():
    before=subprocess.check_output(['git','show','HEAD:index.html'],cwd=ROOT).decode('utf8');after=(ROOT/'index.html').read_text(encoding='utf8')
    start='function buildSession(';end='function startLesson('
    frozen=lambda text:re.sub(r'const bossItems=u=>unitItems\(u\)\.filter\(.*?;', '/* passage assessment sampling reviewed separately */',re.sub(r'function makePool\(\)\{.*?return MAKE_POOL=out;\}', '/* contextual MAKE pool reviewed separately */',text[text.index(start):text.index(end)],flags=re.S))
    assert frozen(before)==frozen(after),'Scheduler/session builder changed outside reviewed MAKE context fix'
    for f in ['lang/lt.js','lang/es.js','learning-design.js','activity-core.js','skills-content.js']:
        assert subprocess.check_output(['git','show','HEAD:'+f],cwd=ROOT).decode('utf8').replace('\r\n','\n')==(ROOT/f).read_text(encoding='utf8'),f
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/'
    reports=[]
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True)
        for language in ['lt','es']:
          c=browser.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
          p.goto(url+'?lang='+language,wait_until='domcontentloaded');ready(p)
          assert p.evaluate('!!nextLesson()')
          if language=='lt':
            anchors=p.evaluate('WordamiCoursePath.units().filter(r=>["B1","B2","C1","C2"].includes(r.band)).map(r=>({id:r.id,band:r.band,anchor:r.anchor,index:STEPS.indexOf(r.id)}))')
            assert all(r['anchor']=={'B1':'u95','B2':'u141','C1':'u186','C2':'u222'}[r['band']] for r in anchors)
          p.evaluate(FOUNDATIONS_SEED);baseline=protected(p)
          result=p.evaluate('()=>{const next=nextLesson();renderBite();renderCatchUp();return next;}')
          assert result.get('course'),result
          p.evaluate('(next)=>startNext(next)',result)
          assert p.locator('#skills-studio').is_visible()
          p.get_by_role('button',name='Save & close',exact=True).click()
          assert protected(p)==baseline
          assert not errors,errors
          reports.append({'language':language,'course_next_target':result['course'],'home_and_catchup_rendered':True,'course_opened':True,'protected_progress_unchanged':True})
          c.close()
        c=browser.new_context(service_workers='block',viewport={'width':390,'height':844});c.add_init_script("navigator.mediaDevices.getUserMedia=async()=>{throw new DOMException('Denied','NotAllowedError')};")
        p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt',wait_until='domcontentloaded');ready(p)
        seed=p.evaluate('''()=>{const uid=WordamiUnitPlacement.find(e=>!UNIT_BY[e.afterUnit].finale).afterUnit,u=UNIT_BY[uid];for(const prior of STEPS.slice(0,STEPS.indexOf(uid)))if(UNIT_BY[prior])for(const l of UNIT_BY[prior].lessons)S.lessons[l.id]=1;S.convs=Object.fromEntries(CONVS.filter(c=>c.id==='cv1'||STEPS.indexOf(c.id)>=0&&STEPS.indexOf(c.id)<STEPS.indexOf(uid)).map(c=>[c.id,{done:true}]));for(const l of u.lessons)if(!l.speak){S.lessons[l.id]=1;for(const i of l.items)S.items[i.id]={seen:true,intro:true,lvl:2,due:Date.now()+86400000};}const e=WordamiUnitSkills.entries(uid)[0],d=WordamiActivities.definition(e.activityId),attempt=WordamiActivities.begin(e.activityId);for(const task of d.tasks){WordamiActivities.record(attempt,task.id,{type:'audio_complete'});WordamiActivities.record(attempt,task.id,{type:'answer',correct:true,assisted:true});}WordamiActivities.finish(attempt);save();return {uid,next:STEPS[STEPS.indexOf(uid)+1],entry:e,status:WordamiActivities.status(e.activityId),unlocked:stepUnlocked(STEPS[STEPS.indexOf(uid)+1])};}''')
        assert seed['status']['finished'] and not seed['unlocked'],seed
        baseline=protected(p)
        p.evaluate('(e)=>{WordamiPracticeUI.openActivity(e.activityId);WordamiPracticeUI.speak({activityId:e.activityId+"-speaking",taskId:"say-it",text:WordamiActivities.definition(e.activityId+"-speaking").requiredPhrases[0],back:()=>WordamiPracticeUI.openActivity(e.activityId)});}',seed['entry'])
        p.get_by_role('button',name='Record yourself saying it',exact=True).click()
        p.get_by_role('button',name='Save speaking for later',exact=True).click()
        state=p.evaluate('(s)=>({unlocked:stepUnlocked(s.next),done:stepDone(s.uid),ready:WordamiUnitSkills.canContinue(s.uid),speaking:WordamiActivities.status(s.entry.activityId+"-speaking"),next:nextLesson()?.unit?.id,notice:document.querySelector("#a1-practice").innerText})',seed)
        assert state['unlocked'] and state['ready'] and not state['done'] and not state['speaking']['finished'],state
        assert 'saved for later' in p.locator('#toast').inner_text().lower(),state
        assert protected(p)==baseline
        p.locator('#a1-practice').screenshot(path=str(OUT/'speaking-deferred-pending.png'))
        p.reload(wait_until='domcontentloaded');ready(p)
        assert p.evaluate('(s)=>stepUnlocked(s.next)&&!stepDone(s.uid)&&WordamiUnitSkills.hasDeferred(s.uid)',seed)
        assert not errors,errors
        reports.append({'speaking_denied_can_defer':True,'no_spoken_credit':True,'next_unit_accessible':True,'deferral_survives_reload':True,'protected_progress_unchanged':True});c.close()
        # Compare actual old-order access with the migrated order, including an untouched frontier.
        old_source=subprocess.check_output(['git','show','HEAD:course-path.js'],cwd=ROOT).decode('utf8')
        for frontier in ['u1','u3','u95','u96-without-order']:
          c=browser.new_context(service_workers='block');p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
          p.route('**/course-path.js',lambda route:route.fulfill(body=old_source,content_type='text/javascript'))
          p.goto(url+'?lang=lt',wait_until='domcontentloaded');ready(p)
          target=frontier.replace('-without-order','')
          p.evaluate('''frontier=>{const stop=STEPS.indexOf(frontier);S.convs=S.convs||{};for(const id of STEPS.slice(0,stop)){if(UNIT_BY[id])creditUnit(id,{});if(CONV_BY[id])S.convs[id]={done:true};}for(const e of WordamiUnitPlacement)if(STEPS.indexOf(e.afterUnit)<stop)S.lessons['unit-skill:'+e.activityId]=1;if(frontier!=='u1')S.convs.cv1={done:true};S.placedTo=stop;save();}''',target)
          if frontier.endswith('-without-order'):
            p.evaluate('delete S.coursePathOrder;delete S.coursePathSignature;S.placedTo=0;save()')
          old=p.evaluate('()=>({access:STEPS.filter(stepUnlocked),placement:STEPS[S.placedTo],state:JSON.stringify({items:S.items,lessons:S.lessons,convs:S.convs,xp:S.xp}),skills:WordamiCoursePath.units().map(r=>[r.id,WordamiCoursePath.done(r.id)])})')
          assert target in old['access']
          p.unroute('**/course-path.js');p.reload(wait_until='domcontentloaded');ready(p)
          migrated=p.evaluate('old=>({lost:old.access.filter(id=>!stepUnlocked(id)),placement:STEPS[S.placedTo],state:JSON.stringify({items:S.items,lessons:S.lessons,convs:S.convs,xp:S.xp}),access:S.coursePathAccess,skills:WordamiCoursePath.units().map(r=>[r.id,WordamiCoursePath.done(r.id)])})',old)
          assert not migrated['lost'] and migrated['placement']==old['placement'] and migrated['state']==old['state'] and migrated['skills']==old['skills'],(frontier,old,migrated)
          p.reload(wait_until='domcontentloaded');ready(p)
          assert p.evaluate('expected=>JSON.stringify(S.coursePathAccess)===JSON.stringify(expected)',migrated['access'])
          assert not errors,errors
          reports.append({'legacy_frontier':frontier,'old_access_count':len(old['access']),'lost_access':0,'placement_identity_preserved':True,'completed_skills_and_memories_unchanged':True,'reload_idempotent':True});c.close()
        browser.close()
    finally:server.shutdown()
    (OUT/'navigation-verification.json').write_text(json.dumps({'passed':True,'checks':reports},indent=2)+'\n',encoding='utf8');print(json.dumps({'passed':True,'checks':reports},indent=2))
if __name__=='__main__':main()
