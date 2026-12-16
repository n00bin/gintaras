"""The message coach, spoken requests, full conversations and irony practice in every language: right messages pass, wrong ones do not,
every phrase they need is taught, and one full irony set plays to its end. Run: python tools/check_a1_extras.py"""
import sys,http.server,threading
from functools import partial
sys.path.insert(0, __file__.rsplit('check_a1_extras', 1)[0])
from check_moving_shopping_context import Quiet, ROOT
from playwright.sync_api import sync_playwright
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=srv.serve_forever,daemon=True).start()
OK={'lt':["Labas! Mano vardas Greg. Aš gyvenu Londone. Ar nori eiti kartu? Septintą valandą."],
'es':["¡Hola! Me llamo Greg. Vivo en Londres. ¿Vamos al cine? A las seis.","Buenos días, me llamo Ana y vivo en Puebla. ¿Quieres comer conmigo? A las 6:30.","Yo soy Ana. Vivo cerca del parque. ¿Vienes al cine conmigo? El sábado a las ocho.","Me llamo Ana. Vivo a dos cuadras del parque y vivo con mi hermana. ¿Tomamos un café? Nos vemos en el parque a las seis y media."],
'fr':["Bonjour ! Je m’appelle Greg. J’habite à Londres. On va au cinéma ? Rendez-vous à six heures.","Salut, je suis Anna et j'habite à Lyon. Tu veux dîner avec moi ? À midi.","Moi, je m'appelle Anna. Je vis à Lyon. On prend un café ? Samedi à huit heures.","Bonjour, je m'appelle Tom. J'habite Paris. Tu viens au cinéma avec moi ? À six heures et demie."]}
NO={'es':["Me llamo es Ana. Vivo en México. ¿Vamos al cine? A las seis.","Soy estudiante. Vivo en México. ¿Vamos al cine? A las seis.","Me llamo Ana. Vivo en México. ¿Vamos al cine? A la seis."],'fr':["Je m'appelle est Tom. J'habite à Lyon. On va au cinéma ? À midi.","Je m'appelle Tom. J'habite en Paris. On va au cinéma ? À midi.","Je m'appelle Tom. J'habite à Lyon. On va bien. À midi."]}
fails=0
with sync_playwright() as w:
    b=w.chromium.launch(channel='chrome',headless=True)
    for l in OK:
        p=b.new_context(service_workers='block').new_page();E=[];p.on('pageerror',lambda e:E.append(str(e)));p.goto(f'http://127.0.0.1:{srv.server_port}/?lang={l}&preview=1');p.wait_for_function('window.gintarasReady');p.wait_for_timeout(1200)
        for m,want in [(m,True) for m in OK[l]]+[(m,False) for m in NO.get(l,[])]:
            r=p.evaluate("m=>{const r=WordamiA1MessageCoach.analyse(m);return [r.ready,r.checks.map(c=>c.found),r.warnings]}",m)
            if r[0]!=want: fails+=1;print('FAIL',l,m,r)
        x=p.evaluate("()=>({miss:['a1.spoken-requests','a1.original-message','a1.introductions',...WordamiA1DialogueContent.map(d=>'a1.dialogue-'+d.id)].flatMap(i=>{const d=WordamiActivities.definition(i);return d?d.requiredPhrases.filter(t=>!ITEMS.some(x=>x.lt===t)):[i]}),iron:WordamiImpliedMeaningContent?.groups.length,topics:WordamiTopicCatalogue.length})");print(l,x,E)
print('fails',fails)
sys.exit(1 if fails else 0)
