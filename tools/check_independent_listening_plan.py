"""Exhaust independent reading/listening allocations; preserve old visits and real playback gates."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
OUT=ROOT/('output/independent-listening-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
KEY='wordami.topic.v1.lt.unit-u34'
STATE="JSON.parse(localStorage.getItem('"+KEY+"'))"
TASK="()=>{const s="+STATE+";return WordamiUnitApplicationContent.find(t=>t.id==='unit-u34').build(s.variant,s.plan)[s.step];}"
SPEC="""()=>{const rows=WordamiUnitApplicationContent.filter(t=>t.id.startsWith('unit-u'));if(rows.length!==40)throw Error('Scope count');let total=0;for(const t of rows){for(let read=0;read<4;read++){const results=new Set();for(let listen=0;listen<4;listen++){const p=[read&1,(read>>1)&1,listen&1,(listen>>1)&1];if(!t.selection.valid(p))throw Error('Valid plan refused');const q=t.build(0,p),a=q.slice(0,4).map(s=>s.answer);if(a.join('|')!==[p[0]?'b':'a',p[1]?'d':'c',p[2]?'b':'a',p[3]?'d':'c'].join('|'))throw Error('Not independent '+t.id);if(q[2].audio!==a[2]||q[3].audio!==a[3])throw Error('Audio does not bind answer');if(q.some(x=>(x.lines||x.accept||[x.audio]).some(k=>!t.sources[k])))throw Error('Missing source');results.add(a.slice(2).join('|'));total++;}if(results.size!==4)throw Error('Reading predicts listening');}for(const bad of [null,[],[0,0,0],[0,0,0,0,0],[0,1,0,2],['0',0,0,0]])if(t.selection.valid(bad))throw Error('Invalid plan accepted');}return{units:rows.length,allocations:total,listeningPairsPerFixedReading:4};}"""
def task(p):return p.evaluate(TASK)
def click(p,q):p.locator('#a1-practice [data-topic-choice="'+q['answer']+'"]').click()
def opening(p):p.evaluate("WordamiPracticeUI.openActivity('a1.unit-u34')");p.locator('#a1-practice').get_by_role('button',name='Start activity',exact=True).click()
def main():
    files=['index.html','sw.js','unit-application-content.js','unit-application.js','lang/lt.js','lang/es.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};parent=ROOT/'output/reference-snapshot-3.171';rows=[]
    for f in ['activity-core.js','course-path.js','learning-design.js','native-application-content.js','lang/lt.js','lang/es.js','unit-application-path.js']:assert (ROOT/f).read_bytes()==(parent/f).read_bytes(),f
    old=(parent/'index.html').read_text(encoding='utf8');new=(ROOT/'index.html').read_text(encoding='utf8');clean=lambda s:'\n'.join(l for l in s.splitlines() if not l.startswith(('const APP_RELEASE=','const APP_VERSION=','const WHATS_NEW=')));assert clean(old)==clean(new),'Main engine changed'
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True,args=['--autoplay-policy=no-user-gesture-required']);errors=[];c=b.new_context(service_workers='block');p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);spec=p.evaluate(SPEC);rows.append(dict(case='all-generated-plans',passed=True,**spec))
        original=(parent/'unit-application-content.js').read_text(encoding='utf8')
        for lang in ['lt','es']:
            if lang=='es':p.goto(url+'?lang=es');ready(p)
            compare=p.evaluate("""source=>{const other={WordamiActivities:true,WordamiNativeApplicationBlueprints},isolated=source.replace(/(?<![.\\w])WordamiUnitApplicationContent\\b/g,'window.WordamiUnitApplicationContent');new Function('window','LANG','BYID','ITEMS',isolated)(other,LANG,BYID,ITEMS);return other.WordamiUnitApplicationContent.length===WordamiUnitApplicationContent.length&&other.WordamiUnitApplicationContent.every(t=>[0,1].every(v=>JSON.stringify(t.build(v))===JSON.stringify(WordamiUnitApplicationContent.find(n=>n.id===t.id).build(v))));}""",original)
            assert compare,lang;rows.append(dict(case='legacy-variant-content-unchanged',language=lang,passed=True))
            if lang=='es':assert p.evaluate('WordamiUnitApplicationContent.every(t=>!t.selection)')
        c.close()
        # A genuinely saved3.171 in-progress visit stays on its old source targets after update.
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'output/reference-snapshot-3.171/?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);opening(p)
        for _ in range(2):click(p,task(p))
        legacy=p.evaluate(STATE);assert legacy['step']==2 and 'plan' not in legacy
        words=p.evaluate('JSON.stringify(S.items)');p.goto(url+'?lang=lt#a1-unit-u34');ready(p);p.locator('#a1-practice').wait_for(state='visible');assert p.evaluate(STATE)==legacy;assert p.evaluate('JSON.stringify(S.items)')==words
        expected=p.evaluate("s=>WordamiUnitApplicationContent.find(t=>t.id==='unit-u34').build(s.variant)[2].answer",legacy);assert task(p)['answer']==expected
        p.reload();ready(p);assert p.evaluate(STATE)==legacy;rows.append(dict(case='real-legacy-partial-visit-survives-update-and-reload',passed=True));c.close()
        # Both all-zero and all-one plans repeat reading meanings; the old complement shortcut must fail.
        for bit in [0,1]:
            c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate('b=>Math.random=()=>b?0.8:0.2',bit);opening(p);visit=p.evaluate(STATE);assert visit['plan']==[bit]*4
            initialWords=p.evaluate('JSON.stringify(S.items)');read_answers=[]
            for _ in range(2):q=task(p);read_answers.append(q['answer']);click(p,q)
            before=p.evaluate(STATE);p.reload();ready(p);p.locator('#a1-practice').wait_for(state='visible');assert p.evaluate(STATE)==before
            d=p.locator('#a1-practice')
            for i in range(2):
                q=task(p);assert q['answer']==read_answers[i];assert all(x.is_disabled() for x in d.locator('[data-topic-choice]').all());d.get_by_role('button',name='Play recording',exact=True).click();p.wait_for_function("[...document.querySelectorAll('#a1-practice [data-topic-choice]')].every(b=>!b.disabled)",timeout=20000)
                if i==0:
                    opposite=next(o['value'] for o in q['options'] if o['value']!=read_answers[i]);d.locator('[data-topic-choice="'+opposite+'"]').click();assert 'Try again' in d.inner_text() and p.evaluate(STATE)['step']==2
                click(p,q)
            for _ in range(2):
                q=task(p);text=p.evaluate("k=>BYID[WordamiUnitApplicationContent.find(t=>t.id==='unit-u34').sources[k].cardId].lt",q['accept'][0]);d.locator('input[aria-label="Your Lithuanian reply"]').fill(text);d.get_by_role('button',name='Check reply',exact=True).click()
            assert p.evaluate(STATE)['step']==6 and 'spoken reply' in d.inner_text().lower()
            assert not p.evaluate("WordamiActivities.status('a1.unit-u34-speaking').finished")
            assert p.evaluate('JSON.stringify(S.items)')==initialWords
            p.screenshot(path=str(OUT/f'completed-plan-{bit}-speaking-pending.png'));rows.append(dict(case='actual-new-plan-playback-negative-writing-and-pending-speaking',plan=visit['plan'],passed=True));c.close()
        assert not errors,errors;b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,limits=['All640source allocations plus two actual six-task authored visits; not a learner comprehension score.','Already saved legacy visits keep their old target allocation to preserve progress.','Three bespoke introductory activities and other languages retain their existing content in this bounded repair.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows),allocations=spec['allocations'])))
if __name__=='__main__':main()
