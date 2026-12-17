"""Said right counts as right, and the microphone really listens. (1) What a phone may write down for a line said right passes, in every
language, and a line that means something else does not. (2) With a pretend recogniser: nothing says "say it now" before the microphone is
open, words heard so far count when the phone never sends a final answer, a silence starts it again by itself, words already caught stay
caught, and a screen left behind never answers. No real audio. Run: python tools/check_speech_listening.py [--index=FILE]"""
import http.server, json, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_moving_shopping_context import Quiet, ROOT
sys.stdout.reconfigure(encoding='utf-8')
INDEX = next((a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--index=')), None)
CASES = {
 'lt': [('Labas vakaras!', 'labas vakaras', 1), ('Antras aukštas', '2-as aukštas', 1), ('Antras aukštas', '3-as aukštas', 0), ('Trečiame aukšte', '3-iame aukšte', 1), ('Labas vakaras!', 'um labas vakaras', 1), ('Labas!', 'labas labas', 1), ('Aštuntą valandą', '8 valandą', 1), ('Kaina penkiolika eurų.', 'kaina 15 €', 1), ('Kaina penkiolika eurų.', 'kaina 50 €', 0),
        ('Iki pasimatymo!', 'ikipasimatymo', 1), ('Mano vardas Bobas', 'mano vardas Bopas', 1), ('Mano vardas Bobas', 'mano vardas', 0), ('Dvidešimt penki', '25', 1), ('Dvidešimt penki', '26', 0), ('Aš suprantu.', 'aš nesuprantu', 0), ('Aš galiu.', 'ne aš galiu', 0), ('Vyras.', 'vynas', 0), ('druska', 'druską druską', 1), ('koja', 'koją', 1), ('Aš jį matau.', 'aš ji matau', 0), ('Labas vakaras!', 'good evening', 0), ('Labas', 'iki', 0)],
 'es': [('Vivo en el tercer piso.', 'vivo en el 3er piso', 1), ('Está en el segundo piso', 'está en el 2º piso', 1), ('Está en el segundo piso', 'está en el 2do piso', 1), ('Está en el segundo piso', 'está en el 4º piso', 0), ('Es la primera vez que vengo.', 'es la 1.ª vez que vengo', 1), ('Dejamos el diez por ciento de propina.', 'dejamos el 10 % de propina', 1), ('Dejamos el diez por ciento de propina.', 'dejamos el 20% de propina', 0), ('A las tres no puedo', 'a las 3 no puedo', 1), ('Hola', 'ola', 1), ('Hola', 'hola hola', 1), ('A las ocho', 'a las ocho a las ocho', 1), ('No', 'no no', 1), ('No', 'sí no', 0), ('A las ocho', 'a las 8', 1), ('A las ocho', 'a las 8:00', 1), ('A las ocho', 'a las 9', 0), ('Treinta y cinco pesos', '$35', 1), ('Treinta y cinco pesos', '35 pesos', 1), ('Treinta y cinco pesos', '45 pesos', 0), ('¿Y tú?', 'y tu', 1), ('Me llamo Bob', 'me llamo Pop', 1), ('Me llamo Bob', 'me llamo', 0), ('Me llamo Bob', 'me llamo me llamo bob', 1),
        ('Vivo en México', 'bibo en México', 1), ('No entiendo.', 'entiendo', 0), ('Entiendo.', 'no entiendo', 0), ('Buenas noches.', 'good evening', 0), ('Buenas noches.', 'buenos días', 0), ('Hablo español', 'habla español', 0), ('Sí', 'no', 0), ('Un café, por favor', 'eh un café por favor', 1), ('Un café, por favor', 'un té por favor', 0)],
 'fr': [('Tu parles français ?', 'tu parle français', 1), ('le deuxième étage', 'le 2e étage', 1), ('le deuxième étage', 'le 2ème étage', 1), ('le deuxième étage', 'le 3e étage', 0), ("C'est au premier étage", "c'est au 1er étage", 1), ("c'est la première fois que je viens", "c'est la 1re fois que je viens", 1), ('trente pour cent de la population', '30 % de la population', 1), ('trente pour cent de la population', '40 % de la population', 0), ('Je ne sais pas', 'je sais pas', 1), ('Je ne sais pas', 'je sais', 0), ('À huit heures', 'à 8h', 1), ('À huit heures', 'à 8 heures', 1), ('À huit heures', 'à 7h', 0), ("J'habite à Paris", 'j’habite à Paris', 1), ("S'il vous plaît", "s'il vous plait", 1), ("S'il vous plaît", 'cil vous plaît', 1), ('Soixante-dix euros', '70 €', 1), ('Quatre-vingts euros', '80 €', 1), ('Quatre-vingts euros', '90 €', 0),
        ('Bonjour !', 'bonsoir', 0), ("Je m'appelle Bob", "je m'appelle Pop", 1), ('Oui', 'non', 0), ('bronzer', 'bronzere bronzer', 1), ('Je parle anglais', 'je parlais anglais', 0), ('Un café', 'un thé', 0), ('Il est grand', 'il est petit', 0)]}
FAKE = """window.__R=[];window.SpeechRecognition=window.webkitSpeechRecognition=class{constructor(){this.k=__R.length;__R.push(this)}start(){this.on=true}abort(){this.dead=true}stop(){this.dead=true}};
window.__res=(r,t,f)=>{const a=[{transcript:t}];a.isFinal=!!f;r.onresult({results:[a]})};"""
PREP = "()=>{window.signInGate=()=>{};S.me={name:'Bob',g:'m'};S.welcomed=true;S.sound=false;personalise();window.sfx=()=>{};stopAllAudio=()=>{}}"
START = "t=>{const d=document.createElement('div');d.innerHTML='<button class=\"spk mic\"></button><p></p>';document.body.append(d);window.__m=d.firstChild;window.__o=d.lastChild;window.__out=[];window.__R.length=0;hear(t,__m,__o,(s,x,e,h)=>__out.push([s,x,e??null,h??null]));}"
def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start(); fails = []; n = 0
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)
        for lang, cases in CASES.items():
            c = b.new_context(service_workers='block'); c.add_init_script(FAKE); p = c.new_page(); errs = []; p.on('pageerror', lambda e: errs.append(str(e)[:200]))
            if INDEX: p.route(lambda u: u.split('?')[0].endswith('/'), lambda r: r.fulfill(body=Path(INDEX).read_text(encoding='utf-8'), content_type='text/html; charset=utf-8'))
            p.goto(f'http://127.0.0.1:{srv.server_port}/?lang={lang}&preview=1'); p.wait_for_function('window.gintarasReady'); p.wait_for_timeout(500); p.evaluate(PREP)
            for t, said, ok in cases:
                s = p.evaluate('([t,s])=>matchScore(s,t)', [t, said]); n += 1
                if (s >= .75) != bool(ok): fails.append(f'{lang} "{t}" heard as "{said}": {s:.2f}, should {"pass" if ok else "fail"}')
            # every line of the course, said exactly, passes; a different line of the same length never does
            bad = p.evaluate("()=>{const L=ITEMS.map(i=>i.lt),out=[];L.forEach((t,k)=>{if(matchScore(t,t)<.75)out.push('itself: '+t);});const by={};L.forEach(t=>(by[t.split(' ').length]??=[]).push(t));let swaps=0;for(const a of Object.values(by))a.forEach((t,k)=>{const o=a[(k*7+3)%a.length];if(norm(o)!==norm(t)&&sayKey(o.replace(/\\W/g,''))!==sayKey(t.replace(/\\W/g,''))&&matchScore(o,t)>=.75)out.push('"+"'+t+' <- '+o);});return out}"); n += 1
            if bad: fails.append(f'{lang} course lines: {len(bad)} {bad[:6]}')
            two, word = {'lt': ('Labas vakaras', 'vakaras'), 'es': ('Buenas noches', 'noches'), 'fr': ('Bonne nuit', 'nuit')}[lang]; first = two.split()[0]
            def ck(name, cond):
                nonlocal n; n += 1
                if not cond: fails.append(f'{lang} {name}: {p.evaluate("[__o.innerText,__out,__R.length,__m.className]")}')
            txt = lambda: p.evaluate('__o.innerText'); out = lambda: p.evaluate('__out')
            p.evaluate(START, two); p.wait_for_timeout(100); ck('says "say it now" before the microphone is open', 'say it now' not in txt())
            p.evaluate('__R[0].onaudiostart()'); ck('open microphone says so', 'say it now' in txt())
            p.evaluate('t=>__res(__R[0],t,false)', first); ck('shows the words as they are heard', first.lower() in txt().lower() and word not in txt().lower() and not out())
            p.evaluate('t=>__res(__R[0],t,false)', two); p.wait_for_timeout(500); ck('passes without a final answer', out() and out()[0][0] == 1 and p.evaluate('__R[0].dead'))
            p.evaluate(START, two); p.evaluate('t=>{__R[0].onaudiostart();__res(__R[0],t,false);__R[0].onend()}', two); p.wait_for_timeout(100); ck('heard, then the phone stopped', out() and out()[0][0] == 1)
            p.evaluate(START, two); p.evaluate("()=>{__R[0].onaudiostart();__R[0].onerror({error:'no-speech'});__R[0].onend()}"); p.wait_for_timeout(500); ck('silence starts it again by itself', p.evaluate('__R.length') == 2 and not out())
            p.evaluate('t=>{__R[1].onaudiostart();__res(__R[1],t,true)}', two); ck('the second go counts', out() and out()[0][0] == 1)
            p.evaluate(START, two)
            for k in range(3): p.evaluate("k=>{__R[k].onerror({error:'no-speech'});__R[k].onend()}", k); p.wait_for_timeout(450)
            ck('gives up after three and says why', p.evaluate('__R.length') == 3 and len(out()) == 1 and out()[0][2] is None and 'No sound' in txt())
            p.evaluate(START, two); p.evaluate("()=>__R[0].onerror({error:'aborted'})"); p.wait_for_timeout(800); ck('stopped by the phone starts again', p.evaluate('__R.length') == 2)
            p.evaluate(START, two); p.evaluate('t=>__res(__R[0],t,true)', first); ck('one word caught is not a pass', out() and out()[0][0] < .75 and 'missing' in txt())
            p.evaluate("()=>{__out.length=0;__R.length=0}"); p.evaluate("t=>hear(t,__m,__o,(s,x,e,h)=>__out.push([s,x,e??null,h??null]))", two); p.evaluate('t=>__res(__R[0],t,true)', word); ck('only the missing word is needed next', out() and out()[0][0] == 1)
            p.evaluate(START, two); p.evaluate("()=>__R[0].onerror({error:'not-allowed'})"); ck('a blocked microphone is told at once', out() and out()[0][2] == 'not-allowed')
            p.evaluate(START, two); p.evaluate("t=>{const r=__R[0];stopHearing();__res(r,t,true);r.onend()}", two); p.wait_for_timeout(500); ck('a screen left behind never answers', not out() and p.evaluate('__R.length') == 1)
            short = {'lt': 'Ne', 'es': 'cero', 'fr': 'vous'}[lang]
            p.evaluate(START, short); p.evaluate('()=>__R[0].onaudiostart()'); ck('a short word is asked for twice, microphone kept open', 'twice' in txt() and p.evaluate('__R[0].continuous'))
            p.evaluate('()=>__R[0].onspeechstart()'); ck('asks once more', 'once more' in txt()); p.evaluate('t=>__res(__R[0],t,true)', short); ck('once is enough', out() and out()[0][0] == 1)
            p.evaluate(START, short); p.evaluate("()=>{__R[0].onaudiostart();__res(__R[0],'zzz',true)}"); ck('a short word gets its second saying', not out()); p.evaluate('t=>__res(__R[0],t,false)', short); p.wait_for_timeout(500); ck('second saying counts', out() and out()[0][0] == 1)
            p.evaluate(START, short); p.evaluate("()=>{__R[0].onaudiostart();__res(__R[0],'zzz',true)}"); p.wait_for_timeout(2100); ck('a wrong short word ends', len(out()) == 1 and out()[0][0] < .75)
            if errs: fails.append(f'{lang} page errors {errs[:3]}')
            c.close()
        b.close()
    srv.shutdown()
    for f in fails: print('FAIL', f)
    print(json.dumps({'passed': not fails, 'checks': n, 'fails': len(fails)})); return 1 if fails else 0
if __name__ == '__main__': sys.exit(main())
