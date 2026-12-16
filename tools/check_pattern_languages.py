"""Play "Use the pattern" from start to finish in Spanish and French at phone size, and check that Lithuanian is unchanged.

Every writing task of every unit is answered once wrongly and once rightly in the real screens; the authored content is
checked for missing cards, untaught words and sentences that would fit two scenes. Screenshots go to output/."""
import http.server,json,re,threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
from curriculum_fixtures import FOUNDATIONS_SEED
ROOT=Path(__file__).resolve().parents[1];RELEASE=re.search(r"const APP_RELEASE='([^']+)'",(ROOT/'index.html').read_text(encoding='utf8')).group(1)
OUT=ROOT/('output/pattern-languages-'+RELEASE);OUT.mkdir(parents=True,exist_ok=True)
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
# unit -> writing task -> (wrong answer, a right answer that is not the plain model where there is a fair choice)
ANSWERS={
 'es':{
  'u54':{'lost-tickets':('La perdí.','¿Los boletos? Los perdí.'),'lost-keys':('Los perdí.','Las perdí yo'),'lost-book':('Perdí el libro.','No lo encuentro.'),
         'bought-shirt':('Lo compré.','Yo la compré.'),'bought-tortillas':('La compré.','Las compré.'),'bought-phone':('La compré.','Ya lo compré'),
         'have-key':('Lo tengo yo.','La tengo.'),'have-tickets':('Las tengo yo.','Aquí los tengo.'),'have-keys':('Tengo las llaves.','¿Las llaves? Las tengo yo.')},
  'u56':{'sister-will-eat':('Mi hermana comió.','Va a comer.'),'dad-will-work':('Mi papá va trabajar.','Él va a trabajar.'),'children-will-sleep':('Los niños va a dormir.','Ya se van a dormir.'),
         'sister-working':('Mi hermana trabaja.','Ella está trabajando ahorita.'),'children-sleeping':('Los niños están dormiendo.','Están durmiendo.'),'brother-playing':('Mi hermano es jugando.','Está jugando futbol.'),
         'me-ate':('Voy a comer.','Ya comí.'),'me-slept':('Dormi.','Yo dormí.'),'parents-worked':('Mis papás trabajó.','Ya trabajaron.')},
  'u57':{'gift-mum':('Este regalo es por mi mamá.','El regalo es para mi mamá.'),'gift-brother':('Este regalo es por mi hermano.','Es para mi hermano.'),'report-monday':('Necesito el informe por el lunes.','Yo necesito el informe para el lunes.'),
         'route-park':('Pasamos para el parque.','Nosotros pasamos por el parque.'),'route-market':('Pasamos para el mercado.','Caminamos por el mercado.'),'route-beach':('Pasamos por el playa.','Pasamos por la playa'),
         'price-shirt':('La compré para cincuenta pesos.','Compré la camisa por 50 pesos.'),'price-shoes':('Lo compré por cien pesos.','Compré los zapatos por cien pesos.'),'price-bread':('La compré por veinte pesos.','Compré el pan por veinte pesos.')}},
 'fr':{
  'u43':{'brother-left':('Il a parti.','Mon frère est parti.'),'parents-left':('Ils sont parti.','Mes parents sont partis.'),'sisters-left':('Elles sont partis.','Mes sœurs sont parties.'),
         'sister-came':('Elle est venu.','Ma soeur est venue me voir.'),'brother-came':('Il a venu.','Il est venu chez moi.'),'sisters-came':('Ils sont venus.','Elles sont venues ici.'),
         'dad-home':('Il a rentré.','Il est rentré à la maison.'),'mum-home':('Elle est rentré.','Ma mère est rentrée.'),'parents-home':('Elles sont rentrées.','Ils sont rentrés chez eux.')},
  'u47':{'brother-will-leave':('Il va à partir.','Mon frère va partir.'),'sister-will-eat':('Elle vient de manger.','Ma sœur va bientôt manger.'),'dad-will-cook':('Il va cuisine.','Mon père va cuisiner.'),
         'dad-sleeping':('Il dort.','Mon père est en train de dormir.'),'sister-cooking':('Elle est cuisiner.','Elle est en train de cuisiner en ce moment.'),'parents-eating':('Il est en train de manger.','Mes parents sont en train de manger.'),
         'sister-just-left':('Elle vient partir.','Elle vient juste de partir.'),'brother-just-arrived':('Il va arriver.','Il vient d’arriver.'),'mum-just-ate':('Elle va manger.','Ma mère vient de manger.')},
  'u82':{'milk-no-apples':('Il y a du lait, mais il n\'y a pas des pommes.','Il y a du lait mais pas de pommes.'),'water-no-milk':('Il y a de l’eau, mais il n’y a pas du lait.','Il n’y a pas de lait, mais il y a de l’eau.'),'salad-no-meat':('Il y a de la viande, mais il n\'y a pas de salade.','Il y a de la salade, mais il n’y a pas de viande.'),
         'butter-gone':('Il n\'y a pas de beurre.','On n’a plus de beurre.'),'sugar-gone':('Il n\'y a plus du sucre.','Il ne reste plus de sucre.'),'water-gone':('Il n\'y a plus de l\'eau.','Il n’y a plus d’eau.'),
         'two-apples-left':('Il ne reste pas deux pommes.','Il n’y a plus que deux pommes.'),'one-croissant-left':('Il ne reste plus de croissant.','Il ne reste qu’un croissant.'),'one-egg-left':('Il ne reste que deux œufs.','Il ne reste qu’un seul oeuf.')}}}
# More fair answers, and near misses, put straight to the app's own checker: unit -> task -> ([must pass], [must fail]).
JUDGED={
 'es':{
  'u54':{
   'lost-tickets':(['Sí, los perdí.','Los boletos, sí, ya los he perdido','Sí, los perdí yo.','Los boletos no los encuentro.'],['Lo perdí.','La perdí.','Las perdí.']),
   'lost-keys':(['Sí, yo las perdí.','No las encuentro.'],['La perdí.','Lo perdí.','Los perdí.']),'lost-book':(['Sí, ya lo perdí.'],['Los perdí.','La perdí.']),
   'bought-shirt':(['Sí, me la compré.','Acabo de comprarla.','Sí, la acabo de comprar.','Ya la compré yo.'],['Me lo compré.','Las compré.']),
   'bought-tortillas':(['Sí, ya me las he comprado.','Acabo de comprarlas.'],['La compré.','Acabo de comprarla.']),'bought-phone':(['¿El celular? Sí, me lo compré.','Acabo de comprarlo.'],['Los compré.']),
   'have-key':(['Sí, la tengo conmigo.','Ya la tengo.','La traigo aquí.'],['Las tengo.','Lo tengo.']),'have-tickets':(['Sí, yo aquí los traigo.','Los tengo conmigo.'],['Lo tengo.','Las tengo.']),'have-keys':(['Sí, las traigo yo.'],['La tengo yo.','Los tengo.'])},
  'u56':{
   'sister-will-eat':(['Mi hermana va a empezar a comer.','Ahora va a comer.','Va a comer ahora.'],['Mi hermana está comiendo.','Mi hermana va comer.']),'dad-will-work':(['Mi papá va a empezar a trabajar.','Va a trabajar ahora.'],['Mi papá trabajó.']),
   'children-will-sleep':(['Los niños ahora se van a dormir.','Van a dormir ahora.'],['Están durmiendo.']),
   'sister-working':(['En este momento mi hermana está trabajando.','Está trabajando en este momento.','Ahora mismo está trabajando.','Mi hermana todavía está trabajando en la computadora.'],['Mi hermana trabajando.','Están trabajando.']),
   'children-sleeping':(['Los niños ya están dormidos.','En este momento están durmiendo.'],['Los niños está durmiendo.']),'brother-playing':(['Mi hermano está jugando a la pelota.','Está jugando con un balón.'],['Está jugar.']),
   'me-ate':(['Ya acabé de comer.','Acabo de comer.'],['Comió.']),'me-slept':(['Dormí bien.','Ya dormí mucho.'],['Duermo.']),'parents-worked':(['Mis papás trabajaron todo el día.','Ya acabaron de trabajar.'],['Mis padres trabajan.'])},
  'u57':{
   'gift-mum':(['Tengo un regalo para mi mamá.','Traigo un regalo para mi mamá.','Este es el regalo para mi mamá.','Es un regalo para mi madre.'],['El regalo para mi mamá.','Tengo un regalo por mi mamá.']),'gift-brother':(['Es el regalo para mi hermano.'],['El regalo para mi hermano.']),
   'report-monday':(['Quiero tener mi reporte para este lunes.','Para el lunes necesito el informe.','Necesito un reporte para el lunes.'],['Necesito el informe por este lunes.','Necesito el informe para el viernes.']),
   'route-park':(['Fuimos por el parque.','Nosotras cruzamos por el parque.','Hemos pasado por el parque.'],['Estamos pasando por el parque.','Fuimos para el parque.']),'route-market':(['Nos fuimos por el mercado.'],['Estamos pasando por el mercado.']),'route-beach':(['Nos fuimos por la playa.'],['Fuimos a la playa.']),
   'price-shirt':(['La compré y pagué cincuenta pesos.','La camisa la compré por $50.','Me la compré por $50 pesos.'],['Lo compré por cincuenta pesos.','La compré por cien pesos.']),
   'price-shoes':(['Compré unos tenis por cien pesos.','Los tenis los compré por $100 pesos.','Compré los zapatos por cien pesos.'],['La compré por cien pesos.']),'price-bread':(['El pan lo compré por $20 pesos.','Lo compré y pagué 20 pesos.'],['Los compré por veinte pesos.'])}},
 'fr':{
  'u43':{
   'brother-left':(['Il est parti.','C’est mon frère qui est parti.','Mon frère est parti de chez nous.','Il est parti de chez lui.'],['Elle est parti.','Elle est partie.','C\'est mon frère qui a parti.']),
   'parents-left':(['Ils sont partis.','Ce sont mes parents qui sont partis.','Mon père et ma mère sont partis.','Ils sont partis de chez eux.'],['Elles sont parties.','Mes parents est parti.']),
   'sisters-left':(['Elles sont parties de chez elles.','Mes deux sœurs sont parties.','C\'est mes sœurs qui sont parties.'],['Ils sont partis.','Elles sont parti.']),
   'sister-came':(['Elle est venue.','Elle est venue me rendre visite.','C\'est ma sœur qui est venue nous voir.'],['Elle est venu.','Il est venu.']),'brother-came':(['Il est venu.','Mon frère est venu me voir chez moi.'],['Il est venue.']),
   'sisters-came':(['Mes deux sœurs sont venues nous voir.','Ce sont mes sœurs qui sont venues.'],['Elles sont venus.']),'dad-home':(['Il est rentré.','C\'est mon père qui est rentré.'],['Elle est rentrée.']),
   'mum-home':(['Elle est rentrée.','C\'est ma mère qui est rentrée chez elle.'],['Elle a rentré.']),'parents-home':(['Ils sont rentrés.','Ma mère et mon père sont rentrés.'],['Ils ont rentré.'])},
  'u47':{
   'brother-will-leave':(['Il va partir bientôt.','Il va partir en voyage.','Mon frère s’apprête à partir.','Il va partir tout de suite.'],['Il part de.','Il vient de partir.']),'sister-will-eat':(['Elle s\'apprête à manger.','Elle va manger maintenant.'],['Elle est en train de manger.']),
   'dad-will-cook':(['Il va faire la cuisine.','Papa va cuisiner bientôt.'],['Il va à cuisiner.']),'dad-sleeping':(['Il dort en ce moment.','En ce moment, mon père dort.','Papa dort en ce moment.'],['Il dort.','Il va dormir.']),
   'sister-cooking':(['Elle cuisine en ce moment.','En ce moment, ma sœur cuisine.','Elle est en train de faire la cuisine.'],['Elle cuisine.']),'parents-eating':(['Ils mangent en ce moment.','En ce moment, mes parents mangent.'],['Ils mangent.','Ils mange en ce moment.']),
   'sister-just-left':(['Elle vient de partir en vacances.','Elle vient de partir de la maison.'],['Elle est partie.']),'brother-just-arrived':(['Il vient d’arriver chez nous.','Il vient d\'arriver à la maison.'],['Il est arrivé.']),'mum-just-ate':(['Elle vient de finir de manger.','Elle vient de terminer de manger.'],['Elle a mangé.'])},
  'u82':{
   'milk-no-apples':(['J\'ai du lait mais il n\'y a pas de pommes.','Il y a du lait, mais pas de pomme.','On n\'a pas de pommes, mais il y a du lait.'],['Il y a de lait mais pas de pommes.']),'water-no-milk':(['Nous avons de l’eau mais on n’a pas de lait.'],['Il y a du lait mais pas d\'eau.']),
   'salad-no-meat':(['Il y a une salade, mais pas de viande.'],['Il y a de la salade, mais pas de la viande.']),
   'butter-gone':(['Il ne nous reste plus de beurre.','Du beurre, il n’y en a plus.','Le beurre, il n\'y en a plus.'],['Il n\'y en a plus.','Il n\'y a plus du beurre.']),'sugar-gone':(['Il ne me reste plus de sucre.','Du sucre, il n\'y en a plus.'],['Il n\'y a plus le sucre.']),'water-gone':(['De l’eau, il n’y en a plus.'],['Il n\'y a pas d\'eau.']),
   'two-apples-left':(['Il ne nous reste que deux pommes.','Il me reste seulement deux pommes.','Il ne reste plus que 2 pommes.'],['Il reste deux pommes.']),'one-croissant-left':(['Il reste un seul croissant.','Il ne me reste qu’un croissant.'],['Il ne reste que un croissants.']),'one-egg-left':(['Il reste un seul œuf.','Il nous reste juste un œuf.'],['Il ne reste pas un œuf.'])}}}
# Forms the learner builds with the rule the unit teaches, from a card already learnt (form: the card's own form).
BUILT={'es':{},'fr':{'parti':'partie','partis':'partie','parties':'partie','venu':'venus','venue':'venus','venues':'venus','rentré':'rentrés','rentrée':'rentrés','sœurs':'sœur'}}
# Lithuanian learners' saved visits hang on these; a change would hide their progress.
LITHUANIAN={'u60':'6cba4c1a','u63':'f96169e','u96':'a942da9'}
HASH="text=>{let h=2166136261;for(const c of text)h=Math.imul(h^c.charCodeAt(0),16777619);return (h>>>0).toString(16);}"
CURRENT="""id=>{const d=JSON.parse(localStorage.getItem('wordami.pattern-application.v1.'+LANG.code)),u=WordamiPatternApplicationContent.units.find(u=>u.id===id),l=Object.values(d.units[id].versions).find(l=>l.active),v=l.visits.find(v=>v.id===l.active),p=v.plan[v.step];return {step:v.step,task:p,spec:p?(p.kind==='writing'?u.produce:u.interpret).find(t=>t.id===p.source):null};}"""
FORCE="""([id,sources])=>{const k='wordami.pattern-application.v1.'+LANG.code,d=JSON.parse(localStorage.getItem(k)),l=Object.values(d.units[id].versions).find(l=>l.active),v=l.visits.find(v=>v.id===l.active);v.plan.filter(t=>t.kind==='writing').forEach((t,i)=>t.source=sources[i]);localStorage.setItem(k,JSON.stringify(d));}"""
CONTENT="""()=>{const order=PATH.filter(x=>typeof x==='string'),open=t=>{const m=/\\{([^{}]*)\\}/.exec(t);return m?m[1].split('|').flatMap(x=>open(t.slice(0,m.index)+x+t.slice(m.index+m[0].length))):[t];},
 clean=t=>t.normalize('NFC').toLowerCase().replace(/[’']/g,"'").replace(/[.,!?¿¡:;$]/g,' ').replace(/\\s+/g,' ').trim(),split=t=>clean(t.replace(/<[^>]+>/g,'')).replace(/'/g,"' ").split(' ').filter(Boolean);
 return WordamiPatternApplicationContent.units.map(u=>{const at=order.indexOf(u.id),known=new Set(),cards=[...u.models,...u.interpret.map(t=>t.cardId),...u.spoken.map(t=>t.cardId)];
  for(const i of ITEMS){const k=order.indexOf(i.lesson.unit.id);if(k>=0&&k<=at)split(i.lt0||i.lt).forEach(w=>known.add(w));}
  const fits={};for(const t of u.interpret)(fits[clean(BYID[t.cardId].lt0||BYID[t.cardId].lt)]??=new Set()).add(JSON.stringify(t.scene));for(const t of u.produce)for(const a of t.accept)for(const x of open(a))(fits[clean(x)]??=new Set()).add(JSON.stringify(t.scene));
  return {id:u.id,groups:[...new Set(u.produce.map(t=>t.group))].map(g=>u.produce.filter(t=>t.group===g).length),counts:[u.models.length,u.interpret.length,u.produce.length,u.spoken.length],
   late:cards.filter(id=>!BYID[id]||order.indexOf(BYID[id].lesson.unit.id)>at||order.indexOf(BYID[id].lesson.unit.id)<0),own:u.models.filter(id=>BYID[id].lesson.unit.id===u.id).length,
   untaught:[...new Set(u.produce.flatMap(t=>split(t.accept[0])).filter(w=>!known.has(w)))],known:[...known],double:Object.entries(fits).filter(([,s])=>s.size>1).map(([t])=>t),
   braces:u.produce.filter(t=>/[{}|]/.test(t.accept[0])||t.accept.some(a=>/[{}|]/.test(a.replace(/\\{[^{}]*\\}/g,'')))).map(t=>t.id),notes:u.produce.filter(t=>(t.why.match(/[.!?](?= |$)/g)||[]).length>3||/ [?!]/.test(t.accept[0])).map(t=>t.id)};});}"""
def checker():
    """The app keeps its answer checker private, so read its own lines and run them in the page with the real content."""
    source=(ROOT/'pattern-application.js').read_text(encoding='utf8');code=source[source.index('const normal='):source.index('const art=')]
    return '(cases)=>{'+code+'return cases.filter(([uid,id,value,want])=>matches(value,WordamiPatternApplicationContent.units.find(u=>u.id===uid).produce.find(t=>t.id===id))!==want);}'
def ready(p):
    p.wait_for_function('window.gintarasReady&&window.WordamiPatternApplication&&window.WordamiActivities');p.locator('#splash').wait_for(state='detached')
    p.evaluate("S.welcomed=true;S.toured=true;S.meAsked=1;S.signinAsked='test';S.seenVersion=APP_VERSION;S.autoNext=false;S.sound=true;document.querySelector('#welcome').hidden=true;")
def open_page(browser,url,lang,errors,width=360,height=740,**extra):
    c=browser.new_context(service_workers='block',viewport={'width':width,'height':height},**extra)
    c.add_init_script("const NativeAudio=window.Audio;window.Audio=function(...args){const a=new NativeAudio(...args);a.playbackRate=4;return a;};window.Audio.prototype=NativeAudio.prototype;")
    p=c.new_page();p.on('pageerror',lambda e:errors.append(lang+': '+str(e)));p.goto(url+'?lang='+lang+'&preview=1');ready(p);return c,p
def choose(p,d,cur,wrong=False):
    """Answer a reading or listening task, optionally picking a wrong picture first."""
    if cur['task']['kind']=='listening':
        assert d.locator('[data-pattern-choice]').first.is_disabled();d.locator('[data-pattern-play]').click()
        p.wait_for_function("document.querySelector('#a1-practice [role=status]')?.textContent.includes('Recording finished')",timeout=45000)
    if wrong:
        other=next(x for x in cur['task']['options'] if x!=cur['spec']['id']);d.locator('[data-pattern-choice="'+other+'"]').click();assert d.get_by_role('button',name='Continue',exact=True).count()==0
    d.locator('[data-pattern-choice="'+cur['spec']['id']+'"]').click()
def narrow(p):assert p.evaluate("(()=>{const d=document.querySelector('#a1-practice');return d.scrollWidth<=d.clientWidth+1})()"),'The screen is wider than the phone'
def play(p,lang,uid,answers,shots):
    d=p.locator('#a1-practice');groups=p.evaluate("id=>{const u=WordamiPatternApplicationContent.units.find(u=>u.id===id),g=[...new Set(u.produce.map(t=>t.group))];return g.map(x=>u.produce.filter(t=>t.group===x).map(t=>t.id));}",uid);done=[]
    for visit in range(max(map(len,groups))):
        p.evaluate('id=>WordamiPatternApplication.openUnit(id)',uid)
        if visit:d.get_by_role('button',name='Practise with different details',exact=True).click()
        else:d.get_by_role('button',name='Study the patterns and begin',exact=True).click()
        p.evaluate(FORCE,[uid,[g[min(visit,len(g)-1)] for g in groups]]);p.reload();ready(p);p.evaluate('id=>WordamiPatternApplication.openUnit(id)',uid)
        if visit==0:d.screenshot(path=str(OUT/f'{lang}-{uid}-study.png'))
        d.get_by_role('button',name='Try changed details',exact=True).click()
        for step in range(7):
            cur=p.evaluate(CURRENT,uid);assert cur['step']==step,cur
            spec=cur['spec']
            if cur['task']['kind']=='writing':
                wrong,right=answers[spec['id']];field=d.get_by_role('textbox');check=d.get_by_role('button',name='Check response',exact=True);narrow(p)
                assert p.locator('.pattern-scene').first.get_attribute('aria-label');p.wait_for_timeout(250);d.screenshot(path=str(OUT/f'{lang}-{uid}-write-{spec["id"]}.png'))
                field.fill(wrong);check.click();assert d.get_by_role('button',name='Continue',exact=True).count()==0,(uid,spec['id'],'wrongly accepted',wrong)
                field.fill(right);check.click();assert d.get_by_role('button',name='Continue',exact=True).count()==1,(uid,spec['id'],'wrongly refused',right);done.append(spec['id'])
            else:
                narrow(p)
                if visit==0 and step==0:p.wait_for_timeout(250);d.screenshot(path=str(OUT/f'{lang}-{uid}-choices.png'))
                choose(p,d,cur,wrong=step==0);assert d.get_by_role('button',name='Continue',exact=True).count()==1,d.inner_text()
            d.get_by_role('button',name='Continue',exact=True).click()
        state=p.evaluate('id=>WordamiPatternApplication.progress(id)',uid);assert state['nonspoken']==visit+1 and state['completed']==0,state
        if visit==0:d.screenshot(path=str(OUT/f'{lang}-{uid}-speaking.png'))
        d.get_by_role('button',name='Save speaking for later',exact=True).click()
    assert set(done)==set(answers),set(answers)^set(done);return len(done)
def main():
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/'
    errors=[];report={}
    try:
      with sync_playwright() as w:
        browser=w.chromium.launch(channel='chrome',headless=True,args=['--autoplay-policy=no-user-gesture-required'])
        for lang,units in ANSWERS.items():
            c,p=open_page(browser,url,lang,errors);facts=p.evaluate(CONTENT);assert [u['id'] for u in facts]==list(units),[u['id'] for u in facts]
            for u in facts:
                built=[x for x in u['untaught'] if BUILT[lang].get(x) not in u['known']]
                assert not(u['late'] or u['double'] or u['braces'] or u['notes'] or built),{k:v for k,v in u.items() if k!='known'}|{'not taught':built}
                assert len(u['groups'])==3 and min(u['groups'])>=2 and u['counts'][1:]==[4,9,3] and u['own']>=2,u
            cases=[[uid,id,value,want] for uid,tasks in JUDGED[lang].items() for id,(good,bad) in tasks.items() for values,want in [(good,True),(bad,False)] for value in values]
            assert {u:set(t) for u,t in JUDGED[lang].items()}=={u:set(t) for u,t in units.items()}
            wrong=p.evaluate(checker(),cases);assert not wrong,wrong;report[lang+' sentences judged']=len(cases)
            uid=facts[0]['id'];p.evaluate('id=>WordamiPatternApplication.openUnit(id)',uid);assert 'Finish this unit' in p.locator('#a1-practice').inner_text()
            p.get_by_role('button',name='Save & close',exact=True).click();p.evaluate(FOUNDATIONS_SEED)
            for uid,answers in units.items():
                print('Playing',lang,uid,flush=True);report[lang+' '+uid]=play(p,lang,uid,answers,OUT)
            c.close()
            # A model card that the course has since reworded leaves only its own unit out.
            gone={'es':'¿La llave? La perdí.','fr':'il vient de partir'}[lang];kept=[x for x in units if x!={'es':'u54','fr':'u47'}[lang]]
            c=browser.new_context(service_workers='block');p=c.new_page();p.on('pageerror',lambda e:errors.append(lang+' edited course: '+str(e)))
            source=(ROOT/f'lang/{lang}.js').read_text(encoding='utf8');assert source.count('["'+gone+'"')+source.count("['"+gone+"'")>=1
            p.route(f'**/lang/{lang}.js*',lambda r:r.fulfill(body=source.replace('["'+gone+'"','["Reworded card"').replace("['"+gone+"'","['Reworded card'"),content_type='text/javascript; charset=utf-8'))
            p.goto(url+'?lang='+lang+'&preview=1');ready(p);assert p.evaluate('WordamiPatternApplicationContent.units.map(u=>u.id)')==kept;c.close()
        # Lithuanian: same definitions and save key, and it still plays.
        c,p=open_page(browser,url,'lt',errors);got=p.evaluate('()=>{const hash='+HASH+';return Object.fromEntries(WordamiPatternApplicationContent.units.map(u=>[u.id,hash(JSON.stringify([WordamiPatternApplicationContent.version,u]))]));}');assert got==LITHUANIAN,got
        p.evaluate(FOUNDATIONS_SEED);d=p.locator('#a1-practice')
        for uid in LITHUANIAN:
            print('Playing lt',uid,flush=True);p.evaluate('id=>WordamiPatternApplication.openUnit(id)',uid);d.get_by_role('button',name='Study the patterns and begin',exact=True).click();d.get_by_role('button',name='Try changed details',exact=True).click()
            for step in range(7):
                cur=p.evaluate(CURRENT,uid);spec=cur['spec']
                if cur['task']['kind']=='writing':
                    field=d.get_by_role('textbox');check=d.get_by_role('button',name='Check response',exact=True);assert d.locator('.pattern-label').count()==1
                    field.fill('Labas');check.click();assert d.get_by_role('button',name='Continue',exact=True).count()==0
                    answer=spec['accept'][0].rstrip('.!').split();field.fill(' '.join(reversed(answer)) if uid=='u96' else ' '.join(answer));check.click()   # free word order stays right in Lithuanian
                else:
                    assert len(cur['task']['options'])==(6 if uid=='u96' else 4);choose(p,d,cur)
                d.get_by_role('button',name='Continue',exact=True).click()
            assert p.evaluate('id=>WordamiPatternApplication.progress(id).nonspoken',uid)==1;report['lt '+uid]=3
        c.close();assert not errors,errors;browser.close()
    finally:server.shutdown()
    (OUT/'verification.json').write_text(json.dumps({'passed':True,'writing_tasks_played_and_sentences_judged':report,'page_errors':errors,'scope':'Synthetic finished lessons, real screens and local recordings. No native-speaker review and no recorded speaking.'},indent=2)+'\n',encoding='utf8');print(json.dumps(report,indent=2))
if __name__=='__main__':main()
