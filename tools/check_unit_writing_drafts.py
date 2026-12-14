"""Required unit writing survives interruption without resubmission or memory awards."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/('output/unit-writing-drafts-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
def state(p,key):return p.evaluate('k=>JSON.parse(localStorage.getItem(k))',key)
def task(p,key,topic):return p.evaluate("a=>{const s=JSON.parse(localStorage.getItem(a.key));return WordamiUnitApplicationContent.find(t=>t.id===a.topic).build(s.variant,s.plan)[s.step];}",dict(key=key,topic=topic))
def open_activity(p,id):p.evaluate('id=>WordamiPracticeUI.openActivity(id)',id)
def main():
    files=['index.html','sw.js','unit-application.js','unit-application-content.js','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};parent=ROOT/'output/reference-snapshot-3.172';rows=[]
    for f in ['unit-application-content.js','activity-core.js','course-path.js','learning-design.js','native-application-content.js','lang/lt.js','lang/es.js']:assert (ROOT/f).read_bytes()==(parent/f).read_bytes(),f
    old=(parent/'index.html').read_text(encoding='utf8');new=(ROOT/'index.html').read_text(encoding='utf8');clean=lambda s:'\n'.join(l for l in s.splitlines() if not l.startswith(('const APP_RELEASE=','const APP_VERSION=','const WHATS_NEW=')));assert clean(old)==clean(new)
    old=(parent/'unit-application.js').read_text(encoding='utf8');new=(ROOT/'unit-application.js').read_text(encoding='utf8')
    for start,end in [('function checkWritten(','function hint('),('function answer(','function draw(')]:assert old[old.index(start):old.index(end)]==new[new.index(start):new.index(end)],start
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True,args=['--autoplay-policy=no-user-gesture-required']);errors=[]
        for lang in ['lt','es']:
            c=b.new_context(viewport={'width':390,'height':844});p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang='+lang);ready(p);p.wait_for_function('!!navigator.serviceWorker.controller',timeout=60000);p.evaluate(FOUNDATIONS_SEED)
            topic=p.evaluate("WordamiUnitApplicationCatalogue.find(t=>t.topic==='unit-u16')||WordamiUnitApplicationCatalogue.find(t=>t.topic.startsWith('unit-'))");key='wordami.topic.v1.'+lang+'.'+topic['topic'];open_activity(p,topic['id']);d=p.locator('#a1-practice');d.get_by_role('button',name='Start activity',exact=True).click()
            for _ in range(4):
                q=task(p,key,topic['topic'])
                if q['skill']=='listening':
                    assert all(x.is_disabled() for x in d.locator('[data-topic-choice]').all());d.get_by_role('button',name='Play recording',exact=True).click();p.wait_for_function("[...document.querySelectorAll('#a1-practice [data-topic-choice]')].every(b=>!b.disabled)",timeout=20000)
                d.locator('[data-topic-choice="'+q['answer']+'"]').click()
            def stable():return p.evaluate('id=>JSON.stringify({attempt:WordamiActivities.attempt(id),items:S.items,xp:S.xp})',state(p,key)['attemptId'])
            field=d.get_by_role('textbox');draft='Ar turite… šį mėlyną daiktą?' if lang=='lt' else '¿Tiene… este artículo azul?';before=stable();field.fill(draft);saved=state(p,key);assert saved['step']==4 and saved['drafts']['write-1']==draft;assert stable()==before
            d.get_by_role('button',name='Save & close',exact=True).click();open_activity(p,topic['id']);assert field.input_value()==draft and state(p,key)==saved and stable()==before;rows.append(dict(case='save-close-reopen-exact-unsubmitted-draft',language=lang,passed=True))
            p.reload();ready(p);open_activity(p,topic['id']);assert field.input_value()==draft and state(p,key)==saved and stable()==before;rows.append(dict(case='reload-exact-draft-no-resubmission-or-awards',language=lang,passed=True))
            d.get_by_role('button',name='Check reply',exact=True).click();assert 'Try again' in d.inner_text();wrong=stable();wrongState=state(p,key);assert wrongState['step']==4
            p.reload();ready(p);open_activity(p,topic['id']);assert field.input_value()==draft and state(p,key)==wrongState and stable()==wrong;rows.append(dict(case='incorrect-draft-and-existing-attempt-survive-reload',language=lang,passed=True))
            q=task(p,key,topic['topic']);answer=p.evaluate("a=>{const r=WordamiUnitApplicationContent.find(t=>t.id===a.topic).sources[a.key];return (typeof r==='object'?BYID[r.cardId]:ITEMS.find(i=>(i.lt0||i.lt)===r)).lt;}",dict(topic=topic['topic'],key=q['accept'][0]));field.fill(answer);d.get_by_role('button',name='Check reply',exact=True).click();assert state(p,key)['step']==5 and not state(p,key)['drafts'].get('write-1') and field.input_value()=='';rows.append(dict(case='accepted-task-clears-own-draft-next-task-empty',language=lang,passed=True))
            second='Kitas atsakymas — dar nebaigtas.' if lang=='lt' else 'Otra respuesta — todavía sin terminar.';field.fill(second);saved=state(p,key);before=stable();c.set_offline(True);p.reload();ready(p);open_activity(p,topic['id']);assert field.input_value()==second and state(p,key)==saved and stable()==before;p.screenshot(path=str(OUT/(lang+'-offline-second-writing-draft.png')));c.set_offline(False);rows.append(dict(case='offline-second-task-exact-draft-and-plan',language=lang,passed=True))
            q=task(p,key,topic['topic']);answer=p.evaluate("a=>{const r=WordamiUnitApplicationContent.find(t=>t.id===a.topic).sources[a.key];return (typeof r==='object'?BYID[r.cardId]:ITEMS.find(i=>(i.lt0||i.lt)===r)).lt;}",dict(topic=topic['topic'],key=q['accept'][0]));field.fill(answer);d.get_by_role('button',name='Check reply',exact=True).click();assert state(p,key)['step']==6 and state(p,key)['drafts']=={};assert not p.evaluate('id=>WordamiActivities.status(id+"-speaking").finished',topic['id']);rows.append(dict(case='completion-clears-only-finished-work-speaking-still-pending',language=lang,passed=True));c.close()
        assert not errors,errors;b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['One required ordinary unit per language with real audio gates and cached browser recovery; not every unit/device tested.','Draft storage is local to the existing visit; it does not assess language skill or change word memory.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))
if __name__=='__main__':main()
