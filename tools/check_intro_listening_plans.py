"""Introductory listening depends on independently selected prepared audio, not earlier answers."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/('output/intro-listening-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
TOPICS={'first-meeting':[0,0,1,0],'small-talk':[0,0,1,1],'food-order':[0,0,0,1]}
def saved(p,id):return p.evaluate('id=>JSON.parse(localStorage.getItem("wordami.topic.v1.lt."+id))',id)
def task(p,id):return p.evaluate('id=>{const s=JSON.parse(localStorage.getItem("wordami.topic.v1.lt."+id));return WordamiUnitApplicationContent.find(t=>t.id===id).build(s.variant,s.plan)[s.step];}',id)
def answer_text(p,id,key):return p.evaluate("a=>{const r=WordamiUnitApplicationContent.find(t=>t.id===a.id).sources[a.key];return (typeof r==='object'?BYID[r.cardId]:ITEMS.find(i=>(i.lt0||i.lt)===r)).lt;}",dict(id=id,key=key))
SPEC="""()=>{const topics=WordamiUnitApplicationContent.filter(t=>!t.id.startsWith('unit-'));let count=0;for(const t of topics)for(let r=0;r<4;r++){const pairs=new Set();for(let l=0;l<4;l++){const plan=[r&1,(r>>1)&1,l&1,(l>>1)&1],tasks=t.build(0,plan);if(tasks.length!==6||tasks.some(x=>(x.lines||x.accept||[x.audio]).some(k=>!t.sources[k])))throw Error('Unprepared source');const audio=tasks.slice(2,4).map(t=>t.audio),answers=tasks.slice(2,4).map(t=>t.answer);if(t.id==='first-meeting'&&(audio.join('|')!==[plan[2]?'bye':'ask',plan[3]?'bye':'hello'].join('|')||audio.includes('name')))throw Error('Greeting source binding/name hazard');if(t.id==='small-talk'&&audio.join('|')!==[plan[2]?'nothing':'upto',plan[3]?'got':'repeat'].join('|'))throw Error('Small talk source binding');if(t.id==='food-order'&&audio.join('|')!==[plan[2]?'teaOrder':'coffeeOrder',plan[3]?'teaOrder':'bill'].join('|'))throw Error('Food source binding');if(tasks.slice(2,4).some(q=>!q.options.some(o=>o.value===q.answer)))throw Error('Missing correct option');pairs.add(answers.join('|'));count++;}if(pairs.size!==4)throw Error('Earlier reading predicts listening '+t.id);}return{topics:topics.length,allocations:count,listeningPairsPerFixedReading:4};}"""
def main():
    files=['index.html','sw.js','unit-application-content.js','unit-application.js','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};parent=ROOT/'output/reference-snapshot-3.173';rows=[]
    for f in ['unit-application.js','activity-core.js','course-path.js','learning-design.js','native-application-content.js','lang/lt.js','lang/es.js']:assert (ROOT/f).read_bytes()==(parent/f).read_bytes(),f
    old=(parent/'index.html').read_text(encoding='utf8');new=(ROOT/'index.html').read_text(encoding='utf8');clean=lambda s:'\n'.join(l for l in s.splitlines() if not l.startswith(('const APP_RELEASE=','const APP_VERSION=','const WHATS_NEW=')));assert clean(old)==clean(new)
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True,args=['--autoplay-policy=no-user-gesture-required']);c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);spec=p.evaluate(SPEC);assert spec['topics']==3 and spec['allocations']==48;rows.append(dict(case='all-intro-allocations-source-and-semantic-answers',passed=True,**spec));c.close()
        for id,plan in TOPICS.items():
            c=b.new_context(service_workers='block');p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p)
            profile={'g':'m'} if id=='first-meeting' else {'g':'f'} if id=='small-talk' else {'g':'f','name':'Amelia'}
            p.evaluate('me=>{S.me=me;save()}',profile);p.reload();ready(p);p.evaluate(FOUNDATIONS_SEED)
            p.evaluate("a=>{const t=WordamiUnitApplicationContent.find(t=>t.id===a.id);t.selection={...t.selection,create:()=>a.plan};WordamiPracticeUI.openActivity('a1.'+a.id);}",dict(id=id,plan=plan));d=p.locator('#a1-practice');d.get_by_role('button',name='Start activity',exact=True).click();assert saved(p,id)['plan']==plan
            words=p.evaluate('JSON.stringify(S.items)')
            for _ in range(2):q=task(p,id);d.locator('[data-topic-choice="'+q['answer']+'"]').click()
            at=saved(p,id);p.reload();ready(p);p.evaluate("id=>WordamiPracticeUI.openActivity('a1.'+id)",id);assert saved(p,id)==at
            for i in range(2):
                q=task(p,id);assert all(x.is_disabled() for x in d.locator('[data-topic-choice]').all());d.get_by_role('button',name='Play recording',exact=True).click();p.wait_for_function("[...document.querySelectorAll('#a1-practice [data-topic-choice]')].every(b=>!b.disabled)",timeout=20000)
                if i==0:
                    old={'first-meeting':'ask','small-talk':'upto','food-order':'tea'}[id];assert old!=q['answer'];d.locator('[data-topic-choice="'+old+'"]').click();assert 'Try again' in d.inner_text() and saved(p,id)['step']==2
                d.locator('[data-topic-choice="'+q['answer']+'"]').click()
            for _ in range(2):
                q=task(p,id);d.get_by_role('textbox').fill(answer_text(p,id,q['accept'][0]));d.get_by_role('button',name='Check reply',exact=True).click()
            assert saved(p,id)['step']==6 and not p.evaluate("id=>WordamiActivities.status('a1.'+id+'-speaking').finished",id);assert p.evaluate('JSON.stringify(S.items)')==words and not errors,errors;p.screenshot(path=str(OUT/(id+'-writing-done-speaking-pending.png')));rows.append(dict(case='actual-contrasting-listening-playback-old-strategy-negative-writing-and-reload',topic=id,profile=profile,plan=plan,passed=True));c.close()
        for id in TOPICS:
            c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'output/reference-snapshot-3.173/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate("id=>WordamiPracticeUI.openActivity('a1.'+id)",id);d=p.locator('#a1-practice');d.get_by_role('button',name='Start activity',exact=True).click()
            for _ in range(2):q=task(p,id);d.locator('[data-topic-choice="'+q['answer']+'"]').click()
            at=saved(p,id);assert 'plan' not in at;p.goto(url+'?lang=lt');ready(p);p.evaluate("id=>WordamiPracticeUI.openActivity('a1.'+id)",id);assert saved(p,id)==at;expected=p.evaluate('s=>WordamiUnitApplicationContent.find(t=>t.id===s.id).build(s.v)[2].audio',dict(id=id,v=at['variant']));assert task(p,id)['audio']==expected;rows.append(dict(case='genuine-previous-build-partial-intro-visit-preserved',topic=id,passed=True));c.close()
        b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['Forty-eight authored plan allocations, three full known-prerequisite UI visits and three actual previous-build partial visits; not a human learning study.','Male, female and custom-name profiles are persisted before loading each activity; live profile-change prerequisite behavior is a separate review.','Personalised name recordings are not used as listening targets or literal-name evidence.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows),allocations=spec['allocations'])))
if __name__=='__main__':main()
