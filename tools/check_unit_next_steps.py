"""Every Lithuanian Skills unit always offers a next step that leads somewhere.

For each unit, the saved work is complete except one requirement (words, language, grammar, reading, listening, three
speaking tasks, writing, and each extra application the unit has). The unit must name a next step, the step must open a
screen with text and something to press or type, and no page error may occur. A finished unit says so and offers the next.
Run: python tools/check_unit_next_steps.py            (first unit of each level)
     python tools/check_unit_next_steps.py --all      (all 30 units, slow)
"""
import http.server, json, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_curriculum_migration import Quiet, SEED, ROOT
sys.stdout.reconfigure(encoding='utf-8')
BAND_STAGE = """([id,stage])=>{const c=LANG.code,rd=k=>JSON.parse(localStorage.getItem(k)||'null'),wr=(k,v)=>localStorage.setItem(k,JSON.stringify(v));
 const S=rd('wordami.skills.v1.'+c),L=S.levels[id],u=WordamiSkillsContent.units.find(x=>x.id===id);
 if(stage==='vocabulary')L.vocabulary=Array(8).fill(false);
 else if(stage==='language'){L.learned=Array(8).fill(false);L.sources=false;}
 else if(stage==='reading'||stage==='listening')delete L.checks[stage];
 else if(['production','interaction','mediation'].includes(stage))delete L.spoken[stage];
 else if(stage==='writing'){if(u.project)delete L.writing;else{const W=rd('wordami.writing.v1.'+c);for(const k in W.projects)if(k.startsWith(id+'.'))delete W.projects[k];wr('wordami.writing.v1.'+c,W);}}
 else if(stage==='grammar'){const G=rd('wordami.grammar.v1.'+c);const g=WordamiGrammarContent.lessons.find(x=>x.id===(u.band||u.id)||x.band===(u.band||u.id));if(!g)return false;delete G.lessons[g.id];wr('wordami.grammar.v1.'+c,G);}
 else{const before=localStorage.length;let hit=false;const word={'app-reading':'transfer','app-listening':'listening-transfer','app-interaction':'interaction-practice','app-written':'written-interaction','app-extended':'extended-reading','app-documents':'document','app-forms':'form'}[stage];
  for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(!k.includes('.'+c)||!k.startsWith('wordami.'))continue;const name=k.split('.')[1];if(!(name===word||name.startsWith(word)))continue;const v=rd(k);
   const strip=o=>{if(!o||typeof o!=='object')return;for(const q of Object.keys(o)){if(q===id){delete o[q];hit=true;}else strip(o[q]);}};strip(v);wr(k,v);}
  return hit;}
 wr('wordami.skills.v1.'+c,S);return true;}"""
STAGES = ['vocabulary', 'language', 'grammar', 'reading', 'listening', 'production', 'interaction', 'mediation', 'writing',
          'app-reading', 'app-listening', 'app-interaction', 'app-written', 'app-extended', 'app-documents', 'app-forms']

def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start(); fails = []; rows = []; skipped = []
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True); c = b.new_context(service_workers='block', viewport={'width': 320, 'height': 568}); p = c.new_page()
        errs = []; p.on('pageerror', lambda e: errs.append(str(e)[:160]))
        def load(hash_='#skills'):
            p.goto('about:blank'); p.goto(f'http://127.0.0.1:{srv.server_port}/?preview=1&lang=lt{hash_}'); p.wait_for_function('window.WordamiCoursePath&&window.WordamiSkillsStudio'); p.locator('#splash').wait_for(state='detached')
        load(); p.evaluate(SEED); load()
        assert p.evaluate('WordamiSkillsStudio.catalogue().every(u=>u.complete&&u.open)'), 'fixture is not a complete course'
        ids = p.evaluate('WordamiSkillsContent.units.map(u=>[u.id,u.band||u.id])')
        all_ids = ids
        if '--all' not in sys.argv:
            seen = set(); ids = [x for x in ids if not (x[1] in seen or seen.add(x[1]))]
        keep = p.evaluate('JSON.stringify(Object.fromEntries(Object.entries(localStorage)))')
        for uid, band in ids:
            for st in ['complete'] + STAGES:
                # grammar belongs to the whole level: without it the level's first unit is the open one, the rest are locked
                if st == 'grammar' and uid != next(i for i, x in all_ids if x == band): continue
                p.evaluate("k=>{localStorage.clear();for(const [a,v] of Object.entries(JSON.parse(k)))localStorage.setItem(a,v)}", keep)
                if st != 'complete' and not p.evaluate(BAND_STAGE, [uid, st]): skipped.append(f'{uid}/{st}'); continue
                errs.clear(); load('#skills-' + uid)
                nxt = p.locator('#skills-studio [data-unit-next]'); tag = f'{uid}/{st}'
                try: nxt.wait_for(timeout=8000)
                except Exception: fails.append(f'{tag}: no next-step panel: ' + p.locator('#skills-studio').inner_text()[:120]); continue
                head = nxt.locator('h3').inner_text(); done = p.evaluate("id=>WordamiSkillsStudio.catalogue().find(u=>u.id===id).complete", uid)
                label = nxt.locator('button').first.inner_text()
                rows.append([tag, head, label])
                if st == 'complete':
                    if not done: fails.append(f'{tag}: not complete')
                    continue
                if done: skipped.append(f'{tag} (still complete: not required here)'); continue
                if label == 'Return to the course': fails.append(f'{tag}: unfinished but no next step'); continue
                before = p.evaluate("document.body.innerText"); nxt.locator('button').first.click(); p.wait_for_timeout(350)
                state = p.evaluate("""()=>{const v=e=>e.getClientRects().length&&!e.disabled;const top=[...document.querySelectorAll('dialog[open],[role=dialog],#skills-studio')].filter(e=>e.getClientRects().length).pop()||document.body;
                  return {text:top.innerText.length,controls:[...top.querySelectorAll('button,input,textarea,select,summary')].filter(v).length,wide:document.documentElement.scrollWidth>innerWidth+1,head:top.innerText.slice(0,90)}}""")
                if p.evaluate("document.body.innerText") == before: fails.append(f'{tag}: "{label}" changed nothing')
                if state['text'] < 40 or state['controls'] < 1: fails.append(f'{tag}: "{label}" opened an empty screen {state}')
                if state['wide']: fails.append(f'{tag}: "{label}" screen wider than the phone')
                if 'didn’t load' in state['head'] or 'unavailable' in state['head']: fails.append(f'{tag}: {state["head"]!r}')
                if errs: fails.append(f'{tag}: page errors {errs[:2]}')
        b.close()
    srv.shutdown()
    out = ROOT / 'output/unit-next-steps'; out.mkdir(parents=True, exist_ok=True)
    (out / 'verification.json').write_text(json.dumps(dict(passed=not fails, units=len(ids), steps=rows, skipped=skipped, fails=fails), ensure_ascii=False, indent=1), encoding='utf-8')
    for f in fails: print('FAIL', f)
    print(json.dumps(dict(passed=not fails, units=len(ids), steps=len(rows), skipped=len(skipped)))); sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
