/* Authored changed-context grammar practice. Existing course text and signatures stay separate. */
(()=>{
'use strict';
/* Spanish and French. Model cards are looked up by their exact text, so a later course edit leaves the unit out instead of
   showing the wrong sentence. accept[0] is the plain answer shown to learners; the others may hold {a|b} choices.
   A writing label gives the dictionary form, or the noun with its article; a tag names the people in the drawing. */
const build=(code,version,plans)=>{const ids=new Map(),made=[];for(const i of ITEMS){const text=i.lt0||i.lt;if(!ids.has(text))ids.set(text,i.id);}
 for(const p of plans){let whole=!!UNIT_BY[p.id];const card=text=>{const id=ids.get(text);if(!id)whole=false;return id;};
  const unit={id:p.id,version:1,title:p.title,rule:p.rule,models:p.models.map(card),interpret:p.interpret.map(([id,text,scene])=>({id,cardId:card(text),scene})),produce:p.produce.map(([id,group,prompt,scene,accept,why])=>({id,group,prompt,scene,accept,why})),spoken:p.spoken.map(([text,scene,prompt])=>({cardId:card(text),scene,prompt}))};
  if(whole)made.push(unit);}
 if(made.length)window.WordamiPatternApplicationContent=Object.freeze({version,language:code,units:made,scope:'Extra controlled practice; no new CEFR award, course gate or word-review schedule.',languageReview:'pending'});};
const scene=(kind,extra,label)=>label?{kind,...extra,label}:{kind,...extra};
const phase=(who,act,when,tag,label)=>scene('phase',{who,act,when,tag},label);
const capital=text=>text[0].toUpperCase()+text.slice(1);
if(LANG.code==='es'){
 const thing=(act,item,many,label)=>scene('thing',{act,item,many,tag:'yo'},label);
 const route=(where,label)=>scene('route',{where,tag:'nosotros'},label);
 const price=(item,amount,label)=>scene('price',{item,amount,tag:'yo'},label);
 const gift=(who,tag,label)=>scene('gift',{who,tag},label);
 const deadline=(day,label)=>scene('deadline',{day},label);
 const lost=(noun,word)=>[capital(word)+' perdí.','{|'+noun+'} {|sí} {|yo|ya} '+word+' {perdí|he perdido}','{|'+noun+'} {|sí} '+word+' perdí yo','{|'+noun+'} no '+word+' encuentro'];
 const have=(noun,word)=>[capital(word)+' tengo yo.','{|'+noun+'} {|sí} {|yo|ya|aquí|yo aquí} '+word+' {tengo|traigo}','{|'+noun+'} {|sí} '+word+' {tengo|traigo} {yo|aquí|conmigo}'];
 const bought=(noun,word)=>[capital(word)+' compré.','{|'+noun+'} {|sí} {|yo|ya} {|me} '+word+' {compré|he comprado}','{|'+noun+'} {|sí} {|ya} '+word+' compré yo','{|'+noun+'} {|sí} {'+word+' acabo de comprar|acabo de comprar'+word+'}'];
 const ahead=(who,are,verb,first,more='')=>[first,'{|'+who+'} {|ya|ahorita|ahora} '+(are==='están'?'van':'va')+' a {'+verb+more+'} {|ahorita|ahora|al rato}','{|'+who+'} {|ya} '+are+' {por|a punto de} '+verb];
 const now=(who,form,first)=>[first,'{|'+who+'} {|ya|todavía|ahorita|ahora|ahora mismo|en este momento} '+form+' {|ahorita|ahora|en este momento}','{ahorita|ahora|ahora mismo|en este momento} {'+who+'} {|ya|todavía} '+form];
 const through=(place,first)=>[first,'{|nosotros|nosotras} {pasamos|fuimos|nos fuimos|caminamos|cruzamos|hemos pasado} por '+place];
 const paid=(word,named,nouns,amount,figure,first)=>{const sum='{'+amount+' pesos|'+figure+' pesos|$'+figure+'|$'+figure+' pesos}';return [first,'{|yo|ya|'+named+'} {|me} '+word+' compré {por|en|a} '+sum,'{|yo} '+word+' compré y pagué '+sum,'{|yo|ya} compré {'+nouns+'} {por|en|a} '+sum,'{|yo} pagué '+sum+' por {'+nouns+'}'];};
 const present=(who,first)=>[first,'{este regalo|el regalo|este|} es para {'+who+'}','{este|} es {un|el} regalo para {'+who+'}','{tengo|traigo} un regalo para {'+who+'}','{un regalo|} para {'+who+'}'];
 const PHASE='Say where things stand: about to happen, happening now, or finished. Use ir a, estar or a past form.',ASKED='Someone asks you about this. Answer with lo, la, los or las: ',ROUTE='Say which way the two of you went. Use por or para.',GIFT='Say who the present is for. Use por or para.';
 build('es',1,[
 {id:'u54',title:'Answer with lo, la, los or las',rule:'You don’t need to name the thing again. Lo, la, los and las match it (one or several, masculine or feminine) and go before the verb.',models:['¿El libro? Lo tengo yo.','¿La llave? La perdí.','¿Los boletos? Los compré en línea.','¿Las tortillas? Las traigo yo.','Perdí mi llave','Compré una camisa'],
  interpret:[['book-have','¿El libro? Lo tengo yo.',thing('have','book',false)],['key-lost','¿La llave? La perdí.',thing('lost','key',false)],['tickets-online','¿Los boletos? Los compré en línea.',thing('online','ticket',true)],['tortillas-bring','¿Las tortillas? Las traigo yo.',thing('bring','tortilla',true)]],
  produce:[
   ['lost-tickets','lost',ASKED+'you’ve lost them.',thing('lost','ticket',true,'¿Los boletos?'),lost('los boletos','los'),'Los boletos is masculine and there are several, so the short word is los. It goes before the verb: Los perdí.'],
   ['lost-keys','lost',ASKED+'you’ve lost them.',thing('lost','key',true,'¿Las llaves?'),lost('las llaves','las'),'Las llaves is feminine and there are several, so the short word is las. It goes before the verb: Las perdí.'],
   ['lost-book','lost',ASKED+'you’ve lost it.',thing('lost','book',false,'¿El libro?'),lost('el libro','lo'),'El libro is masculine and there is only one, so the short word is lo. It goes before the verb: Lo perdí.'],
   ['bought-shirt','bought',ASKED+'you bought it.',thing('bought','shirt',false,'¿La camisa?'),bought('la camisa','la'),'La camisa is feminine and there is only one, so the short word is la: La compré.'],
   ['bought-tortillas','bought',ASKED+'you bought them.',thing('bought','tortilla',true,'¿Las tortillas?'),bought('las tortillas','las'),'Las tortillas is feminine and there are several, so the short word is las: Las compré.'],
   ['bought-phone','bought',ASKED+'you bought it.',thing('bought','phone',false,'¿El celular?'),bought('el celular','lo'),'El celular is masculine and there is only one, so the short word is lo: Lo compré.'],
   ['have-key','have',ASKED+'you have it.',thing('have','key',false,'¿La llave?'),have('la llave','la'),'La llave is feminine and there is only one: La tengo. Adding yo at the end stresses that you are the one who has it.'],
   ['have-tickets','have',ASKED+'you have them.',thing('have','ticket',true,'¿Los boletos?'),have('los boletos','los'),'Los boletos is masculine and there are several: Los tengo. Adding yo at the end stresses that you are the one who has them.'],
   ['have-keys','have',ASKED+'you have them.',thing('have','key',true,'¿Las llaves?'),have('las llaves','las'),'Las llaves is feminine and there are several: Las tengo. Adding yo at the end stresses that you are the one who has them.']
  ],spoken:[['¿El libro? Lo tengo yo.',thing('have','book',false),'Repeat the question about the book, then say that you have it.'],['¿La llave? La perdí.',thing('lost','key',false),'Repeat the question about the key, then say that you lost it.'],['¿Las tortillas? Las traigo yo.',thing('bring','tortilla',true),'Repeat the question about the tortillas, then say that you’ll bring them.']]},
 {id:'u56',title:'Say what is about to happen, happening now or finished',rule:'Ir a + verb looks ahead. Estar + the ‑ando or ‑iendo form says it is happening right now. The past form says it is finished. On the line under the picture, the dot is now.',models:['Estoy trabajando.','Mi papá está durmiendo.','Los niños están jugando en el patio.','Vamos a comer','Vas a trabajar','Mi hermana cocinó arroz.','Ellos trabajaron todo el día.','Comí pollo'],
  interpret:[['dad-sleeping','Mi papá está durmiendo.',phase('dad','sleep','now','mi papá')],['children-playing','Los niños están jugando en el patio.',phase('children','yard','now','los niños')],['sister-cooked','Mi hermana cocinó arroz.',phase('sister','cook','done','mi hermana')],['us-eat','Vamos a comer',phase('us','eat','next','nosotros')]],
  produce:[
   ['sister-will-eat','next',PHASE,phase('sister','eat','next','mi hermana','comer'),ahead('Mi hermana|Ella','está','comer','Mi hermana va a comer.','|empezar a comer'),'She hasn’t started yet, so look ahead with va a + the dictionary form: va a comer.'],
   ['dad-will-work','next',PHASE,phase('dad','work','next','mi papá','trabajar'),ahead('Mi papá|Papá|Mi padre|Él','está','trabajar','Mi papá va a trabajar.','|empezar a trabajar'),'The work is still to come: va a trabajar. Keep the a between va and the verb.'],
   ['children-will-sleep','next',PHASE,phase('children','sleep','next','los niños','dormir'),ahead('Los niños|Ellos','están','dormir','Los niños van a dormir.').concat('{|Los niños|Ellos} {|ya|ahorita|ahora} {se van a dormir|van a dormirse} {|ahorita|ahora|al rato}'),'There are two children, so va becomes van: van a dormir. They aren’t asleep yet.'],
   ['sister-working','now',PHASE,phase('sister','work','now','mi hermana','trabajar'),now('Mi hermana|Ella','está trabajando {|en la computadora}','Mi hermana está trabajando.'),'She is in the middle of it, so use está + trabajando. Mi hermana trabaja is good Spanish too, but it usually means that she works in general, for example that she has a job.'],
   ['children-sleeping','now',PHASE,phase('children','sleep','now','los niños','dormir'),now('Los niños|Ellos','{están durmiendo|están dormidos}','Los niños están durmiendo.'),'There are two children, so use están, then durmiendo. The o of dormir changes to u here.'],
   ['brother-playing','now',PHASE,phase('brother','play','now','mi hermano','jugar'),now('Mi hermano|Él','está jugando {|futbol|fútbol|al futbol|al fútbol|con la pelota|a la pelota|con un balón}','Mi hermano está jugando.'),'He is in the middle of it: está + jugando. The person decides está; jugando never changes.'],
   ['me-ate','done',PHASE,phase('me','eat','done','yo','comer'),['Comí.','{|yo} {|ya} {comí|he comido|terminé de comer|acabé de comer}','{|yo} acabo de comer'],'The plate is empty, so the meal is finished: comí. The ending already says “I”, so you don’t need yo.'],
   ['me-slept','done',PHASE,phase('me','sleep','done','yo','dormir'),['Dormí.','{|yo} {|ya} {dormí|he dormido} {|bien|mucho}'],'You’re out of bed, so the sleep is over: dormí, with an accent on the last vowel.'],
   ['parents-worked','done',PHASE,phase('parents','work','done','mis padres','trabajar'),['Mis padres trabajaron.','{|Mis papás|Mis padres|Ellos} {|ya} {trabajaron|trabajaron todo el día|han trabajado|terminaron de trabajar|acabaron de trabajar}','{|Mis papás|Mis padres|Ellos} acaban de trabajar'],'The work is finished and two people did it. Trabajar is an ‑ar verb, so the ending is ‑aron: trabajaron.']
  ],spoken:[['Mi papá está durmiendo.',phase('dad','sleep','now','mi papá'),'Say what your dad is doing right now.'],['Vamos a comer',phase('us','eat','next','nosotros'),'Say what the two of you are about to do.'],['Mi hermana cocinó arroz.',phase('sister','cook','done','mi hermana'),'Say that your sister cooked rice.']]},
 {id:'u57',title:'Choose para for the goal and por for the route or price',rule:'Use para for where something is headed: a person or a deadline. Use por for the route you take and for the price you pay.',models:['Este regalo es para ti.','Necesito el informe para el viernes.','Pasamos por el centro.','Lo compré por cien pesos.'],
  interpret:[['gift-you','Este regalo es para ti.',gift('you','tú')],['report-friday','Necesito el informe para el viernes.',deadline('viernes')],['route-centre','Pasamos por el centro.',route('centre')],['price-hundred','Lo compré por cien pesos.',price('book',100)]],
  produce:[
   ['gift-mum','goal',GIFT,gift('mum','mi mamá','el regalo'),present('mi mamá|mi madre|mamá','Este regalo es para mi mamá.'),'The present is headed for your mum, and para points to the person who gets it.'],
   ['gift-brother','goal',GIFT,gift('brother','mi hermano','el regalo'),present('mi hermano','Este regalo es para mi hermano.'),'Para points to the person who gets the present: para mi hermano.'],
   ['report-monday','goal','Say what you need and by when.',deadline('lunes','el informe'),['Necesito el informe para el lunes.','{|yo} {necesito|quiero} {|tener} {el|este|un|mi} {informe|reporte} para {el|este} lunes','para {el|este} lunes {necesito|quiero} {el|este|un|mi} {informe|reporte}','{|yo} lo {necesito|quiero} para {el|este} lunes','{el|este} {informe|reporte} es para {el|este} lunes'],'A deadline is a goal in time, so it takes para: para el lunes means “by Monday”.'],
   ['route-park','route',ROUTE,route('park','el parque'),through('{el|un} parque','Pasamos por el parque.'),'The park is on your way, not where you end up, so use por: por el parque.'],
   ['route-market','route',ROUTE,route('market','el mercado'),through('{el|un} mercado','Pasamos por el mercado.'),'The market is on your way, not where you end up, so use por: por el mercado.'],
   ['route-beach','route',ROUTE,route('beach','la playa'),through('{la|una} playa','Pasamos por la playa.'),'Use por for the route you take. Playa is feminine, so it is por la playa.'],
   ['price-shirt','price','Say that you bought it and how much you paid.',price('shirt',50,'la camisa'),paid('la','la camisa','la camisa|esta camisa|una camisa','cincuenta','50','La compré por cincuenta pesos.'),'Por goes before the price you pay, and la stands for la camisa. You’ll also hear en cincuenta pesos.'],
   ['price-shoes','price','Say that you bought them and how much you paid.',price('shoes',100,'los tenis'),paid('los','los tenis|los zapatos','los tenis|estos tenis|unos tenis|los zapatos|estos zapatos|unos zapatos','cien','100','Los compré por cien pesos.'),'Por goes before the price you pay, and los stands for los tenis. You’ll also hear en cien pesos.'],
   ['price-bread','price','Say that you bought it and how much you paid.',price('bread',20,'el pan'),paid('lo','el pan','el pan|este pan|un pan|pan','veinte','20','Lo compré por veinte pesos.'),'Por goes before the price you pay, and lo stands for el pan. You’ll also hear en veinte pesos.']
  ],spoken:[['Este regalo es para ti.',gift('you','tú'),'Give the present to your friend and say who it is for.'],['Pasamos por el centro.',route('centre'),'Say that the two of you went through the centre.'],['Lo compré por cien pesos.',price('book',100),'Say that you bought it and how much you paid.']]}
 ]);return;}
if(LANG.code==='fr'){
 const trip=(who,way,tag,label)=>scene('trip',{who,way,tag},label);
 const dated=(who,way,tag,when)=>scene('trip',{who,way,tag,when});
 const stock=(item,count,label)=>scene('stock',{item,count,before:'avant',now:'maintenant'},label);
 const pair=(have,lack,label)=>scene('pair',{have,lack},label);
 const went=(who,named,are,done,tail,first)=>[first,'{'+who+'} '+are+' {|déjà} '+done+' {|'+tail+'}','{'+(are==='sont'?'c\'est|ce sont':'c\'est')+'} {'+named+'} qui '+are+' '+done+' {|'+tail+'}'];
 const next=(who,verb,first,tail='')=>[first,'{'+who+'} {va|va bientôt|est sur le point de|s\'apprête à} '+verb+' {|'+tail+'}','{'+who+'} va '+verb+' {bientôt|maintenant|tout de suite}'];
 const during=(who,are,verb,present,first)=>[first,'{|en ce moment} {'+who+'} '+are+' {|encore} en train de '+verb+' {|en ce moment}','{'+who+'} '+present+' en ce moment','en ce moment {'+who+'} '+present];
 const just=(who,verb,first,tail='')=>[first,'{'+who+'} vient {|juste|tout juste} '+verb+' {|'+tail+'}'];
 const both=(have,lack,first)=>{const yes='{il y a|on a|j\'ai|nous avons} '+have,no='il n\'y a pas|on n\'a pas|je n\'ai pas|nous n\'avons pas';return [first,yes+' {|mais|et} {'+no+'|pas} '+lack,'{'+no+'} '+lack+' {|mais|et} '+yes];};
 const gone=(noun,some,of,first)=>[first,'{|maintenant} {il n\'y a|on n\'a|je n\'ai|nous n\'avons|il ne reste|il ne nous reste|il ne me reste} plus {|du tout} '+of+' {|maintenant}','{'+noun+'|'+some+'} il n\'y en a plus'];
 const left=(that,amount,first)=>{const some='{il reste|il nous reste|il me reste|il y a|on a|j\'ai|nous avons} ';return [first,'{|maintenant} {il ne reste|il ne nous reste|il ne me reste|il n\'y a|on n\'a|je n\'ai|nous n\'avons} {|plus} '+that+' {|maintenant}','{|maintenant} '+some+'{seulement|juste} '+amount,some+amount+' seulement'];};
 const BROTHER='Il|Mon frère|Mon frère il',SISTER='Elle|Ma sœur|Ma sœur elle',DAD='Il|Mon père|Mon père il|Papa',MUM='Elle|Ma mère|Ma mère elle|Maman',PARENTS='Ils|Mes parents|Mes parents ils|Mon père et ma mère|Ma mère et mon père',SISTERS='Elles|Mes sœurs|Mes sœurs elles|Mes deux sœurs';
 const BOTH_PARENTS='mes parents|mon père et ma mère|ma mère et mon père',BOTH_SISTERS='mes sœurs|mes deux sœurs';
 const HERE='chez moi|chez nous|ici|me voir|nous voir|me voir chez moi|me rendre visite|à la maison',AWAY='de la maison|de chez nous|en voyage|en vacances';
 const PHASE='Say where things stand: about to happen, in the middle of it, or only just done. Use aller, être en train de or venir de.',PAIR='Say what there is and what there isn’t.',GONE='Look at the two shelves. Say what has run out now, and name it.',LEFT='Look at the two shelves. Say that only this much is left now.';
 build('fr',1,[
 {id:'u43',title:'Say who left, came or went home',rule:'Partir (to leave), venir (to come) and rentrer (to go home) make their past with être, and the done form matches the person: nothing extra for one man, e for one woman, s for a group, es for a group of women only. A mixed group takes s.',models:['elle est partie','ils sont venus hier','nous sommes rentrés','il est né en mai','Hier, je suis allé au marché','je suis resté à la maison'],
  interpret:[['she-left','elle est partie',trip('sister','left','ma sœur')],['they-came','ils sont venus hier',dated('brothers','came','mes frères','hier')],['we-home','nous sommes rentrés',trip('us','home','nous')],['born-may','il est né en mai',dated('baby','born','','mai')]],
  produce:[
   ['brother-left','left','Say who has left.',trip('brother','left','mon frère','partir'),went(BROTHER,'mon frère','est','parti',AWAY+'|de chez lui','Mon frère est parti.'),'Partir makes its past with être. For one man, add nothing: parti.'],
   ['parents-left','left','Say who has left.',trip('parents','left','mes parents','partir'),went(PARENTS,BOTH_PARENTS,'sont','partis',AWAY+'|de chez eux','Mes parents sont partis.'),'A man and a woman together take the masculine plural, so add s: partis. You don’t hear it.'],
   ['sisters-left','left','Say who has left.',trip('sisters','left','mes sœurs','partir'),went(SISTERS,BOTH_SISTERS,'sont','parties',AWAY+'|de chez elles','Mes sœurs sont parties.'),'For a group of women only, add es: parties. You don’t hear the ending.'],
   ['sister-came','came','Say who came to see you.',trip('sister','came','ma sœur','venir'),went(SISTER,'ma sœur','est','venue',HERE,'Ma sœur est venue.'),'Venir also takes être, and its done form is venu. Add e for one woman: venue.'],
   ['brother-came','came','Say who came to see you.',trip('brother','came','mon frère','venir'),went(BROTHER,'mon frère','est','venu',HERE,'Mon frère est venu.'),'Venir also takes être, and its done form is venu. For one man, add nothing.'],
   ['sisters-came','came','Say who came to see you.',trip('sisters','came','mes sœurs','venir'),went(SISTERS,BOTH_SISTERS,'sont','venues',HERE,'Mes sœurs sont venues.'),'For a group of women only, add es: venues. It sounds the same as venu.'],
   ['dad-home','home','Say who has gone home.',trip('dad','home','mon père','rentrer'),went(DAD,'mon père|papa','est','rentré','à la maison|chez lui|chez nous','Mon père est rentré.'),'Rentrer, to go home, takes être here. For one man, add nothing: rentré.'],
   ['mum-home','home','Say who has gone home.',trip('mum','home','ma mère','rentrer'),went(MUM,'ma mère|maman','est','rentrée','à la maison|chez elle|chez nous','Ma mère est rentrée.'),'Rentrer, to go home, takes être here. Add e for one woman: rentrée.'],
   ['parents-home','home','Say who has gone home.',trip('parents','home','mes parents','rentrer'),went(PARENTS,BOTH_PARENTS,'sont','rentrés','à la maison|chez eux|chez nous','Mes parents sont rentrés.'),'A man and a woman together take the masculine plural, so add s: rentrés.']
  ],spoken:[['elle est partie',trip('sister','left','ma sœur'),'Say that she left.'],['ils sont venus hier',dated('brothers','came','mes frères','hier'),'Say that they came yesterday.'],['nous sommes rentrés',trip('us','home','nous'),'Say that the two of you went home.']]},
 {id:'u47',title:'Say what is about to happen, under way or only just done',rule:'Aller + verb looks ahead. Être en train de + verb stresses that it is under way right now. Venir de + verb says it has only just happened. On the line under the picture, the dot is now.',models:['je suis en train de manger','je viens d\'arriver','il vient de partir','On va manger','Je vais voyager'],
  interpret:[['me-eating','je suis en train de manger',phase('me','eat','now','moi')],['me-arrived','je viens d\'arriver',phase('me','arrive','done','moi')],['he-left','il vient de partir',phase('brother','leave','done','mon frère')],['we-eat','On va manger',phase('us','eat','next','nous')]],
  produce:[
   ['brother-will-leave','next',PHASE,phase('brother','leave','next','mon frère','partir'),next(BROTHER,'partir','Il va partir.',AWAY),'He is still at the door, so look ahead with va + the dictionary form: va partir. French needs no extra word for the “to” in “going to”.'],
   ['sister-will-eat','next',PHASE,phase('sister','eat','next','ma sœur','manger'),next(SISTER,'manger','Elle va manger.'),'She hasn’t started her meal yet, so look ahead: va + the dictionary form, manger.'],
   ['dad-will-cook','next',PHASE,phase('dad','cook','next','mon père','cuisiner'),next(DAD,'{cuisiner|faire la cuisine}','Il va cuisiner.'),'He hasn’t started yet, so look ahead: va + the dictionary form, cuisiner.'],
   ['dad-sleeping','now',PHASE,phase('dad','sleep','now','mon père','dormir'),during(DAD,'est','dormir','dort','Il est en train de dormir.'),'He is in the middle of it: est en train de dormir. Il dort is good French too, but it doesn’t stress “right now”.'],
   ['sister-cooking','now',PHASE,phase('sister','cook','now','ma sœur','cuisiner'),during(SISTER,'est','{cuisiner|faire la cuisine}','{cuisine|fait la cuisine}','Elle est en train de cuisiner.'),'She is in the middle of it: est en train de cuisiner. Elle cuisine is good French too, but it can also mean that she cooks in general.'],
   ['parents-eating','now',PHASE,phase('parents','eat','now','mes parents','manger'),during(PARENTS,'sont','manger','mangent','Ils sont en train de manger.'),'There are two of them, so est becomes sont: sont en train de manger. The words en train de never change.'],
   ['sister-just-left','done',PHASE,phase('sister','leave','done','ma sœur','partir'),just(SISTER,'de partir','Elle vient de partir.',AWAY),'She is only just out of the door: vient de + the dictionary form. Elle est partie is true too, but it doesn’t say “just”.'],
   ['brother-just-arrived','done',PHASE,phase('brother','arrive','done','mon frère','arriver'),just(BROTHER,'d\'arriver','Il vient d\'arriver.','à la maison|chez lui|chez nous|chez moi'),'He has only just got there: vient de + arriver. De becomes d’ before a vowel.'],
   ['mum-just-ate','done',PHASE,phase('mum','eat','done','ma mère','manger'),just(MUM,'de {|finir de|terminer de} manger','Elle vient de manger.'),'The plate is empty and she has only just finished: vient de manger. Elle a mangé is true too, but it doesn’t say “just”.']
  ],spoken:[['je suis en train de manger',phase('me','eat','now','moi'),'Say that you’re in the middle of eating.'],['je viens d\'arriver',phase('me','arrive','done','moi'),'Say that you’ve only just arrived.'],['il vient de partir',phase('brother','leave','done','mon frère'),'Say that he has only just left.']]},
 {id:'u82',title:'Say what there is, what has run out and how little is left',rule:'When something isn’t there, du, de la, de l’ and des become de, or d’ before a vowel. Ne … pas says there isn’t any, ne … plus says there isn’t any left, and ne … que means “only”.',models:['il ne reste que deux places','je ne fume plus','Il n\'y a pas d\'eau chaude','Je n\'ai plus de batterie','il n\'y a pas de réseau','Je ne mange pas de viande','du pain','de l\'eau'],
  interpret:[['no-hot-water','Il n\'y a pas d\'eau chaude',scene('service',{what:'hot-water'})],['battery-empty','Je n\'ai plus de batterie',scene('service',{what:'battery'})],['two-seats','il ne reste que deux places',scene('service',{what:'seats'})],['no-network','il n\'y a pas de réseau',scene('service',{what:'network'})]],
  produce:[
   ['milk-no-apples','have',PAIR,pair('milk','apple','le lait · les pommes'),both('du lait','de {pommes|pomme}','Il y a du lait, mais il n\'y a pas de pommes.'),'The milk is there: du lait. After pas, des becomes de: pas de pommes.'],
   ['water-no-milk','have',PAIR,pair('water','milk','l\'eau · le lait'),both('de l\'eau','de lait','Il y a de l\'eau, mais il n\'y a pas de lait.'),'The water is there: de l’eau. After pas, du becomes de: pas de lait.'],
   ['salad-no-meat','have',PAIR,pair('salad','meat','la salade · la viande'),both('{de la|une} salade','de viande','Il y a de la salade, mais il n\'y a pas de viande.'),'The salad is there: de la salade. After pas, de la becomes de: pas de viande.'],
   ['butter-gone','gone',GONE,stock('butter',0,'le beurre'),gone('le beurre','du beurre','de beurre','Il n\'y a plus de beurre.'),'There was some before and now there is none left, so use plus, not pas. Du becomes de: plus de beurre.'],
   ['sugar-gone','gone',GONE,stock('sugar',0,'le sucre'),gone('le sucre','du sucre','de sucre','Il n\'y a plus de sucre.'),'There was some before and now there is none left, so use plus, not pas. Du becomes de: plus de sucre.'],
   ['water-gone','gone',GONE,stock('water',0,'l\'eau'),gone('l\'eau','de l\'eau','d\'eau','Il n\'y a plus d\'eau.'),'There was some before and now there is none left, so use plus, not pas. De l’ becomes d’ before a vowel: plus d’eau.'],
   ['two-apples-left','left',LEFT,stock('apple',2,'les pommes'),left('que {deux|2} pommes','{deux|2} pommes','Il ne reste que deux pommes.'),'Ne goes before the verb and que before the number: il ne reste que deux pommes. This means “only”, so there is no pas.'],
   ['one-croissant-left','left',LEFT,stock('croissant',1,'les croissants'),left('{qu\'un|qu\'un seul} croissant','{un|un seul} croissant','Il ne reste qu\'un croissant.').concat('{il reste|il nous reste|il me reste} un seul croissant'),'Ne … que means “only”, and que becomes qu’ before un: il ne reste qu’un croissant.'],
   ['one-egg-left','left',LEFT,stock('egg',1,'les œufs'),left('{qu\'un|qu\'un seul} œuf','{un|un seul} œuf','Il ne reste qu\'un œuf.').concat('{il reste|il nous reste|il me reste} un seul œuf'),'Ne … que means “only”, and que becomes qu’ before un: il ne reste qu’un œuf.']
  ],spoken:[['Il n\'y a pas d\'eau chaude',scene('service',{what:'hot-water'}),'Say what is wrong with the water.'],['Je n\'ai plus de batterie',scene('service',{what:'battery'}),'Say what has happened to your phone.'],['il ne reste que deux places',scene('service',{what:'seats'}),'Say how many seats are left.']]}
 ]);return;}
if(LANG.code!=='lt')return;
const cue=(kind,extra={})=>({kind,...extra});
const interpret=(id,cardId,scene)=>({id,cardId,scene});
const write=(id,group,prompt,scene,accept,why)=>({id,group,prompt,scene,accept,why});
const call=(person,action='come')=>cue('call',{person,action});
const missing=object=>cue('missing',{object});
const place=where=>cue('place',{where});
const move=(direction,vehicle=false)=>cue('move',{direction,vehicle});
const building=(object,finished)=>cue('building',{object,finished});
const units=[
 {id:'u60',version:1,title:'Call someone, explain what is missing and say where',rule:'The ending changes with the job a word does. Use the calling form for the person you address, a missing-thing pattern, and the learned location forms.',models:['u60a-1:0','u60a-1:1','u60a-1:3','u60b-1:0','u60b-1:1','u60b-1:2','u60c-1:0','u60c-1:2'],
  interpret:[interpret('jonas','u60a-1:0',call('Jonas')),interpret('petras','u60a-1:1',call('Petras','hear')),interpret('time','u60b-1:0',missing('time')),interpret('money','u60b-1:1',missing('money'))],
  produce:[
   write('call-petras','call','Call the person over.',call('Petras'),['Petrai, ateik čia!','Petrai, ateik!'],'Call Petras with Petrai. Use the come-here pattern from the Jonas example.'),
   write('call-dad','call','Call this family member over.',call('tėtis'),['Tėti, ateik čia!','Tėti, ateik!'],'Tėti is the calling form for Dad. The rest of the come-here pattern stays the same.'),
   write('look-jonas','call','Get the person to look.',call('Jonas','look'),['Jonai, žiūrėk!'],'Use Jonai when addressing Jonas, with the look pattern learned with Tėti.'),
   write('no-money','missing','Tell someone what is unavailable.',missing('money'),['Nėra pinigų.','Neturiu pinigų.'],'Pinigų is the learned money form in the absence pattern.'),
   write('no-tea','missing','Tell someone what is unavailable.',missing('tea'),['Nėra arbatos.','Neturiu arbatos.'],'Use the learned arbatos form with the absence pattern; do not copy the whole cup-of-tea phrase.'),
   write('no-time','missing','Explain what you do not have.',missing('time'),['Neturiu laiko.','Nėra laiko.'],'Combine Neturiu with the learned laiko form.'),
   write('play-city','place','Tell someone where the children are playing.',place('city'),['Vaikai žaidžia mieste.'],'Mieste is the learned city location form. Keep the children-playing meaning.'),
   write('play-big-yard','place','Tell someone where the children are playing.',place('big-yard'),['Vaikai žaidžia dideliame kieme.'],'Keep dideliame next to kieme; both are learned location forms.'),
   write('live-city','place','Say where you live.',place('live-city'),['Gyvenu mieste.','Aš gyvenu mieste.'],'Use the city location form mieste with the learned first-person Gyvenu pattern.')
  ],spoken:[{cardId:'u60a-1:0',scene:call('Jonas'),prompt:'Call Jonas over.'},{cardId:'u60a-1:1',scene:call('Petras','hear'),prompt:'Address Petras and check whether he hears you.'},{cardId:'u60a-1:3',scene:call('tėtis','look'),prompt:'Ask Dad to look.'}]},
 {id:'u63',version:1,title:'Use prefixes to describe a changed route',rule:'Watch where the route starts and ends. Keep going in, going out and going past distinct; a car uses the learned driving form.',models:['u63a-1:0','u63a-1:1','u63a-1:3','u63b-1:0','u63b-1:1','u63b-1:3','u3c-1:0'],
  interpret:[interpret('walk-in','u63a-1:0',move('in')),interpret('walk-out','u63a-1:1',move('out')),interpret('drive-in','u63b-1:0',move('in',true)),interpret('drive-past','u63b-1:3',move('past',true))],
  produce:[
   write('want-in','walk','Say which movement you want to make.',move('in'),['Noriu įeiti.','Aš noriu įeiti.'],'Combine the familiar Noriu pattern with įeiti for going in.'),
   write('want-out','walk','Say which movement you want to make.',move('out'),['Noriu išeiti.','Aš noriu išeiti.'],'Use išeiti when the route goes out of the building.'),
   write('want-past','walk','Say which movement you want to make.',move('past'),['Noriu praeiti.','Aš noriu praeiti.'],'Use praeiti for going past, without entering.'),
   write('drive-in','drive','Say what you want to do with the car.',move('in',true),['Noriu įvažiuoti.','Aš noriu įvažiuoti.'],'The car goes in: use įvažiuoti.'),
   write('drive-away','drive','Say what you want to do with the car.',move('out',true),['Noriu išvažiuoti.','Aš noriu išvažiuoti.'],'The route leaves the building: use išvažiuoti.'),
   write('drive-past','drive','Say what you want to do with the car.',move('past',true),['Noriu pravažiuoti.','Aš noriu pravažiuoti.'],'Use the driving-past form pravažiuoti.'),
   write('name-in','movement','Name the movement shown.',move('in'),['įeiti'],'The arrow ends inside the building.'),
   write('name-out','movement','Name the movement shown.',move('out'),['išeiti'],'The arrow starts inside and ends outside.'),
   write('name-past','movement','Name the movement shown.',move('past'),['praeiti'],'The route goes past the building without entering.')
  ],spoken:[{cardId:'u63b-1:0',scene:move('in',true),prompt:'Name the car movement.'},{cardId:'u63a-1:1',scene:move('out'),prompt:'Name the walking movement.'},{cardId:'u63b-1:3',scene:move('past',true),prompt:'Name the car movement.'}]},
 {id:'u96',version:1,title:'Describe a result or work still in progress',rule:'Keep work in progress distinct from a finished result. Reuse the learned forms with a different compatible building noun.',models:['u96a-1:0','u96a-1:1','u96a-1:2','u96a-1:3','u96b-1:3','u96b-1:4'],
  interpret:[interpret('house-progress','u96a-1:2',building('house',false)),interpret('bridge-finished','u96a-1:3',building('bridge',true)),interpret('book-progress','u96a-1:0',building('book',false)),interpret('book-finished','u96a-1:1',building('book',true))],
  produce:[
   write('house-finished','result','Describe the building and its state.',building('house',true),['pastatytas namas'],'Use the learned finished-building form pastatytas with namas.'),
   write('bridge-finished','result','Describe the building and its state.',building('bridge',true),['pastatytas tiltas'],'Keep the completed result: pastatytas tiltas.'),
   write('bridge-progress','progress','Describe the building and its state.',building('bridge',false),['statomas tiltas'],'Reuse statomas with the compatible masculine noun tiltas. It is still being built.'),
   write('house-progress','progress','Describe the building and its state.',building('house',false),['statomas namas'],'Statomas describes work still in progress.'),
   write('book-done','reading','Describe the book and its state.',building('book',true),['perskaityta knyga'],'Perskaityta agrees with knyga and describes a finished reading result.'),
   write('book-progress','reading','Describe the book and its state.',building('book',false),['skaitoma knyga'],'Skaitoma agrees with knyga and describes reading in progress.')
  ],spoken:[{cardId:'u96a-1:2',scene:building('house',false),prompt:'Describe the house and its state.'},{cardId:'u96a-1:3',scene:building('bridge',true),prompt:'Describe the bridge and its state.'},{cardId:'u96a-1:1',scene:building('book',true),prompt:'Describe the book and its state.'}]}
];
window.WordamiPatternApplicationContent=Object.freeze({version:1,language:LANG.code,units,scope:'Extra controlled practice; no new CEFR award, course gate or word-review schedule.',languageReview:'pending'});
})();
