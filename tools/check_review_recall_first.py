"""3.199 answer-hidden review retrieval.

Checks that word reviews and the earlier words mixed into lessons start each word with recall (typed or said from the
English, a gap, or for a well-known word written from the audio) instead of letter tiles, word banks, missing letters or
choices. Also checks that listening owed and the "What did they say?" clip never play a word before its own card, that
optional help and older saved reviews keep their no-credit / recall-first rules, and that normal grading still moves the
memory schedule. Writes output/review-recall-first-3.201/verification.json.
"""
from pathlib import Path
import sys, json, hashlib, http.server, threading
from functools import partial
from playwright.sync_api import sync_playwright

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / 'tools'))
from check_moving_shopping_context import Quiet, ready, FOUNDATIONS_SEED

O = R / 'output/review-recall-first-3.230'
O.mkdir(parents=True, exist_ok=True)
FILES = ['index.html', 'sw.js', 'lang/lt.js', 'lang/es.js', 'course-path.js', 'learning-design.js', 'activity-core.js']
H = lambda: {f: hashlib.sha256((R / f).read_bytes()).hexdigest() for f in FILES}
hashes = H()
rep = dict(build=None, source_sha256=hashes, sweeps=[], ui=[], stuck=[], legacy_resume=[], lesson_warmups=[], errors=[])

# Ladder states a reviewed word can be in. The first two used to be drawn as letter tiles / word banks, the last two
# (a word that lapsed to level 0, a word seen but never graded) as tiles, missing letters or choices.
STATES = [
    dict(lvl=1, st=0, ok=1, bad=0, ivl=1),
    dict(lvl=1, st=1, ok=2, bad=0, ivl=1),
    dict(lvl=2, st=1, ok=3, bad=0, ivl=3),
    dict(lvl=3, st=2, ok=6, bad=0, ivl=7),
    dict(lvl=5, st=3, ok=10, bad=0, ivl=30, recD='2026-11-01'),
    dict(lvl=4, ok=8, bad=0, ivl=30),
    dict(lvl=0, ok=1, bad=2, lapse=1, ivl=0),
    dict(lvl=0, ok=0, bad=0, ivl=0),
]

SETUP = r"""a=>{const now=Date.now();S.sound=true;S.autoNext=false;S.warmLast=[];S.seenVersion=APP_VERSION;spkPrefSet({mode:'mic',notNow:null});
 for(const i of ITEMS)S.items[i.id]={seen:true,intro:1,lvl:5,st:3,ok:10,bad:0,ivl:30,due:now+30*864e5,up:today(),prodD:today(),warmD:today()};
 const ls=COURSE.filter(u=>a.units.includes(u.id)).flatMap(u=>u.lessons.filter(l=>!l.speak));ls.forEach(l=>S.lessons[l.id]=1);S.lessonsDone=10;
 window.__rv={items:ls.flatMap(l=>l.items).filter(i=>!contextualPassage(i)).slice(0,a.n),lessons:ls.map(l=>l.id)};save();renderAll();
 window.__say=[];const o=say;say=function(...x){__say.push({id:x[0]?.id,text:x[0]?.lt,card:Q?.queue[Q.idx]?.type});return o(...x);};
 return __rv.items.map(i=>({id:i.id,lt:i.lt,en:i.en}));}"""

# Build many review sessions with seeded randomness and record each word's first card, plus what the 3.198 selection
# (typesFor, with choices added for level 3+) would have drawn for the same words.
SWEEP = r"""a=>{const now=Date.now(),its=__rv.items,out={runs:0,first:{},legacy:{},owedInSession:0,hearEarly:0,dictLow:0,owedDictCold:0,bad:[]};
 const recallOk=(e,step,rb)=>e.type==='type'||e.type==='cloze'||e.type==='speak'||e.type==='dictate'&&step>=2&&rb;
 for(let seed=1;seed<=a.runs;seed++){let x=seed*7919%233280;Math.random=()=>{x=(x*9301+49297)%233280;return x/233280;};
  its.forEach((it,k)=>{S.items[it.id]=Object.assign({seen:true,intro:1,due:now-864e5,up:'2000-01-01',fs:{s:3,d:5,t:now-3*864e5,day:'2000-01-01'}},a.states[(k+seed)%a.states.length]);});
  const st=k=>a.states[(k+seed)%a.states.length];
  const extra=ITEMS.filter(i=>!its.includes(i)&&i.unit===its[0].unit).slice(0,2);extra.forEach(i=>{S.items[i.id]=Object.assign({},S.items[i.id],{lvl:4,st:undefined,recD:undefined,ivl:30,due:now+30*864e5});});S.listenDebt=its.slice(0,3).concat(extra).map(i=>i.id);
  const steps={},rb={};its.forEach(it=>{steps[it.id]=rec(it.id).lvl>0?ladderStep(it):0;rb[it.id]=recalledBefore(it);
   const old=exFor(it,rec(it.id).lvl>=3?typesFor(it).concat(['mc_lt_en',canListen()?'dictate':'type']):typesFor(it)).type;out.legacy[old]=(out.legacy[old]||0)+1;});
  try{localStorage.removeItem(RESKEY);}catch(e){}startReview(false);if(!Q){out.bad.push({seed,why:'no session'});continue;}out.runs++;
  const q=Q.queue,seen=new Set(),inSession=new Set(q.map(e=>e.item&&e.item.id).filter(Boolean));
  q.forEach((e,k)=>{if(e.owed&&e.type==='dictate'&&!recalledBefore(e.item)&&rec(e.item.id).prodD!==today()){out.owedDictCold++;out.bad.push({seed,owed:e.item.id,k,r:structuredClone(rec(e.item.id)),inIts:its.includes(e.item),queue:q.map(x=>[x.type,x.item&&x.item.id,!!x.owed])});}if(e.owed&&inSession.has(e.item.id)&&q.some(o=>o!==e&&o.item===e.item&&!o.owed))out.owedInSession++;
   if(e.type==='hear'){const ws=new Set(ltWords(e.line.lt));if(q.slice(k+1).some(o=>o.item&&!STEPLESS[o.type]&&ltWords(o.item.lt).some(w=>ws.has(w))))out.hearEarly++;}
   if(!e.item||STEPLESS[e.type]||e.owed)return;const id=e.item.id;
   if(e.type==='dictate'&&steps[id]!=null&&(steps[id]<2||!rb[id])&&!e.retry)out.dictLow++;
   if(seen.has(id))return;seen.add(id);const key=e.type+(e.passage?':passage':'');out.first[key]=(out.first[key]||0)+1;
   if(!e.passage&&!e.functionReady&&!recallOk(e,steps[id]??0,rb[id]))out.bad.push({seed,id,type:e.type,step:steps[id],state:st(its.indexOf(e.item))});});
  Q=null;$('#sheet').hidden=true;document.body.style.overflow='';try{localStorage.removeItem(RESKEY);}catch(e){}}
 return out;}"""

# Read what a learner sees on each card before answering, then answer it correctly.
SNAP = r"""()=>{const e=Q.queue[Q.idx];return {idx:Q.idx,type:e.type,id:e.item?.id,lt:e.item?.lt,word:e.word||null,helped:!!e.helped,
 visible:document.querySelector('#stage').innerText,say:__say.filter(s=>s.card===e.type&&s.id===e.item?.id).length}}"""


def visible_answer(snap):
    """True when the card's own answer is on screen before an attempt."""
    if not snap.get('lt'):
        return False
    text = snap['visible']
    target = snap['word'] if snap['type'] == 'cloze' else snap['lt']
    clean = lambda t: ''.join(c for c in t.lower() if c.isalpha() or c == ' ')
    return clean(target).strip() != '' and clean(target).strip() in clean(text)


def advance(p):
    """Press Continue once the result can be left, and wait for the next card (or the end)."""
    idx = p.evaluate('Q?Q.idx:-1')
    for _ in range(12):
        p.wait_for_timeout(400)
        if p.locator('#sheet').is_hidden() or not p.evaluate('!!Q') or p.evaluate('Q.idx') != idx:
            return
        if p.locator('#btn-check').is_enabled():
            p.locator('#btn-check').click()


srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(R)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{srv.server_port}/'
try:
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)

        def page(lang, vw=390, vh=844):
            c = b.new_context(service_workers='block', viewport={'width': vw, 'height': vh})
            p = c.new_page()
            p.on('pageerror', lambda e: rep['errors'].append(str(e)))
            p.goto(url + '?lang=' + lang)
            ready(p)
            if lang == 'lt':
                p.evaluate(FOUNDATIONS_SEED)
            return c, p

        # 1. Seeded queue sweep, Lithuanian and Spanish
        for lang, units, runs in [('lt', ['u1', 'u2'], 120), ('es', ['u1', 'u2'], 60)]:
            c, p = page(lang)
            if rep['build'] is None:
                rep['build'] = p.evaluate("APP_RELEASE+'/'+APP_VERSION")
            items = p.evaluate(SETUP, dict(units=units, n=9))
            out = p.evaluate(SWEEP, dict(runs=runs, states=STATES))
            out.update(lang=lang, items=len(items))
            rep['sweeps'].append(out)
            assert out['runs'] >= runs * 0.9, out
            assert not out['bad'], out['bad'][:5]
            assert out['owedInSession'] == 0 and out['hearEarly'] == 0 and out['dictLow'] == 0 and out['owedDictCold'] == 0, out
            assert out['first'].get('dictate', 0) > 0, out['first']  # still used for words recalled before
            assert not any(k.split(':')[0] in ('build', 'tiles', 'gaps', 'mc_en_lt', 'mc_lt_en', 'listen') for k in out['first']), out['first']
            c.close()

        # 2. Real review at phone sizes: every card before its answer, then a correct answer and its memory change
        for vw, vh in [(320, 568), (390, 844)]:
            c, p = page('lt', vw, vh)
            items = p.evaluate(SETUP, dict(units=['u1'], n=6))
            p.evaluate("""s=>{const now=Date.now();__rv.items.forEach(it=>{S.items[it.id]=Object.assign({seen:true,intro:1,due:now-864e5,up:'2000-01-01',fs:{s:1,d:5,t:now-864e5,day:'2000-01-01'}},s);});S.listenDebt=[];save();Math.random=(()=>{let x=11;return()=>{x=(x*9301+49297)%233280;return x/233280;};})();}""", STATES[0])
            p.evaluate("showView('practice');renderPractice()")
            p.locator('#btn-review').click()
            p.wait_for_timeout(300)
            row = dict(viewport=[vw, vh], cards=[])
            for n in range(14):
                if p.locator('#sheet').is_hidden():
                    break
                p.wait_for_timeout(700)
                snap = p.evaluate(SNAP)
                if snap['type'] in ('revtip', 'intro', 'tip', 'maketip', 'spkask'):
                    row['cards'].append(dict(type=snap['type']))
                    if snap['type'] == 'spkask':
                        p.locator('[data-sm="later"]').click()
                    else:
                        p.locator('#btn-check').click()
                    continue
                leak = visible_answer(snap)
                before = p.evaluate('id=>structuredClone(S.items[id])', snap['id']) if snap['id'] else None
                entry = dict(type=snap['type'], id=snap['id'], answer_visible_before=leak, audio_before=snap['say'],
                             generic_letter_tip=(snap['type'] != 'type' or p.evaluate('LANG.dblTip') in snap['visible']))
                if n < 3 or snap['type'] != 'match':
                    p.screenshot(path=str(O / f"review-{vw}-{n}-{snap['type']}.png"))
                if snap['type'] in ('type', 'cloze', 'dictate'):
                    p.locator('#ans').fill(snap['word'] if snap['type'] == 'cloze' else snap['lt'])
                    p.locator('#btn-check').click()
                    p.wait_for_timeout(350)
                    after = p.evaluate('id=>structuredClone(S.items[id])', snap['id'])
                    entry.update(feedback=p.locator('#foot').inner_text()[:160], level=[before.get('lvl'), after.get('lvl')],
                                 memory_advanced=before.get('fs') != after.get('fs'))
                    advance(p)
                elif snap['type'] == 'speak':
                    entry.update(note='speaking card: recall hidden check only')
                    row['cards'].append(entry)
                    break
                else:
                    row['cards'].append(entry)
                    break
                row['cards'].append(entry)
                assert not leak and (snap['type'] == 'dictate' or snap['say'] == 0) and entry['generic_letter_tip'], entry
            rep['ui'].append(row)
            graded = [x for x in row['cards'] if 'memory_advanced' in x]
            assert graded and all(x['memory_advanced'] and x['level'][1] > x['level'][0] for x in graded), row
            assert not any(x.get('type') in ('build', 'tiles', 'gaps', 'mc_en_lt', 'mc_lt_en', 'listen') for x in row['cards']), row
            c.close()

        # 3. Optional help: Stuck? shows the letters, earns no memory credit, and the word comes back to type
        c, p = page('lt')
        p.evaluate(SETUP, dict(units=['u1'], n=6))
        p.evaluate("""s=>{const now=Date.now();__rv.items.forEach(it=>{S.items[it.id]=Object.assign({seen:true,intro:1,due:now-864e5,up:'2000-01-01',fs:{s:1,d:5,t:now-864e5,day:'2000-01-01'}},s);});S.listenDebt=[];save();Math.random=(()=>{let x=5;return()=>{x=(x*9301+49297)%233280;return x/233280;};})();}""", STATES[0])
        p.evaluate("startReview(false)")
        p.wait_for_timeout(300)
        for _ in range(4):
            if p.evaluate("Q.queue[Q.idx].type") == 'type' and p.locator('#showletters').count():
                break
            p.locator('#btn-check').click()
            p.wait_for_timeout(300)
        snap = p.evaluate(SNAP)
        assert snap['type'] == 'type' and not visible_answer(snap), snap
        before = p.evaluate('id=>structuredClone(S.items[id])', snap['id'])
        p.locator('#showletters').click()
        p.wait_for_timeout(300)
        helped = p.evaluate("({type:Q.queue[Q.idx].type,helped:!!Q.queue[Q.idx].helped,easy:!!Q.queue[Q.idx].easy})")
        p.evaluate("(lt)=>{Q.answer=lt.replace(/[?!.,¿¡]/g,'').toLowerCase();}", snap['lt']) if helped['type'] == 'tiles' else p.evaluate(
            "(lt)=>{Q.answer=lt;}", snap['lt'])
        p.evaluate("check()")
        p.wait_for_timeout(300)
        after = p.evaluate('id=>structuredClone(S.items[id])', snap['id'])
        title = p.locator('#fb-title').inner_text()
        back = p.evaluate("id=>Q.queue.slice(Q.idx+1).filter(e=>e.item&&e.item.id===id).map(e=>({type:e.type,retry:!!e.retry}))", snap['id'])
        rep['stuck'].append(dict(id=snap['id'], card=helped, title=title, memory_unchanged=before.get('fs') == after.get('fs') and before.get('lvl') == after.get('lvl'), comes_back=back))
        assert helped['helped'] and helped['type'] in ('tiles', 'build') and title == 'Nearly', rep['stuck']
        assert before.get('fs') == after.get('fs') and before.get('lvl') == after.get('lvl'), rep['stuck']
        assert any(x['type'] == 'type' and x['retry'] for x in back), rep['stuck']
        c.close()

        # 4. A review saved by an older version with tiles/word-bank/choice cards resumes as recall
        c, p = page('lt')
        items = p.evaluate(SETUP, dict(units=['u1'], n=6))
        p.evaluate("""s=>{const now=Date.now();__rv.items.forEach(it=>{S.items[it.id]=Object.assign({seen:true,intro:1,due:now-864e5,up:'2000-01-01'},s);});save();
          const ids=__rv.items.map(i=>i.id),one=__rv.items.find(i=>i.lt.split(' ').length<2),many=__rv.items.find(i=>i.lt.split(' ').length>=2)||__rv.items[1];
          const queue=[{type:'revtip',n:3,due:3,x:0,wait:0,missCount:0},{type:'tiles',item:one.id},{type:'build',item:many.id},{type:'mc_en_lt',item:ids[2]},{type:'gaps',item:ids[3]}];
          localStorage.setItem(RESKEY,JSON.stringify({at:Date.now(),mode:'review',idx:1,correct:0,total:4,items:ids,wrongOnce:{},queue,startedAt:Date.now()}));}""", STATES[0])
        seen = []
        p.evaluate("resumePlace()")
        p.wait_for_timeout(300)
        for _ in range(6):
            snap = p.evaluate(SNAP)
            filler = p.evaluate("(()=>{const e=Q.queue[Q.idx];return !!(e.extra&&e.force);})()")
            seen.append(dict(type=snap['type'], id=snap['id'], answer_visible_before=visible_answer(snap), filler=filler,
                             asked_later=p.evaluate("id=>Q.queue.slice(Q.idx+1).some(e=>e.item&&e.item.id===id)", snap['id'])))
            if filler:
                p.evaluate("check===check&&(Q.answer=Q.queue[Q.idx].item)");p.evaluate('check()');p.wait_for_timeout(250);advance(p);continue
            if snap['type'] not in ('type', 'cloze'):
                break
            p.locator('#ans').fill(snap['word'] if snap['type'] == 'cloze' else snap['lt'])
            p.locator('#btn-check').click()
            p.wait_for_timeout(250)
            advance(p)
            if p.locator('#sheet').is_hidden():
                break
        rep['legacy_resume'] = seen
        # the saved tile/word-bank/choice cards all come back as recall; an in-between filler card may show the meaning of a
        # word that this review does not ask (it gives away no answer still to come)
        own = [x for x in seen if not x['filler']]
        assert len(own) >= 4 and all(x['type'] in ('type', 'cloze') and not x['answer_visible_before'] for x in own), seen
        assert all(not x['asked_later'] and x['id'] not in [i['id'] for i in items] for x in seen if x['filler']), seen
        c.close()

        # 5. Earlier words mixed into a lesson (warm-ups) start with recall too
        c, p = page('lt')
        p.evaluate(SETUP, dict(units=['u1'], n=40))
        res = p.evaluate("""s=>{const now=Date.now(),u=COURSE.find(u=>u.id==='u1'),ls=u.lessons.filter(l=>!l.speak),out=[];
          for(let k=1;k<Math.min(ls.length,6);k++){const prev=ls[k-1],l=ls[k];for(const i of ITEMS)S.items[i.id]={seen:true,intro:1,lvl:5,st:3,ok:10,bad:0,ivl:30,due:now+30*864e5,up:today(),prodD:today(),warmD:today()};
            prev.items.forEach(i=>{S.items[i.id]=Object.assign({seen:true,intro:1,due:now+864e5,up:'2000-01-01',at:now-864e5,recAt:now-864e5},s);});
            l.items.forEach(i=>{delete S.items[i.id];});delete S.lessons[l.id];S.warmLast=[];
            Q=null;try{localStorage.removeItem(RESKEY);}catch(e){}startLesson(l);if(!Q)continue;
            const mixed=Q.queue.filter(e=>e.mixed&&e.item);out.push({lesson:l.id,mixed:mixed.map(e=>({id:e.item.id,type:e.type,warm:!!e.warm}))});
            Q=null;$('#sheet').hidden=true;}return out;}""", STATES[0])
        rep['lesson_warmups'] = res
        assert res and any(r['mixed'] for r in res), res
        assert all(m['type'] in ('type', 'cloze') for r in res for m in r['mixed']), res
        c.close()

        # 6. (3.200) A shorter word is asked before a phrase that contains it (Labas before Labas rytas): the phrase's result
        #    shows and plays the word. Cards are walked in the order they would be drawn.
        c, p = page('lt')
        p.evaluate(SETUP, dict(units=['u1'], n=4))
        sib = p.evaluate(r"""a=>{const now=Date.now(),words=i=>ltWords(i.lt),pool=ITEMS.filter(i=>taught(i)&&!contextualPassage(i)),pairs=[];
          for(const A of pool)for(const B of pool){if(A===B||words(A).length>=words(B).length)continue;const s=new Set(words(B));if(words(A).every(w=>s.has(w)))pairs.push([A,B]);}
          const picked=[];for(const [A,B] of pairs){if(picked.length>=4)break;if(!picked.some(([x,y])=>[x,y].some(i=>i===A||i===B)))picked.push([A,B]);}
          const its=picked.flat(),out={pairs:picked.map(([A,B])=>[A.lt,B.lt]),runs:0,late:[],clozes:0,echo:[]};
          for(let seed=1;seed<=a.runs;seed++){let x=seed*104729%233280;Math.random=()=>{x=(x*9301+49297)%233280;return x/233280;};
            for(const i of ITEMS)S.items[i.id]={seen:true,intro:1,lvl:5,st:3,ok:10,bad:0,ivl:30,due:now+30*864e5,up:today(),prodD:today(),warmD:today()};
            its.forEach(i=>{S.items[i.id]={seen:true,intro:1,lvl:1+seed%3,st:seed%3,ok:2,bad:0,ivl:1,due:now-864e5,up:'2000-01-01',fs:{s:2,d:5,t:now-2*864e5,day:'2000-01-01'}};});
            S.listenDebt=[];try{localStorage.removeItem(RESKEY);}catch(e){}startReview(false);if(!Q)continue;out.runs++;const order=[];
            for(let k=0;k<Q.queue.length;k++){Q.idx=k;for(let n=0;n<25&&settleCard();n++);const e=Q.queue[Q.idx];if(e&&e.item&&!STEPLESS[e.type]){
              if(e.type==='cloze'&&e.word){out.clozes++;if(order.some(x=>x!==e.item&&ltWords(x.lt).length===1&&norm(x.lt.replace(/[.,!?]/g,''))===norm(e.word)))out.echo.push({seed,phrase:e.item.lt,gap:e.word});}
              order.push(e.item);}}
            picked.forEach(([A,B])=>{const a1=order.indexOf(A),b1=order.indexOf(B);if(a1>=0&&b1>=0&&b1<a1)out.late.push({seed,word:A.lt,phrase:B.lt,word_at:a1,phrase_at:b1});});
            Q=null;$('#sheet').hidden=true;document.body.style.overflow='';}
          try{localStorage.removeItem(RESKEY);}catch(e){}return out;}""", dict(runs=40))
        rep['sibling_order'] = sib
        assert sib['runs'] >= 36 and len(sib['pairs']) >= 2 and not sib['late'], sib
        # (3.201) and the phrase's gap is never the word just asked on its own (Kiek?, then ___ kainuoja?)
        assert sib['clozes'] > 0 and not sib['echo'], sib

        # 11. (3.201) After "Too hard?", no choice is a word the review still has to ask; help that can't come back says so
        rows = p.evaluate(r"""()=>{const now=Date.now(),its=COURSE.find(u=>u.id==='u1').lessons.filter(l=>!l.speak).flatMap(l=>l.items).filter(i=>!contextualPassage(i)).slice(0,12),out={};
          its.forEach(i=>{S.items[i.id]={seen:true,intro:1,lvl:3,st:2,ok:6,bad:0,ivl:7,due:now-864e5,up:'2000-01-01',fs:{s:7,d:5,t:now-7*864e5,day:'2000-01-01'}};});
          try{localStorage.removeItem(RESKEY);}catch(e){}startReview(false);const A=its.find(i=>ltWords(i.lt).length===1&&hearable(i))||its[0];
          Q.queue=[{type:'listen',item:A,easy:true}].concat(its.filter(i=>i!==A).map(i=>({type:'type',item:i})));Q.idx=0;renderStep();
          const later=new Set(its.filter(i=>i!==A).map(i=>i.en));out.choices=[...document.querySelectorAll('#stage .opt .ot > span')].map(s=>s.textContent);out.later_in_choices=out.choices.filter(c=>later.has(c));
          Q.queue=[{type:'type',item:A}];Q.idx=0;renderStep();document.querySelector('#showletters').click();Q.answer=A.lt.replace(/[?!.,¿¡]/g,'').toLowerCase();check();out.last_help=document.querySelector('#fb-ans').innerText;
          Q=null;$('#sheet').hidden=true;return out;}""")
        rep['help_and_choices'] = rows
        assert len(rows['choices']) >= 3 and not rows['later_in_choices'], rows
        assert 'next review' in rows['last_help'] and 'in a moment' not in rows['last_help'], rows
        c.close()

        # 7. (3.200) "Too hard?" on a write-from-audio card is help, as Stuck? is: Nearly, no memory credit, comes back
        c, p = page('lt', 320, 568)
        p.evaluate(SETUP, dict(units=['u1'], n=6))
        p.evaluate("""s=>{const now=Date.now();__rv.items.forEach(it=>{S.items[it.id]=Object.assign({seen:true,intro:1,due:now-864e5,up:'2000-01-01',fs:{s:20,d:4,t:now-20*864e5,day:'2000-01-01'}},s);});S.listenDebt=[];save();}""", STATES[4])
        p.evaluate("startReview(false)")
        p.wait_for_timeout(300)
        if p.evaluate("Q.queue[Q.idx].type") == 'revtip':
            p.locator('#btn-check').click()
            p.wait_for_timeout(300)
        p.evaluate("()=>{const it=__rv.items.find(i=>ltWords(i.lt).length===1&&hearable(i))||Q.queue[Q.idx].item;Q.queue=Q.queue.filter((e,k)=>k<Q.idx||e.item!==it);Q.queue.splice(Q.idx,0,{type:'dictate',item:it});renderStep();}")
        p.wait_for_timeout(500)
        bar = p.evaluate("document.querySelector('#btn-check').parentElement.getBoundingClientRect().top")
        easy = p.evaluate("(()=>{const r=document.querySelector('#toeasy').getBoundingClientRect();return {top:r.top,bottom:r.bottom}})()")
        p.screenshot(path=str(O / 'dictate-help-320.png'))
        p.locator('#toeasy').click()
        p.wait_for_timeout(300)
        it = p.evaluate("Q.queue[Q.idx].item.id")
        before = p.evaluate('id=>structuredClone(S.items[id])', it)
        label = p.evaluate("document.querySelector('#stage .eyebrow')?.innerText||''")
        p.evaluate("Q.answer=Q.queue[Q.idx].item;check()")
        p.wait_for_timeout(300)
        after = p.evaluate('id=>structuredClone(S.items[id])', it)
        back = p.evaluate("id=>Q.queue.slice(Q.idx+1).filter(e=>e.item&&e.item.id===id).map(e=>({type:e.type,retry:!!e.retry}))", it)
        too = dict(help_link_visible=easy['bottom'] <= bar and easy['top'] >= 0, link=easy, bar_top=bar, label=label,
                   title=p.locator('#fb-title').inner_text(), memory_unchanged=before.get('fs') == after.get('fs') and before.get('lvl') == after.get('lvl'), comes_back=back)
        rep['too_hard'] = too
        assert too['help_link_visible'] and too['title'] == 'Nearly' and too['memory_unchanged'] and any(x['retry'] for x in back) and 'with help' in label.lower(), too
        c.close()

        # 8. (3.200) Stuck? is in view at 320x568 without scrolling
        c, p = page('lt', 320, 568)
        p.evaluate(SETUP, dict(units=['u1'], n=6))
        p.evaluate("""s=>{const now=Date.now();__rv.items.forEach(it=>{S.items[it.id]=Object.assign({seen:true,intro:1,due:now-864e5,up:'2000-01-01'},s);});S.listenDebt=[];save();}""", STATES[0])
        p.evaluate("startReview(false)")
        p.wait_for_timeout(300)
        vis = []
        for _ in range(8):
            t = p.evaluate("Q.queue[Q.idx].type")
            if t == 'type' and p.locator('#showletters').count():
                r = p.evaluate("(()=>{const r=document.querySelector('#showletters').getBoundingClientRect(),b=document.querySelector('#btn-check').parentElement.getBoundingClientRect().top;return {top:r.top,bottom:r.bottom,bar:b}})()")
                vis.append(r)
                p.screenshot(path=str(O / f'stuck-visible-320-{len(vis)}.png'))
                p.locator('#ans').fill(p.evaluate("Q.queue[Q.idx].item.lt"))
                p.locator('#btn-check').click()
                p.wait_for_timeout(300)
                advance(p)
            else:
                p.locator('#btn-check').click()
                p.wait_for_timeout(300)
            if p.locator('#sheet').is_hidden() or len(vis) >= 3:
                break
        rep['stuck_visible_320'] = vis
        assert vis and all(v['bottom'] <= v['bar'] and v['top'] >= 0 for v in vis), vis
        c.close()

        # 9. (3.200; French left the list when its course was built) Four planned languages are listed as coming soon with estimates, in order, and can never be opened
        c, p = page('lt', 320, 568)
        p.goto(url + '?lang=zh&preview=1')
        ready(p)
        langs = p.evaluate("""()=>({current:LANG_CODE,list:LANGS.map(l=>({code:l.code,planned:!!l.planned,eta:l.eta||null,usable:langUsable(l)})),
          buttons:[...document.querySelectorAll('#course-choices .course-choice')].map(b=>({code:b.dataset.courseLanguage,disabled:b.disabled,text:b.innerText.replace(/\\n/g,' · ')}))})""")
        p.locator('#btn-course-language').click()
        p.wait_for_timeout(300)
        p.screenshot(path=str(O / 'course-picker-320.png'))
        p.evaluate("localStorage.removeItem('gintaras.preview')")
        # French is built but not open: without the preview flag it can't be opened by link, saved choice or picker
        p.evaluate("localStorage.setItem('gintaras.lang','fr')")
        p.goto(url + '?lang=fr'); p.wait_for_function("typeof LANGS!=='undefined'&&typeof S!=='undefined'")
        fr = p.evaluate("()=>({current:LANG_CODE,ready:!!LANGS.find(l=>l.code==='fr').ready,usable:langUsable(LANGS.find(l=>l.code==='fr'))})")
        p.evaluate("localStorage.removeItem('gintaras.lang')")
        assert fr['ready'] or (fr['current'] != 'fr' and not fr['usable']), fr
        rep['languages'] = langs
        planned = [x for x in langs['list'] if x['planned']]
        assert langs['current'] == 'lt' and [x['code'] for x in planned] == ['zh', 'hi', 'ar', 'bn'], langs
        assert all(x['eta'] and not x['usable'] for x in planned), langs
        assert all(bt['disabled'] and 'est.' in bt['text'] for bt in langs['buttons'] if bt['code'] in ('zh', 'hi', 'ar', 'bn')), langs
        c.close()

        # 10. (3.200) Speaking from a picture: a general picture (Prašau) comes with its English meaning; only a picture reviewed
        #     for that meaning stands alone. Neither shows nor plays the Lithuanian before the attempt.
        speak = []
        for vw, vh in [(320, 568), (390, 844)]:
            c, p = page('lt', vw, vh)
            p.evaluate(SETUP, dict(units=['u1', 'u3'], n=4))
            for iid in ['u1a-2:4', 'u3c-1:1']:
                p.evaluate("""id=>{const now=Date.now(),it=BYID[id];spkPrefSet({mode:'aloud',notNow:null});S.items[id]={seen:true,intro:1,lvl:3,st:2,ok:6,bad:0,ivl:7,due:now-864e5,up:'2000-01-01',fs:{s:7,d:5,t:now-7*864e5,day:'2000-01-01'}};
                  S.listenDebt=[];save();try{localStorage.removeItem(RESKEY);}catch(e){}startReview(false);Q.queue=[{type:'speak',item:it}];Q.idx=0;__say.length=0;renderStep();}""", iid)
                p.wait_for_timeout(900)
                r = p.evaluate("""id=>{const st=document.querySelector('#stage'),it=BYID[id],vis=e=>!!e&&!e.hidden&&e.getBoundingClientRect().height>0;
                  return {id,lt:it.lt,en:it.en,text:st.innerText,meaning_visible:st.innerText.includes(it.en),hint_link:vis(document.querySelector('#saymeaning')),
                    answer_hidden:document.querySelector('#sayans')?.hidden!==false,said:__say.filter(s=>s.id===id).length}}""", iid)
                p.screenshot(path=str(O / f"speak-{vw}-{iid.replace(':', '-')}.png"))
                r['viewport'] = [vw, vh]
                speak.append(r)
                p.evaluate("Q=null;document.querySelector('#sheet').hidden=true")
            c.close()
        rep['speaking_pictures'] = speak
        for r in speak:
            assert r['answer_hidden'] and r['said'] == 0, r
            if r['id'] == 'u1a-2:4':
                assert r['meaning_visible'] and not r['hint_link'], r
            else:
                assert not r['meaning_visible'] and r['hint_link'] and 'look at the picture' in r['text'].lower(), r
        b.close()
finally:
    srv.shutdown()
    rep['source_stable'] = hashes == H()
    rep['passed'] = rep['source_stable'] and not rep['errors']
    (O / 'verification.json').write_text(json.dumps(rep, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
assert rep['source_stable'] and not rep['errors'], rep['errors'][:5]
print(json.dumps(dict(build=rep['build'], sweeps=[dict(lang=s['lang'], runs=s['runs'], first=s['first'], legacy=s['legacy']) for s in rep['sweeps']],
                      ui=[[(x.get('type'), x.get('memory_advanced')) for x in r['cards']] for r in rep['ui']], stuck=rep['stuck'],
                      resume=rep['legacy_resume'], warmups=sum(len(r['mixed']) for r in rep['lesson_warmups'])), ensure_ascii=False))
