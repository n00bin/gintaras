"""3.203/3.204 yes/no reply fairness in every Lithuanian conversation (from the independent 3.202 review).

In-page, with each reply line's real partner line (the call the Check button makes: replyOk -> replyJudge -> replyVerdict):
1. NATURAL: natural short answers that keep every part the reply asks for must be accepted, and never titled "Nearly";
2. GUARD: wrong yes/no, meaning flips, fragments, a verb alone where the reply needs a second part, a noun or adverb taken
   for the question's verb, a "Taip," before a line that says no, a bare yes/no to an either/or question, a dangling
   pronoun: must be refused;
3. SWEEP over every reply line (m and f): every line's own words accepted; no "Taip, " in front of a line that says no
   accepted; no Taip/Ne swap accepted; no bare Taip./Ne. accepted after an either/or or WH question; no accepted answer
   titled "Nearly" whose note says it is right in another way (aš / esu left out, words moved);
4. UI: a sample typed into #cin with the real Check button at 320px agrees with the in-page verdict.
Writes output/reply-yesno-3.235/verification.json.
"""
from pathlib import Path
import sys, json, hashlib, http.server, threading
from functools import partial
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')
R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / 'tools'))
from check_moving_shopping_context import Quiet, ready, FOUNDATIONS_SEED, SETUP

O = R / 'output/reply-yesno-3.235'
O.mkdir(parents=True, exist_ok=True)
FILES = ['index.html', 'sw.js', 'lang/lt.js', 'lithuanian-dialogue-context.js']
H = lambda: {f: hashlib.sha256((R / f).read_bytes()).hexdigest() for f in FILES}

NATURAL = [
           # (3.222) 3.220 re-review: commas kept without the who-word, ir / nei pairs, set phrases, jus the object
           ('cv29:7', ['Einu, nors šalta!']), ('cv13:7', ['Ne, autobusu važiuosiu.']), ('cv11:5o0', ['Ne, į darbą einu.']), ('cv28:3o1', ['Ne, vairuoti nemoku.']),
           ('cv55:7', ['Ačiū! Iškepsiu pyragą ir pavaišinsiu jus.']), ('cv24:3', ['Juodas ir didelis.']),
           ('cv70:1', ['Matau, kad jums labai skaudu, ir tai suprantama. Bet nenorėčiau nei į vieną pusę stoti. Jūs abi man labai brangios.']),
           ('cv64:7', ['Negaliu pažadėti to, ko nežinau, ir nenoriu jūsų klaidinti. Galiu pažadėti, kad patys darbuotojai pirmiausia sužinos apie bet kokius pokyčius.']),
           # (3.220) 3.219 review: fair orders, an extra or dropped who-word, the partner's name left out
           ('cv8:13', ['Puiku, ačiū labai!']), ('cv24:14', ['Ačiū labai! Viso gero!']), ('cv51:1', ['Graikija graži, bet paplūdimyje man nuobodu. Norėčiau į kalnus.']),
           ('cv47:5', ['Ne, aš visada laikau telefoną su savimi. Prašau grąžinti pinigus.']), ('cv11:7', ['Aš grįžtu namo ir aš gaminu vakarienę.']),
           ('cv63:1', ['Neturiu jokio pasiteisinimo. Visiškai pamiršau, ir man dėl to labai gėda.']), ('cv53:1', ['Labas. Labai atsiprašau, kad neatėjau į tavo gimtadienį.']),
           ('cv60:1', ['Nuoširdžiai užjaučiu. Net neįsivaizduoju, kaip tau dabar sunku.']),
('cv17:3', ['Taip, truputį.', 'Truputį kalbu.', 'Kalbu truputį.']), ('cv26:5', ['Tu kur dirbi?']), ('cv26:11', ['Tu kada baigi darbą?']), ('cv36:9', ['Taip, tinka. Aš kada galiu pradėti?']),
           ('cv14:9o1', ['Nepatiko.', 'Ne, nepatiko.', 'Ne, man nepatiko.']),
           ('cv28:1o1', ['Ne, negaliu. Aš turiu dirbti.', 'Negaliu. Turiu dirbti.']),
           ('cv34:13', ['Ateisiu.', 'Taip, ateisiu.', 'Puiki idėja! Ateisiu.']),
           ('cv21:3', ['Taip, aš irgi dirbu.', 'Aš irgi dirbu.', 'Taip, dirbu.']),
           ('cv21:1', ['Taip, dirbu.', 'Dirbu.', 'Taip, aš dirbu.']),
           ('cv35:3', ['Nuo vakar. Turiu.', 'Nuo vakar. Taip, turiu.']),
           ('cv26:1', ['Prašau.', 'Taip, laisva.']),
           ('cv22:7o0', ['Ne, ačiū. Noriu arbatos.', 'Nenoriu. Aš noriu arbatos.', 'Ne, arbatos.']),
           ('cv33:7', ['Ne, nereikia.', 'Ne, viskas gerai.']),
           ('cv31:8', ['Dar ne.', 'Ne, dar nemačiau.', 'Ne, dar nemačiau jūros.']),
           ('cv9:5o0', ['Nežinau.']),
           ('cv13:9o0', ['Taip, žinoma! Bus smagu!', 'Bus smagu!']),
           ('cv38:5', ['Turiu. Štai kvitas.', 'Taip, turiu. Štai kvitas.']),
           ('cv41:5', ['Taip, kepdavo pyragus.', 'Kepdavo pyragus.']),
           ('cv8:5o1', ['Ne, vienai.']),
           ('cv10:8o0', ['Aš esu alkanas!']), ('cv18:7o0', ['Aš matau!']), ('cv30:3o0-1', ['Aš nežinojau, kur yra restoranas.']),
           ('cv17:9', ['Gyvenu.']), ('cv25:10o2', ['Neturiu.']), ('cv32:5o1', ['Ne, man skauda nugarą.']), ('cv7:3o0', ['Labai patinka!']), ('cv22:5', ['Taip, esu.', 'Esu.']), ('cv10:8o0', ['Taip, esu.']),
           ('cv22:7o1', ['Noriu.', 'Taip, noriu.']),
           # (3.204) from the 3.203 review: a correct pronoun added to a question, and reviewed complete answers
           ('cv19:3', ['Ar jūs galite man padėti?']), ('cv22:5', ['Taip, aš alkanas!', 'Aš esu alkanas!']), ('cv0:3', ['Puikiai, ačiū.', 'Neblogai.']),
           ('cv10:4', ['Puikiai! O tau?', 'Gerai, ačiū. O tau?']), ('cv16:1o0', ['Puikiai! O tau?']), ('cv3:3o0', ['Aš norėčiau be dujų.']),
           ('cv35:9', ['Supratau. Labai ačiū!']), ('cv13:1', ['Aš vasarą važiuosiu prie jūros.']), ('cv10:4', ['Gerai, ačiū. O kaip tau?']),
           ('cv37:7', ['Taip. Ar galiu ateiti rytoj po darbo?']), ('cv40:1', ['Labas vakaras. Atsiprašau, jau vėlu ir muzika labai garsi.']),
           ('cv40:5', ['Ačiū. Gal darbo dienomis tyla nuo dešimtos?']), ('cv41:5', ['Taip, ji kepdavo pyragus.']), ('cv45:1', ['Vieną bilietą į Kauną, prašau.']), ('cv39:3', ['Man patinka jūra ir kalnai. Ir ten labai gražu.']), ('cv37:5', ['Ar galiu gyventi su šunimi?']), ('cv36:9', ['Taip, man tinka. Kada galiu pradėti?']), ('cv34:7', ['Kiek laiko tu čia gyveni?']), ('cv34:11', ['Rimtai? Papasakok daugiau.']),
           ('cv34:5', ['Aš esu iš Kanados. Iš kur tu esi?']), ('cv32:5o0', ['Taip, svaigsta galva.']), ('cv19:3', ['Jūs galite man padėti?']), ('cv31:12o0', ['Ne, jis lengvas.', 'Ne, ačiū. Šis lagaminas lengvas.']),
           ('cv31:10', ['Man labai patinka miškas ir jūra!']), ('cv13:9o0', ['Bus smagu!']),
           ('cv31:12o0', ['Šis lagaminas lengvas.']), ('cv32:5o0', ['Man svaigsta galva.']), ('cv28:1o1-1', ['Galiu padėti.']), ('cv27:8o0', ['Prašau. Man šalta.']),
           ('cv23:1', ['Vienas bilietas į Kauną, prašau.']), ('cv17:9', ['Taip, gyvenu Lietuvoje.']), ('cv5:1', ['Laba diena! Ar jūs turite obuolių?']),
           ('cv38:7', ['Ar jūs turite tokią pačią, tik mėlyną ir mažesnę?']), ('cv14:7', ['Taip, restorane.']), ('cv34:1', ['Taip, aš irgi mokausi.']),
           ('cv37:7', ['Taip, norėčiau. Ar galiu ateiti rytoj po darbo?']), ('cv19:12o0', ['Taip, kalbu. Aš mokausi lietuvių kalbos.']),
           ('cv68:5', ['Siūlau sąžiningai parodyti trijų šimtų dalyvių rezultatus ir paaiškinti, kaip kitais metais pasieksime daugiau.']), ('cv6:5o0', ['Gal septintą?', 'Septintą.']), ('cv34:1', ['Mokausi.', 'Taip, mokausi.']),
           ('cv13:7', ['Aš važiuosiu autobusu.', 'Ne, autobusu.']), ('cv17:11o0', ['Dirbu.']), ('cv25:10o0', ['Turiu brolį.', 'Aš turiu brolį.']),
           ('cv36:9', ['Tinka. Kada galiu pradėti?']), ('cv32:3', ['Kosėju. Ir man sloga.']), ('cv29:1', ['Ne, aš neinu, nes lyja.'])]
GUARD = [('cv7:3o0', ['Ne, nepatinka.', 'Nepatinka.']), ('cv7:3o1', ['Patinka.', 'Taip, patinka.']),
         ('cv25:10o2', ['Turiu.', 'Taip, turiu.']), ('cv25:10o0', ['Neturiu.', 'Turiu.', 'Taip, aš turiu.', 'Taip, turiu.']), ('cv25:10o1', ['Turiu.']),
         ('cv9:5o1', ['Neturiu.']), ('cv13:7', ['Taip, važiuosiu.', 'Važiuosiu.', 'Aš važiuosiu traukiniu.', 'Ne aš autobusu.']),
         ('cv22:7o0', ['Noriu.', 'Taip, noriu.']), ('cv22:7o1', ['Nenoriu.', 'Ne, nenoriu.', 'Prašau. Aš noriu.']),
         ('cv27:8o1', ['Noriu arbatos.', 'Taip, noriu.']), ('cv28:1o0', ['Negaliu.']), ('cv28:1o1', ['Galiu.', 'Taip, galiu.', 'Taip, aš negaliu. Aš turiu dirbti.']),
         ('cv17:9', ['Negyvenu.', 'Ne, negyvenu.']), ('cv18:7o0', ['Nematau.']), ('cv33:7', ['Reikia.', 'Taip, reikia.']),
         ('cv31:8', ['Mačiau.', 'Taip, mačiau.']), ('cv32:5o1', ['Taip, skauda.', 'Man skauda galvą.']), ('cv10:8o0', ['Nesu.', 'Ne, nesu alkanas.']),
         ('cv36:9', ['Netinka.', 'Tinka.', 'Taip, tinka.']), ('cv14:9o1', ['Patiko.', 'Taip, man nepatiko.']), ('cv26:1', ['Ne, užimta.']),
         ('cv38:5', ['Neturiu.']), ('cv19:12o0', ['Ne. Aš mokausi lietuvių kalbos.', 'Kalbos.', 'Taip, kalbos.', 'Aš mokausi lietuvių kalbos.']),
         ('cv21:1', ['Dabar.', 'Taip, dabar.', 'Taip dabar aš.']), ('cv37:7', ['Norėčiau.']), ('cv32:3', ['Kosėju.', 'Taip, kosėju.']),
         ('cv18:3', ['Ateinu.', 'Taip aš ateinu Aš.']), ('cv11:1', ['Aš septintą valandą.']), ('cv29:1', ['Taip, aš neinu, nes lyja.']),
         ('cv29:5o0', ['Taip.']), ('cv2:11o0', ['Taip, aš esu studentas.']),
         ('cv67:3', ['Ir noriu, kad tai išgirstum aiškiai: tai ne tavo darbo įvertinimas. Sprendimas susijęs su tuo, kad visas skyrius perkeliamas į kitą miestą.']),
         ('cv17:1', ['Mano vardas.']), ('cv7:3o0', ['Man labai.']), ('cv38:9', ['Ačiū. Kur galiu?']), ('cv44:1', ['Paduok druską, prašau.']),
         ('cv13:9o0', ['Žinoma!']), ('cv7:3o0', ['Patinka.', 'Taip, patinka.']), ('cv35:3', ['Vakar. Taip, turiu temperatūrą.']),
         ('cv38:1', ['Diena. Norėčiau grąžinti šitą striukę.']), ('cv14:7', ['Valgėme.', 'Taip, valgėme.']), ('cv24:5o0', ['Taip, naujas.']),
         ('cv23:23o0', ['Aš esu iš Kanados.']),
         # (3.204) stray pronouns, a Taip that flips a decline, a fragment, and replies borrowed from other scenes
         ('cv41:1', ['Vasarą aš važiuodavome pas močiutę į kaimą.']), ('cv14:7', ['Taip aš mes valgėme restorane.']), ('cv26:5', ['Kur aš tu dirbi?']),
         ('cv13:7', ['Ne aš važiuosiu autobusu aš.']), ('cv12:1', ['Taip, tik žiūriu, ačiū.']), ('cv44:1', ['Taip, atsiprašau, bet sriuba šalta.', 'Labai skanu, ačiū!']),
         ('cv13:9o1', ['Taip, aš pagalvosiu.']),
         # (3.205) from the 3.204 review: wrong-person or non-verb pronoun matches, long borrowed replies, captions' missing parts
         ('cv19:3', ['Ar tu galite man padėti?']), ('cv0:3', ['Gerai, tu ačiū.']), ('cv2:9', ['Ar jūs tau patinka tavo darbas?']),
         ('cv19:12o1', ['Truputį. Ar jūs tu kalbate angliškai?']), ('cv15:2o1', ['Aš sutinku su tu tavimi.']),
         # (3.207) from the 3.206 review: ar left out, a comma before tu, impersonal must-be, cut-out question words after forks
         ('cv19:3', ['Tu galite man padėti?', 'Jūs tu galite man padėti?']), ('cv32:7', ['Man tu reikia vaistų?']),
         ('cv22:20', ['Viskas labai.']), ('cv16:1o1', ['Gerai, ačiū. O tau?']), ('cv29:1', ['Neinu, nes aš lyja.', 'Neinu, nes as lyja.']), ('cv33:7', ['Aš ne gerai.']), ('cv32:1', ['Labą aš dieną. Peršalau.']), ('cv13:7', ['Aš ne važiuosiu autobusu.']),
         ('cv29:7', ['Nors aš šalta, einu!']), ('cv41:1', ['Vasarą važiuodavote pas močiutę į kaimą.']), ('cv37:1', ['Laba diena, skambini dėl buto. Ar jis dar laisvas?']), ('cv1:11', ['Esu iš aš Kanados.']), ('cv10:4', ['Puikiai, ačiū.']), ('cv29:9', ['Aš manau, kad tai.']), ('cv3:10o0', ['Taip. Aš riešutams.']), ('cv27:14o0', ['Taip, aš.']), ('cv25:10o2', ['Aš ne, neturiu.']), ('cv52:1', ['Turiu per daug darbo. Ataskaita tu turi būti paruošta iki penktadienio.']),
         ('cv1:ask', ['Ačiū!']), ('cv30:3o0', ['Nes buvo brangu.']), ('cv1:3', ['Ar galima mokėti kortele?']), ('cv34:14', ['Puiki idėja! Aš ateisiu.']),
         ('cv31:8', ['Nemačiau.', 'Ne, nemačiau.']), ('cv31:6', ['Aš esu iš Kanados.']), ('cv51:1', ['Taip, Graikija graži, bet man paplūdimyje nuobodu. Norėčiau į kalnus.']),
         ('cv51:5', ['Taip, pavyzdžiui, Kroatija. Ryte vaikščiotume kalnuose, o po pietų gulėtume prie jūros.']), ('cv35:3', ['Taip, nuo vakar. Taip, turiu temperatūrą.']), ('cv4:2', ['Kur aš yra stotis?', 'Aš kur yra stotis?']), ('cv1:5', ['Mano aš vardas Ava.', 'Aš mano vardas Ava.']), ('cv10:8o0', ['Taip, aš.']), ('cv38:1', ['Laba diena. Aš sergu.']),
         ('cv64:1', ['Taip, suprantu, kodėl taip atrodo, ir tai teisėtas klausimas. Leiskite paaiškinti kontekstą.']), ('cv14:9o0', ['Labai patiko.', 'Patiko, bet buvo brangu.'])]
LESSON_OK = [('u35c-2:0', 'Skaitau, kai lyja'), ('u226a-1:2', 'Kasmet didėja turtingųjų ir vargšų atotrūkis.'), ('u227a-1:1', 'Tėvų ir vaikų vaidmenys su metais pamažu apsikeičia.'),
             ('u226a-1:0', 'Anksčiau ar vėliau laisvė be atsakomybės virsta savivale.'), ('u227a-2:0', 'Dešimt metų brolis ir sesuo nesikalbėjo, kol juos sutaikė tėvo liga.'), ('u222b-1:0', 'Kur įrodymai? Girdžiu kol kas tik nuomones.'), ('u12b-1:4', 'Ačiū labai'), ('u62a-1:1', 'Ar man galėtum padėti?'), ('u20a-1:4', 'Tu kur gyveni?'), ('u21b-1:4', 'Ar tu gali pakartoti?'), ('u13a-2:1', 'Ar jūs galite man padėti?'), ('u33a-1:4', 'Ar tu gali man padėti?'),
             ('u12b-2:0', 'Ar jūs galite pakartoti?'), ('u16a-1:0', 'Ar jūs turite?'), ('u16a-2:1', 'Ar aš galiu pasimatuoti?'),
             ('u16c-1:0', 'Ar jūs turite obuolių?'), ('u16c-1:1', 'Ar jūs turite sūrio?'), ('u29b-2:3', 'Ar jūs turite kitos spalvos?'),
             ('u17b-2:0', 'Ar jūs galite pakeisti kambarį?'), ('u40b-2:3', 'Ar jūs turite vaistų nuo galvos skausmo?'), ('u61b-1:2', 'Ką tu veikdavai vasarą?'),
             ('u62b-1:3', 'Gal jūs galėtumėte pakartoti?'), ('u69c-1:4', 'Ar jūs turite mėlyną?'), ('u245b:3', 'Ar jūs norėtumėte dar ko nors?'),
             ('u246b:3', 'Kur aš galiu padėti savo krepšį?'), ('u246b:4', 'Ar aš galiu gauti vandens?'), ('u247b:5', 'Jūs galite nusipirkti autobuse.'),
             ('u247c:0', 'Kur jūs norėtumėte nuvažiuoti?'), ('u16b-2:2', 'Aš tik žiūriu.'), ('u34b-2:0', 'Aš vakare būsiu namie.'), ('u21a-2:1', 'Tu ką veiki?'), ('u13a-2:1', 'Jūs galite man padėti?'), ('u12b-2:0', 'Jūs galite pakartoti?')]
LESSON_NO = [('u227a-2:2', 'Vaikai mokosi ne iš to, ką sakome, o to iš, ką darome.'), ('u34a-1:1', 'Eisi'), ('u38a-1:2', 'Sutinka'), ('u66a-1:2', 'Tu manau, kad teisus.'), ('u220a-1:2', 'Tam tikra prasme aš teisus, nors į tai žiūrėčiau kiek kitaip.'),
             ('u220a-1:2', 'Tam tikra prasme as teisus, nors jus į tai žiūrėčiau kiek kitaip.'),
             ('u21b-1:4', 'Jūs gali pakartoti?'), ('u13a-2:1', 'Tu galite man padėti?'), ('u67b-1:3', 'Tie, kurie nori, tu gali ateiti.'),
             ('u219b-2:0', 'Dokumentų kopijos, tu turi būti patvirtintos notaro.'), ('u100a-1:2', 'Tu turi būti padaryta iki penktadienio.'),
             ('u219b-2:0', 'Dokumentų kopijos tu turi būti patvirtintos notaro.'), ('u221a-2:0', 'Tu matau, kad šiandien esi ypač kalbus.'),
             ('u21b-1:4', 'Ar jūs gali pakartoti?'), ('u13a-2:1', 'Ar tu galite man padėti?'), ('u12b-2:0', 'Ar tu galite pakartoti?'),
             ('u16a-2:1', 'Ar mes galiu pasimatuoti?')]
# (3.211) real typos still count (Nearly): a dropped i/a before the ending keeps the person
TYPO_OK = [('cv11:1', ['Aš keliusi septintą valandą.']), ('cv16:3', ['Nieko ypatingo. Aš mokusi.']), ('cv38:1', ['Laba diena. Norėčia grąžinti šitą striukę.']),
           ('cv45:7', ['Gerai. Ar galu mokėti kortele?']), ('cv41:3', ['Vaikystėje žaisdavu lauke ir maudydavomės ežere.']),
           # (3.216) reflexive typos keep the person: no verb form ends -iosi, and -ui is no verb ending
           ('cv11:1', ['Aš keliosi septintą valandą.']), ('cv16:3', ['Nieko ypatingo. Aš mokaui.']), ('cv32:14', ['Aš jaučiosi geriau. Ačiū!'])]
# a different person is a mistake, not a typo
TYPO_NO = [# (3.222) one astray copy of a word the line has twice; a be-word inside "iš Kanados"; another person's name for yours
           ('cv47:3', ['Man už skambučius į priskaičiavo užsienį, bet aš į užsienį neskambinau.']), ('cv59:7', ['Manau, verta mokytis juo su dirbti, užuot bandžius su juo konkuruoti.']),
           ('cv2:3', ['Aš iš esu Kanados. O tu?']), ('cv17:1', ['Taip, aš esu Jonas.']),
           # (3.220) the wrong person with aš left out, or -uosi for -uosiu
           ('cv11:5o0', ['Ne, eina į darbą.']), ('cv10:8o1', ['Atsiprašau, nevalgai mėsos.']), ('cv65:7', ['Tada už kiekvieną pavėluotą dieną išskaičiuosi sutartyje numatytą baudą. Tai sąžininga abiem pusėms.']),
           # a preposition or joining word out of place
           ('cv37:1', ['Laba diena, buto skambinu dėl. Ar jis dar laisvas?']), ('cv15:2o0-1', ['Man patinka senas nes miestas.']),
           ('cv49:3', ['Kartais per aš daug stengiuosi viską padaryti pati. Bet mokausi deleguoti.']),
           ('cv41:1', ['Vasarą važiuodavote pas močiutę į kaimą.']), ('cv37:1', ['Laba diena, skambini dėl buto. Ar jis dar laisvas?']),
           # (3.216) the he/she form is a person slip too (3.212 review PERSON-3RD-01)
           ('cv11:1', ['Aš keliasi septintą valandą.']), ('cv46:3', ['Visada moka laiku ir rūpinuosi butu. Gal penkiasdešimt eurų daugiau?']),
           ('cv46:1', ['Suprantu, bet tai man per mes daug. Ar galėtume susitarti?']), ('cv23:18', ['Kiek kainuoji?']),
           ('cv45:5', ['Kada išvyksti traukinys?']), ('cv47:3', ['Man priskaičiavo už skambučius aš į užsienį, bet į užsienį neskambinau.']), ('cv61:5', ['Ten pasiekiau viską, aš ką galėjau. Ieškau aplinkos, kurioje galėčiau toliau tobulėti ir prisiimti daugiau atsakomybės.']),
           ('cv69:3', ['Uždirbdavau daugiau, bet miegodavau mažiau. Dabar keliuosi ketvirtą ryto, bet bent jau žinau, aš kodėl keliuosi.']), ('cv7:5o0', ['Aš mėgsta skaityti.']), ('cv11:5o0', ['Ne, aš eina į darbą.'])]
UI_SAMPLE = [('cv14', 'cv14:9o1', 'Nepatiko.', True), ('cv21', 'cv21:3', 'Taip, dirbu.', True), ('cv17', 'cv17:11o0', 'Dirbu.', True),
             ('cv19', 'cv19:12o0', 'Kalbos.', False), ('cv36', 'cv36:9', 'Tinka.', False), ('cv28', 'cv28:1o1', 'Taip, aš negaliu. Aš turiu dirbti.', False),
             ('cv29', 'cv29:5o0', 'Taip.', False), ('cv13', 'cv13:7', 'Ne aš autobusu.', False)]

JS = r"""({nat,guard,g,lessonOk,lessonNoL,typoOk})=>{S.me={g,name:'Ava',from:'ca',job:'teacher'};personalise();
 const where={};const walk=(c,ls,prevP)=>{for(const l of ls){if(l.kind==='p')prevP=l;else if(l.kind==='t'||l.kind==='a')prevP=null;else if(l.kind==='m'){if(!where[l.id])where[l.id]={c,ln:l,prevP};}
   else if(l.kind==='c'){for(const o of l.opts){if(o.line&&o.line.kind==='m'&&!where[o.line.id])where[o.line.id]={c,ln:o.line,prevP};walk(c,[...(o.line&&o.line.kind==='p'?[o.line]:[]),...(o.then||[])],o.line&&o.line.kind==='p'?o.line:prevP);}prevP=null;}}};
 /* (3.207) the walk continues past a fork: the shared lines after it are checked too */
 CONVS.forEach(c=>walk(c,c.lines,null));
 const judge=(id,t)=>{const w=where[id];if(!w)return {id,t,missing:true};CV={c:w.c,prevP:w.prevP,quick:false,lines:[],i:0,played:[],reviewed:new Set(),stronger:new Set(),slipped:new Set()};
   const ok=replyOk(w.ln),j=replyJudge(t,w.ln,ok),v=j.ok?replyVerdict(j,w.ln).replace(/<[^>]+>/g,''):'';CV=null;
   return {id,t,line:w.ln.lt,they:w.prevP&&w.prevP.lt,ok:!!j.ok,title:j.title||'',verdict:v.slice(0,160)};};
 const natural=nat.flatMap(([id,ts])=>ts.map(t=>judge(id,t))),guards=guard.flatMap(([id,ts])=>ts.map(t=>judge(id,t))),typos=(typoOk||[]).flatMap(([id,ts])=>ts.map(t=>judge(id,t)));
 /* sweep */
 const sweep={lines:0,full_refused:[],taip_on_no:[],swap:[],bare_nonyn:[],nearly_right:[],moved_before_ne:[]};
 const right=/Both are right|Right too/;
 Object.values(where).forEach(w=>{if(!w.ln.lt)return;sweep.lines++;CV={c:w.c,prevP:w.prevP,quick:false,lines:[],i:0,played:[],reviewed:new Set(),stronger:new Set(),slipped:new Set()};
   const ok=replyOk(w.ln),lt=w.ln.lt,J=t=>replyJudge(t,w.ln,ok);
   const f=J(lt);if(!f.ok)sweep.full_refused.push(w.ln.id);
   const qs=w.prevP?(w.prevP.lt.match(/[^.!?]+\?+!?/g)||[]):[];
   if(!/^(taip|ne)(\s|$)/.test(norm(lt))&&ltNeg(lt)){const t='Taip, '+lt[0].toLowerCase()+lt.slice(1);if(J(t).ok)sweep.taip_on_no.push([w.ln.id,t]);}
   const m=lt.match(/^(Taip|Ne)([,.!]\s*)(.+)$/);if(m){const t=(m[1]==='Taip'?'Ne':'Taip')+m[2]+m[3];if(J(t).ok)sweep.swap.push([w.ln.id,t]);}
   if(qs.length&&!qs.some(ynQ)&&!/^(taip|ne)[.!]?$/.test(norm(lt)))['Taip.','Ne.'].forEach(t=>{if(J(t).ok)sweep.bare_nonyn.push([w.ln.id,w.prevP.lt,t]);});
   /* (3.210) a who-word moved in front of "ne" must never count (it can flip the meaning: "Aš ne gerai" for "Ne, aš gerai") */
   {const lw=lt.replace(/[.!?,]/g,'').split(/\s+/).filter(Boolean);lw.forEach((p,i)=>{if(!WHO_WORDS.includes(p.toLowerCase()))return;lw.forEach((q,j)=>{if(j===i||q.toLowerCase()!=='ne')return;
     const z=lw.slice();z.splice(i,1);z.splice(z.indexOf(q),0,p);const t=z.join(' ');if(J(t).ok)sweep.moved_before_ne.push([w.ln.id,t]);});});}
   const variants=[lt.replace(/\b(aš|Aš)\s+/g,''),...(m?[m[3][0].toUpperCase()+m[3].slice(1)]:[])];
   variants.forEach(t=>{const j=J(t);if(j.ok&&j.title==='Nearly'&&right.test(j.note||''))sweep.nearly_right.push([w.ln.id,t]);});
   CV=null;});
 const lessonNo=(lessonNoL||[]).map(([id,t])=>{const it=BYID[id];if(!it)return {id,t,missing:true};const j=judgeAll(t,answersFor(it),it.en);return {id,t,target:it.lt,ok:!!j.ok};});
 const lesson=lessonOk.map(([id,t])=>{const it=BYID[id];if(!it)return {id,t,missing:true};const j=judgeAll(t,answersFor(it),it.en);return {id,t,target:it.lt,ok:!!j.ok,title:j.title||''};});
 return {natural,guards,sweep,lesson,lessonNo,typos};}"""

rep = dict(source_sha256=H(), errors=[], genders={}, ui=[])
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(R)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{srv.server_port}/'
fails = []
try:
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)
        c = b.new_context(service_workers='block', viewport={'width': 320, 'height': 568}, is_mobile=True, has_touch=True)
        p = c.new_page()
        p.on('pageerror', lambda e: rep['errors'].append(str(e)[:300]))
        p.goto(url + '?lang=lt'); ready(p); p.evaluate(FOUNDATIONS_SEED)
        rep['build'] = p.evaluate("APP_RELEASE+'/'+APP_VERSION")
        for g in ['m', 'f']:
            r = p.evaluate(JS, dict(nat=NATURAL, guard=GUARD + TYPO_NO, g=g, lessonOk=LESSON_OK, lessonNoL=LESSON_NO, typoOk=TYPO_OK))
            rep['genders'][g] = r
            for x in r['natural']:
                if x.get('missing') or not x['ok'] or x['title'] == 'Nearly':
                    fails.append(f"{g} NATURAL {x['id']} {x['t']!r}: {x.get('verdict') or 'refused'} ({x.get('title')})")
            for x in r['guards']:
                if x.get('missing') or x['ok']:
                    fails.append(f"{g} GUARD {x['id']} {x['t']!r} accepted: {x.get('verdict')}")
            for x in r['lesson']:
                if x.get('missing') or not x['ok'] or x['title'] == 'Nearly':
                    fails.append(f"{g} LESSON {x['id']} {x['t']!r}: {'missing' if x.get('missing') else 'refused' if not x['ok'] else x['title']}")
            for x in r['typos']:
                if x.get('missing') or not x['ok']:
                    fails.append(f"{g} TYPO {x['id']} {x['t']!r}: refused")
            for x in r['lessonNo']:
                if x.get('missing') or x['ok']:
                    fails.append(f"{g} LESSON-GUARD {x['id']} {x['t']!r}: {'missing' if x.get('missing') else 'accepted'}")
            sw = r['sweep']
            for k in ['full_refused', 'taip_on_no', 'swap', 'bare_nonyn', 'nearly_right', 'moved_before_ne']:
                if sw[k]:
                    fails.append(f"{g} SWEEP {k}: {sw[k][:6]}")
        for conv, lid, text, exp in UI_SAMPLE:
            p.evaluate(SETUP, dict(owner=conv, id=lid, g='m'))
            p.locator('#cin').wait_for(timeout=8000)
            p.locator('#cin').fill(text)
            p.locator('#btn-check').click()
            p.wait_for_timeout(450)
            fb = p.locator('#turn').inner_text()
            ok = ('Correct' in fb or 'works too' in fb or 'works here' in fb) and 'part of it' not in fb and 'Not quite' not in fb
            nearly = 'Nearly' in fb
            p.evaluate('stopConv()')
            rep['ui'].append(dict(id=lid, said=text, expect=exp, accepted=ok, nearly=nearly, feedback=fb.replace('\n', ' / ')[-220:]))
            if ok != exp or (exp and nearly):
                fails.append(f"UI {lid} {text!r}: expected {'accept' if exp else 'refuse'}, got {fb[-160:]!r}")
        b.close()
finally:
    srv.shutdown()
if rep['errors']:
    fails.append(f"page errors: {rep['errors'][:3]}")
if H() != rep['source_sha256']:
    fails.append('source files changed during the check')
rep['fails'] = fails
rep['result'] = 'PASS' if not fails else 'FAIL'
(O / 'verification.json').write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding='utf-8')
m = rep['genders'].get('m', {})
print('build', rep.get('build'), '| lines', m.get('sweep', {}).get('lines'), '| natural', len(m.get('natural', [])), '| guards', len(m.get('guards', [])), '| ui', len(rep['ui']))
for f in fails:
    print('FAIL', f)
print(rep['result'])
sys.exit(0 if not fails else 1)
