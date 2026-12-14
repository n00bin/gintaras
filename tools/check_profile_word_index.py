"""Taught canonical/current word forms share stable records; unseen words stay gated."""
import hashlib,http.server,json,threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT,Quiet,RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED
from check_dialogue_context import SETUP
OUT=ROOT/('output/profile-word-index-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
CORE="JSON.stringify({items:S.items,replies:S.replies,lessons:S.lessons,convs:S.convs,checks:S.checks,cando:S.cando,xp:S.xp,logs:reviewLogSince(0)})"
PROFILE="g=>{S.me={g};personalise();return {g,question:BYID['cv3:9'].lt,ready:qcReady('cv3:10o0'),femaleKnown:knownWord('alergiška'),maleKnown:knownWord('alergiškas'),femaleLevel:wordLvl('alergiška'),maleLevel:wordLvl('alergiškas')};}"

def main():
    files=['index.html','sw.js','lang/lt.js','lang/es.js','course-path.js','learning-design.js','lithuanian-dialogue-context.js'];hashes={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files};rows=[]
    old=(ROOT/'output/reference-snapshot-3.166/index.html').read_text(encoding='utf8');new=(ROOT/'index.html').read_text(encoding='utf8')
    for start,end in [('const CAN_LVL=','let canAll=false;'),('const FW=','/* Every answer is logged'),('function grade(','/* Answers are saved')]:assert old[old.index(start):old.index(end)]==new[new.index(start):new.index(end)],start
    for f in ['lang/lt.js','lang/es.js','course-path.js','learning-design.js']:assert (ROOT/f).read_bytes()==(ROOT/'output/reference-snapshot-3.166'/f).read_bytes(),f
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
    try:
      with sync_playwright() as w:
        b=w.chromium.launch(channel='chrome',headless=True);c=b.new_context(service_workers='block');p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner='cv3',id='cv3:10',g='m'));p.evaluate('stopConv()');before=p.evaluate(CORE)
        for g in ['m','f','m','f']:
            got=p.evaluate(PROFILE,g);assert got['ready'] and got['maleKnown'] and (got['femaleKnown'] if g=='f' else True),got
            if g=='f':assert got['femaleLevel']==got['maleLevel']==3 and p.evaluate("knownWord('alkana')&&knownWord('soti')")
            assert p.evaluate(CORE)==before,'Profile word lookup mutated progress or reviews';rows.append(dict(case='taught-profile-switch-rebuilds-current-and-canonical-index',**got,passed=True))
        assert p.evaluate("()=>Object.values(WORD_ITEMS).every(a=>a.length===new Set(a.map(i=>i.id)).size)")
        assert p.evaluate("()=>{const ln=BYID['cv3:9'],was=ln.lt;try{ln.lt+=' bandymozodis';return !qcReady('cv3:10o0');}finally{ln.lt=was;}}"),'Unknown ordinary words must still gate Quick'
        rows.append(dict(case='deduplicated-index-and-ordinary-unknown-negative',passed=True))
        # A form is not taught merely because it is authored in the current profile.
        p.evaluate("S.items={};save();WORD_ITEMS=null")
        for g in ['m','f']:
            got=p.evaluate(PROFILE,g);assert not got['ready'] and not got['femaleKnown'] and not got['maleKnown'],got;rows.append(dict(case='fresh-unseen-both-profiles-stay-gated',**got,passed=True))
        p.evaluate("()=>{S.me={g:'f'};personalise();S.items['u15b-1:4']={seen:true,intro:1,lvl:2,st:2,ok:3,bad:0,due:Date.now()+86400000};WORD_ITEMS=null;}")
        assert p.evaluate("knownWord('alergiška')&&knownWord('alergiškas')&&wordLvl('alergiška')===2&&wordLvl('alergiškas')===2&&!knownWord('bandymozodis')&&!qcReady('cv3:10o0')")
        rows.append(dict(case='one-taught-card-shared-level-does-not-prepare-rest-of-question',passed=True));c.close()
        # Reach the formerly held-out card through actual Quick UI, preserving the existing assistance boundary.
        for helped in [False,True]:
            c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=lt');ready(p);p.evaluate(FOUNDATIONS_SEED);p.evaluate(SETUP,dict(owner='cv3',id='cv3:10o0',g='f',quick=True));p.locator('#cin').wait_for();assert p.evaluate("CV.card.id==='cv3:10o0'&&CV.card.they.lt==='Ar jūs alergiška?'")
            before=p.evaluate(CORE)
            if helped:p.locator('[data-prompt]').click()
            p.locator('#cin').fill('Taip. Aš alergiška riešutams.');p.locator('#btn-check').click();p.wait_for_function('CV.played.length>0')
            assert p.evaluate('CV.graded===1&&CV.right==='+('0' if helped else '1'))
            if helped:assert p.evaluate("S.replies['cv3:10o0'].lvl<=3")
            else:assert p.evaluate("S.replies['cv3:10o0'].lvl===4")
            state=p.evaluate(CORE);p.reload();ready(p);assert p.evaluate(CORE)==state
            rows.append(dict(case='actual-female-quick-answer-and-reload',helped=helped,passed=True));c.close()
        # Spanish uses the same lookup; current/original forms must be indexed without changing its course.
        c=b.new_context(service_workers='block');p=c.new_page();p.goto(url+'?lang=es');ready(p)
        for g in ['m','f']:
            p.evaluate("g=>{S.me={g};personalise();for(const i of ITEMS)S.items[i.id]={seen:true,intro:1,lvl:2,st:2};WORD_ITEMS=null;wordLvl('');}",g)
            assert p.evaluate("ITEMS.every(i=>ltWords(i.lt).every(w=>WORD_ITEMS[w]?.includes(i)))")
            rows.append(dict(case='spanish-current-word-index-coverage',g=g,passed=True))
        assert not errors,errors;c.close();b.close()
    finally:s.shutdown()
    assert hashes=={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
    (OUT/'verification.json').write_text(json.dumps(dict(passed=True,sources_sha256=hashes,cases=rows,protected_memory_and_course_sources=True,limits=['Synthetic taught/unseen fixtures and real Quick UI; word-form lookup is not an independent language-performance score.']),indent=2)+'\n',encoding='utf8');print(json.dumps(dict(passed=True,cases=len(rows))))

if __name__=='__main__':main()
