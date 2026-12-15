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
# conversation replies, judged where they come (the partner's line before them): (line id, typed, counts?)
CONV = [('cv2:1', 'Bien, gracias. ¿Y tú?', 1), ('cv2:1', 'Muy bien', 0), ('cv2:1', 'Mal. ¿Y tú?', 1), ('cv10:3', 'Fui al mercado ayer', 1), ('cv10:3', 'Fue al mercado ayer', 0), ('cv3:7', 'Sí, me levanto temprano', 1), ('cv3:7', 'No, me levanto temprano', 0), ('cv3:7', 'Sí, te levantas temprano', 0),
        ('cv8:3o1', 'No, no tengo hijos', 1), ('cv8:3o1', 'Sí, no tengo hijos', 0), ('cv8:3o0', 'No tengo dos hijos', 0), ('cv4:12', 'La cuenta', 1), ('cv4:12', 'El menú, por favor', 0), ('cv11:15', 'Muchas gracias', 1), ('cv12:9', '¿Me puedes ayudar?', 1), ('cv14:11', '¿Me puedes ayudar?', 1),
        ('cv9:3o0', 'Sí, claro', 1), ('cv9:3o0', 'No puedo', 0), ('cv6:5', 'Voy en autobús', 1), ('cv6:5', 'Voy en taxi', 0), ('cv2:7o1', 'Soy maestra', 1), ('cv10:7', 'Comió pollo', 0), ('cv10:7', 'Comí pollo ayer', 0), ('cv22:7', 'Entendido. Muchas gracias.', 1), ('cv41:1', 'Me alegra que no haya sido grave, pero me preocupa que estés sola todo el día.', 1),
        ('cv37:1', 'No estoy tan segura. Está comprobado que más calles solo atraen más carros.', 1), ('cv24:9', 'Sale. Esta noche te mando opciones.', 1), ('cv3:5', 'Trabajo en la mañana', 1), ('cv3:5', 'Trabajo en la tarde', 0), ('cv2:14', 'Adiós', 1), ('cv11:1', 'Tengo una reserva', 1), ('cv21:7', 'Claro, yo le mando un mensaje', 1), ('cv18:3', '¿Cuánto es la renta?', 0), ('cv1:9o1', 'Muy bien, gracias. ¿Cómo está?', 0), ('cv2:1', 'Más o menos, gracias. ¿Y tú?', 1), ('cv28:5', 'Vives allá, vas a aprender rapidísimo. Yo te ayudo a practicar antes de que te vayas.', 0), ('cv3:7', 'Si me levanto temprano', 1), ('cv35:1', 'Quera hablar de mi sueldo. Este año asumí muchas más responsabilidades.', 1), ('cv10:7', 'Comí polo', 1)]
LESSON = [('habla', 'él habla', 1), ('habla', 'ella habla', 1), ('habla', 'yo habla', 0), ('habla', 'ellos habla', 0), ('por la mañana', 'en la mañana', 1), ('por la mañana', 'en la noche', 0), ('el coche', 'el carro', 1), ('llueve', 'está lloviendo', 1), ('Ella es mi madre', 'Ella es mi mamá', 1), ('Ella es mi madre', 'Es mi madre', 1), ('Ella es mi madre', 'Él es mi madre', 0), ('Ayer fui al mercado', 'Fui al mercado ayer', 1), ('Somos amigos', 'Nosotras somos amigas', 1), ('Ustedes son muy amables.', 'Usted son muy amables', 0), ('Ustedes son muy amables.', 'Son muy amables', 1), ('Frunció el ceño al leer la carta.', 'Frunció ceño al leer la carta', 0)]
def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True); p = b.new_context(service_workers='block').new_page(); errs = []; p.on('pageerror', lambda e: errs.append(str(e)[:150]))
        p.goto(f'http://127.0.0.1:{srv.server_port}/?lang=es'); ready(p); p.evaluate(FOUNDATIONS_SEED)
        r = p.evaluate("""cs=>{wordLvl('');return cs.map(([t,g,ok])=>{const it=ITEMS.find(i=>i.lt===t);const A=it?answersFor(it):{own:[t],other:[],reg:[]};const j=judgeAll(g,A,it?it.en:'');
          const l=CONVS.flatMap(c=>c.all.map(x=>[c,x])).find(([c,x])=>x.kind==='m'&&x.lt===t);let cv=null;if(l){CV={c:l[0],lines:[],i:0};cv=replyJudge(g,l[1],replyOk(l[1])).ok;CV=null}
          return [t,g,ok,!!j.ok,cv,String(j.ok?j.note:j.why).replace(/<[^>]+>/g,' ').replace(/\\s+/g,' ').slice(0,160)]})}""", CASES)
        p.evaluate("()=>{S.me={g:'f',name:'Ava',from:'ca'};personalise()}")
        cv = p.evaluate("""cs=>cs.map(([id,g,ok])=>{const c=CONVS.find(c=>c.all.some(l=>l.id===id)),l=c.all.find(l=>l.id===id),k=c.all.indexOf(l);let prev=null;for(const x of c.all.slice(0,k))if(x.kind==='p')prev=x;CV={c,prevP:prev,lines:[],i:0};const j=replyJudge(g,l,replyOk(l));CV=null;
          return [id,l.lt,g,ok,!!j.ok,String(j.ok?j.note:j.why).replace(/<[^>]+>/g,' ').replace(/\\s+/g,' ').slice(0,170)]})""", CONV)
        les = p.evaluate("""cs=>cs.map(([t,g,ok])=>{const it=ITEMS.find(i=>norm(i.lt)===norm(t)),j=judgeAll(g,answersFor(it),it.en);return [it.id,it.lt,g,ok,!!j.ok,String(j.ok?j.note:j.why).replace(/<[^>]+>/g,' ').replace(/\\s+/g,' ').slice(0,170)]})""", LESSON)
        sense = p.evaluate("""()=>{const g=(t,w)=>{const ws=norm(t).split(' '),k=ws.indexOf(w);return LANG.sense(ws,k)||glossOf(w)};return [['¿Dónde está el museo?','está'],['por la mañana','mañana'],['el baño','baño'],['el trabajo','trabajo'],['¿A qué hora sale?','sale'],['¡Qué padre!','padre'],['es mucho más cara','cara'],['sobre todo en las tardes','sobre'],['Mi padre','padre']].map(([t,w])=>[t,w,g(t,w)])}""")
        print('meanings', sense)
        blank = p.evaluate("""()=>{const out=[];CONVS.forEach(c=>{CV={c};const names=lineNames();c.all.forEach(l=>{if(l.lt)l.lt.split(/\\s+/).map(t=>t.replace(/^[¿¡"(«]+|[.,!?…:;")»]+$/g,'')).forEach(t=>{const w=norm(t);if(w&&/\\p{L}/u.test(w)&&!names.has(w)&&!newGloss(t,c,l.id))out.push(l.id+' '+t)})})});CV=null;return out}""")
        tips = p.evaluate("""()=>{let shown=0,list=0;for(const l of COURSE.flatMap(u=>u.lessons)){if(lessonTipOf(l))shown++;else if(LESSON_TIPS[l.id])list++}return [shown,list]}"""); print('lesson tips shown / list-only hidden', tips)
        b.close()
    srv.shutdown(); fails = [x for x in r if x[3] != bool(x[2]) or x[4] not in (None, bool(x[2]))]
    bad = [x for x in cv + les if x[4] != bool(x[3])]; fails += bad
    for f in fails: print('FAIL', f)
    if blank: print('FAIL words with no meaning to tap:', blank[:10])
    if errs: print('FAIL errors', errs[:2])
    ok = not fails and not blank and not errs; print(json.dumps(dict(passed=ok, cases=len(r) + len(cv) + len(les), words_without_meaning=len(blank)))); sys.exit(0 if ok else 1)
if __name__ == '__main__': main()
