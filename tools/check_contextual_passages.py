"""Exercise bounded contextual retrieval without changing course identity or FSRS calculations."""
import hashlib,http.server,json,re,subprocess,threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
from check_reference_navigation import ready
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'output/contextual-passages-3.141';OUT.mkdir(exist_ok=True,parents=True)
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
def submit(p):
    p.wait_for_function('Date.now()-Math.max(Q.shownAt||0,Q.footAt||0)>=410')
    p.locator('#btn-check').click()
INSTALL="""arg=>{
 const source=BYID[arg.id],it=arg.noGap?{...source,lt:'Jonas Jonas Jonas Jonas Jonas Jonas Jonas Jonas Jonas Jonas Jonas Jonas',en:'Jonas'}:source;
 S.sound=false;S.autoNext=false;spkPrefSet(arg.guided?{mode:'aloud',notNow:null}:{notNow:today()});
 const base={seen:true,intro:1,lvl:arg.fresh?0:3,ok:0,bad:0,st:3,ivl:7,due:Date.now()-86400000,fs:{s:7,d:4,t:Date.now()-86400000*7}};
 S.items[it.id]=base;save();
 if(arg.guided){S.sayLater=S.sayLater||{};S.sayLater['i:'+it.id]=Date.now();}
 Q={queue:[{type:arg.type||'type',item:it}],idx:0,correct:0,total:1,items:[it],mode:arg.mode||'review',lesson:arg.lessonSpeak?it.unit.lessons.find(l=>l.speak):null,answer:null,startedAt:Date.now(),wrongOnce:{},barPct:0,knownBefore:learned().length,crownsBefore:crownSnap(),place:{right:0,got:{},units:[],i:0,passed:[],need:1,testout:true},boss:{hp:1,max:1},missed:[]};
 openSheet();renderStep();return {item:JSON.stringify(S.items[it.id]),ex:{type:Q.queue[Q.idx].type,method:Q.queue[Q.idx].method,word:Q.queue[Q.idx].word},text:document.querySelector('#stage').innerText};
}"""
def main():
    before=subprocess.check_output(['git','show','HEAD:index.html'],cwd=ROOT).decode('utf8');after=(ROOT/'index.html').read_text(encoding='utf8')
    for start,end in [('const FW=','/* Every answer is logged'),('function grade(','/* Answers are saved'),('function fuzz(','/* A word forgotten')]:
        assert before[before.index(start):before.index(end)]==after[after.index(start):after.index(end)],start
    for f in ['lang/lt.js','lang/es.js','learning-design.js','activity-core.js','skills-content.js']:
        assert subprocess.check_output(['git','show','HEAD:'+f],cwd=ROOT).decode('utf8').replace('\r\n','\n')==(ROOT/f).read_text(encoding='utf8'),f
    scope=json.loads((ROOT/'output/reference-loop-2026-11-29/contextual-passage-scope.json').read_text())['ids'];reports=[]
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True);c=browser.new_context(service_workers='block',viewport={'width':390,'height':844});p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(f'http://127.0.0.1:{server.server_port}/?lang=lt');ready(p)
        assert p.evaluate('ids=>ids.every(id=>BYID[id]&&contextualPassage(BYID[id]))',scope)
        assert p.evaluate("!contextualPassage(ITEMS.find(i=>i.lt==='Gerai, ačiū'))")
        # Every raw full-recall kind is bounded at the final rendering boundary.
        for kind in ['type','dictate','build','gaps','tiles','speak','listen','mc_en_lt','cloze']:
            got=p.evaluate(INSTALL,{'id':'u191a-1:0','type':kind});assert got['ex']['type']=='cloze' and got['ex']['method']=='contextual_gap',got
            assert 'Complete one word in context' in got['text'] and 'Write this in' not in got['text'],got
        reports.append({'raw_kinds_bounded':9})
        # All authored examples offer a valid gap; no source words or IDs changed.
        assert p.evaluate('ids=>ids.every(id=>!!clozePick(BYID[id]))',scope)
        assert p.evaluate("ids=>ids.every(id=>Array.from({length:60},()=>clozePick(BYID[id])).every(g=>!g||BYID[id].lt.split(' ').filter(w=>norm(w)===norm(g.word)).length===1))",scope)
        reports.append({'gap_answers_never_visible_elsewhere':True})
        # Already-built gaps from an older app must be revalidated on actual save/reload/resume.
        p.evaluate(INSTALL,{'id':'u191a-1:3'});initial=p.evaluate("JSON.stringify(S.items['u191a-1:3'])")
        p.evaluate("()=>{const e=Q.queue[Q.idx];e.k=e.item.lt.split(' ').findIndex(w=>norm(w)==='pažadėti');e.word='pažadėti';e.method='contextual_gap';e.passage=true;keepPlace();}")
        p.reload();ready(p);p.evaluate('resumePlace()')
        assert p.evaluate("Q.queue[Q.idx].word!=='pažadėti'")
        assert p.evaluate("JSON.stringify(S.items['u191a-1:3'])")==initial
        reports.append({'legacy_copyable_gap_repaired_on_resume_without_memory_change':True})
        got=p.evaluate(INSTALL,{'id':'u191a-1:0','type':'intro'});assert 'language in context' in got['text'].lower() and 'new word' not in got['text'].lower(),got
        assert not p.locator('#stage details').first.evaluate('(e)=>e.open')
        p.locator('#stage').screenshot(path=str(OUT/'intro-mobile.png'))
        # Correct bounded retrieval uses the same identity and FSRS functions, without full-passage ladder claims.
        got=p.evaluate(INSTALL,{'id':'u191a-1:0'});p.locator('#ans').fill(got['ex']['word']);submit(p)
        assert not errors,errors
        assert p.evaluate("!!localStorage.getItem('gintaras.contextual.v1.lt')"),p.evaluate("({answer:Q.answer,type:Q.queue[Q.idx].type,foot:document.querySelector('#foot').innerText})")
        result=p.evaluate("({r:S.items['u191a-1:0'],recall:Q.recall||0,gaps:Q.contextualGaps,made:Q.madeLt||{},spoke:Q.spkOk||{},evidence:JSON.parse(localStorage.getItem('gintaras.contextual.v1.lt')).items['u191a-1:0']})")
        assert result['r']['lvl']==4 and result['r']['due']>0 and result['r']['st']==3 and result['recall']==0 and result['gaps']==1
        assert not result['made'] and not result['spoke'] and result['evidence']['method']=='contextual_gap'
        reports.append({'bounded_recall_schedules_same_id':True,'no_whole_passage_ladder_or_speaking_claim':True})
        # Opening English help is sticky through a real save/reload/resume and gives no positive scheduling mutation.
        got=p.evaluate(INSTALL,{'id':'u191a-1:0'});p.locator('[data-context-guide] summary').click();p.wait_for_function('Q.queue[Q.idx].helped===true');p.reload();ready(p);p.evaluate('resumePlace()')
        assert p.evaluate('Q.queue[Q.idx].helped===true')
        initial=p.evaluate("JSON.stringify(S.items['u191a-1:0'])");word=p.evaluate('Q.queue[Q.idx].word');p.locator('#ans').fill(word);submit(p);p.evaluate('settleToday()')
        assert p.evaluate("JSON.stringify(S.items['u191a-1:0'])")==initial
        assert 'Completed with help' in p.locator('#foot').inner_text()
        reports.append({'help_survives_resume':True,'assisted_gap_does_not_schedule':True})
        # Both fresh and overdue existing meaning-only fallbacks cannot acquire productive or interval credit.
        for fresh in [True,False]:
            got=p.evaluate(INSTALL,{'id':'u191a-1:0','noGap':True,'fresh':fresh});assert got['ex']['method']=='contextual_meaning',got
            initial=got['item'];p.evaluate('Q.answer=Q.queue[Q.idx].item;reveal(true);settleToday();save()')
            assert p.evaluate("JSON.stringify(S.items['u191a-1:0'])")==initial
            assert p.evaluate('!(Q.recall||0)&&!Q.touched&&!Q.okP&&!Q.madeLt')
        reports.append({'fresh_and_overdue_meaning_fallback_no_credit':True})
        # Raw/legacy assessment cards may be practised but cannot become easier test-out successes.
        for mode in ['place','check']:
            got=p.evaluate(INSTALL,{'id':'u191a-1:0','mode':mode});initial=got['item'];p.locator('#ans').fill(got['ex']['word']);submit(p)
            assert p.evaluate('Q.place.right===0&&Q.boss.hp===1&&Q.correct===0')
            assert p.evaluate("JSON.stringify(S.items['u191a-1:0'])")==initial
        reports.append({'injected_assessment_cannot_earn_credit':True})
        # Speaking intent stays spoken, with the source visible; self-check is not scheduled recall.
        got=p.evaluate(INSTALL,{'id':'u191a-1:0','type':'speak','mode':'later','guided':True});initial=got['item']
        assert got['ex']['type']=='speak' and got['ex']['method']=='contextual_read_aloud',got
        assert 'Read the reply aloud' in got['text'] and 'Complete one word' not in got['text']
        assert 'No recording is made in this mode.' in got['text'] and 'record yourself' not in got['text']
        assert p.evaluate("document.querySelector('#stage .lt').textContent===BYID['u191a-1:0'].lt")
        p.locator('#stage').screenshot(path=str(OUT/'guided-reading-mobile.png'))
        p.locator('[data-rate=good]').click(timeout=30000)
        assert p.evaluate("!S.sayLater['i:u191a-1:0']&&!!Q.spkSelfOk['u191a-1:0']&&!Q.spkOk&&!Q.recall")
        assert p.evaluate("JSON.stringify(S.items['u191a-1:0'])")==initial
        got=p.evaluate(INSTALL,{'id':'u191a-1:0','type':'speak','mode':'lesson','guided':True,'lessonSpeak':True});assert got['ex']['method']=='contextual_read_aloud'
        reports.append({'say_it_later_and_speaking_lesson_remain_spoken':True,'aloud_self_check_no_interval_credit':True})
        # No English source guide is visible by default on the actual contextual exercise.
        p.evaluate(INSTALL,{'id':'u191a-1:0'});assert not p.locator('[data-context-guide]').evaluate('(e)=>e.open');p.locator('#stage').screenshot(path=str(OUT/'gap-mobile.png'))
        assert not errors,errors;c.close()
        c=browser.new_context(service_workers='block');p=c.new_page();p.goto(f'http://127.0.0.1:{server.server_port}/?lang=es');ready(p)
        assert p.evaluate('ITEMS.every(i=>!contextualPassage(i))');c.close();browser.close()
        reports.append({'spanish_unchanged':True,'fsrs_grade_fuzz_and_course_sources_byte_preserved':True,'page_errors':errors})
    finally:server.shutdown()
    (OUT/'verification.json').write_text(json.dumps({'passed':True,'scope':len(scope),'checks':reports},indent=2)+'\n',encoding='utf8');print(json.dumps(reports,indent=2))
if __name__=='__main__':main()
