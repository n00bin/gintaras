"""3.223 Spanish answer checking: named cases both ways, through the same judges the lessons and conversations use.
Run: python tools/check_spanish_answers.py"""
import http.server, json, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_moving_shopping_context import Quiet, ready, ROOT, FOUNDATIONS_SEED
sys.stdout.reconfigure(encoding='utf-8')
# (the course's answer, what is typed, counts?)
CASES = [('Vivo en México.', 'vivo en mexico', 1), ('Vivo en México.', 'Yo vivo en México.', 1), ('Vivo en México.', 'Vivo México en.', 0), ('Vivo en México.', 'Tú vivo en México.', 0), ('Vivo en México.', 'Vivo yo en México.', 0), ('Quiero conocer México.', 'Quiero México conocer.', 0),
         ('No, gracias.', 'No, graicas.', 1), ('Estoy en la estación.', 'Esoty en la estación.', 1), ('Nos vemos.', 'Nos vems.', 1), ('¿Puedo dejar mi maleta?', '¿Puedo dejr mi maleta?', 1),
         ('¿Puedo pagar con tarjeta?', '¿Puedo pagar con tarjetas?', 0), ('Lo que más me molesta es su actitud.', 'Lo que más me molestar es su actitud.', 0), ('Permítanme aclarar lo que propone la señora.', 'Permítanme aclarar lo que propones la señora.', 0),
         ('Muy bien. ¿Y tú?', 'Muy bien. ¿Y?', 0), ('Estoy en la estación.', 'No estoy en la estación.', 0), ('Estoy en la estación.', 'Estoy en el estación.', 0), ('No necesito bolsa.', 'Necesito bolsa.', 0)]
def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True); p = b.new_context(service_workers='block').new_page(); errs = []; p.on('pageerror', lambda e: errs.append(str(e)[:150]))
        p.goto(f'http://127.0.0.1:{srv.server_port}/?lang=es'); ready(p); p.evaluate(FOUNDATIONS_SEED)
        r = p.evaluate("""cs=>{wordLvl('');return cs.map(([t,g,ok])=>{const it=ITEMS.find(i=>i.lt===t);const A=it?answersFor(it):{own:[t],other:[],reg:[]};const j=judgeAll(g,A,it?it.en:'');
          const l=CONVS.flatMap(c=>c.all.map(x=>[c,x])).find(([c,x])=>x.kind==='m'&&x.lt===t);let cv=null;if(l){CV={c:l[0],lines:[],i:0};cv=replyJudge(g,l[1],replyOk(l[1])).ok;CV=null}
          return [t,g,ok,!!j.ok,cv,String(j.ok?j.note:j.why).replace(/<[^>]+>/g,' ').replace(/\\s+/g,' ').slice(0,160)]})}""", CASES)
        blank = p.evaluate("""()=>{const out=[];CONVS.forEach(c=>{CV={c};const names=lineNames();c.all.forEach(l=>{if(l.lt)l.lt.split(/\\s+/).map(t=>t.replace(/^[¿¡"(«]+|[.,!?…:;")»]+$/g,'')).forEach(t=>{const w=norm(t);if(w&&/\\p{L}/u.test(w)&&!names.has(w)&&!newGloss(t,c,l.id))out.push(l.id+' '+t)})})});CV=null;return out}""")
        tips = p.evaluate("""()=>{let shown=0,list=0;for(const l of COURSE.flatMap(u=>u.lessons)){if(lessonTipOf(l))shown++;else if(LESSON_TIPS[l.id])list++}return [shown,list]}"""); print('lesson tips shown / list-only hidden', tips)
        b.close()
    srv.shutdown(); fails = [x for x in r if x[3] != bool(x[2]) or x[4] not in (None, bool(x[2]))]
    for f in fails: print('FAIL', f)
    if blank: print('FAIL words with no meaning to tap:', blank[:10])
    if errs: print('FAIL errors', errs[:2])
    ok = not fails and not blank and not errs; print(json.dumps(dict(passed=ok, cases=len(r), words_without_meaning=len(blank)))); sys.exit(0 if ok else 1)
if __name__ == '__main__': main()
