"""3.201 fair partial replies in picture-led Lithuanian conversations.

Since 3.197 picture-led replies open with typing and keep the English hint behind a button, so the picture and its caption
must cue every part of the reply that is required. This check:
- sends natural partial answers to every multi-part picture-led reply and records what is accepted;
- requires answers that drop only a leading Taip/Ne (a full answer to a yes/no question) and a few reviewed natural
  answers to be accepted, and meaning-changing fragments to stay rejected;
- requires the visible caption of the CV7 basketball replies to name the intensity the reply needs;
- requires feedback never to print doubled punctuation ("Iki!.");
- in spoken ("Say it") practice, requires a line you are only hearing (Rūta's counter-offer in cv6) to stay out of the reply
  panel and out of the reply picture/caption until you answer.
Writes output/reply-partials-3.225/verification.json.
"""
from pathlib import Path
import sys, re, json, hashlib, http.server, threading
from functools import partial
from playwright.sync_api import sync_playwright

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / 'tools'))
from check_moving_shopping_context import Quiet, ready, FOUNDATIONS_SEED, SETUP

O = R / 'output/reply-partials-3.225'
O.mkdir(parents=True, exist_ok=True)
FILES = ['index.html', 'sw.js', 'lang/lt.js', 'lithuanian-dialogue-context.js']
H = lambda: {f: hashlib.sha256((R / f).read_bytes()).hexdigest() for f in FILES}
hashes = H()
CONVS = ['cv5', 'cv6', 'cv7', 'cv13', 'cv14', 'cv24', 'cv26', 'cv27', 'cv29', 'cv30']
MUST_ACCEPT = [('cv13', 'cv13:7', 'Aš važiuosiu autobusu.'), ('cv30', 'cv30:8o0', 'Aš jau valgiau.'), ('cv30', 'cv30:8o1', 'Aš dar nevalgiau.'),
               ('cv27', 'cv27:14o0', 'Aš pavargęs.'), ('cv27', 'cv27:14o1', 'Aš laimingas!'), ('cv13', 'cv13:9o0', 'Bus smagu!'),
               ('cv14', 'cv14:7', 'Mes valgėme restorane.'), ('cv7', 'cv7:3o1', 'Man nepatinka.'), ('cv7', 'cv7:3o0', 'Man labai patinka!'),
               ('cv6', 'cv6:3', 'Noriu!'), ('cv6', 'cv6:5o1-1', 'Septintą.'), ('cv6', 'cv6:5o1-1', 'Gerai, septintą valandą.'), ('cv6', 'cv6:6', 'Kavinėje.'),
               # (3.202) yes/no question not last in the turn; the question's verb said back; reviewed natural alternatives
               ('cv10', 'cv10:8o0', 'Aš esu alkanas!'), ('cv18', 'cv18:7o0', 'Aš matau!'), ('cv30', 'cv30:3o0-1', 'Aš nežinojau, kur yra restoranas.'),
               ('cv17', 'cv17:9', 'Gyvenu.'), ('cv28', 'cv28:1o0', 'Galiu.'), ('cv32', 'cv32:5o1', 'Ne, man skauda nugarą.'), ('cv25', 'cv25:10o2', 'Neturiu.'),
               ('cv9', 'cv9:5o1', 'Turiu.'), ('cv26', 'cv26:1', 'Taip, laisva.'), ('cv33', 'cv33:7', 'Ne, nereikia.'), ('cv27', 'cv27:8o1', 'Nenoriu. Aš noriu kavos.'),
               ('cv31', 'cv31:8', 'Dar nemačiau.'), ('cv7', 'cv7:3o0', 'Labai patinka!')]
MUST_REJECT = [('cv27', 'cv27:8o1', 'Ačiū.'), ('cv6', 'cv6:3', 'Taip.'), ('cv6', 'cv6:8', 'Iki!'), ('cv7', 'cv7:11', 'Iki!'), ('cv13', 'cv13:7', 'Ne.'),
               # (3.202) fragments that no longer answer, borrowed replies, and a verb that flips a Ne line's meaning
               ('cv17', 'cv17:1', 'Mano vardas.'), ('cv7', 'cv7:3o0', 'Man labai.'), ('cv38', 'cv38:9', 'Ačiū. Kur galiu?'), ('cv22', 'cv22:7o1', 'Prašau. Aš noriu.'),
               ('cv44', 'cv44:1', 'Paduok druską, prašau.'), ('cv13', 'cv13:7', 'Važiuosiu.')]

SCAN = """()=>CONVS.filter(c=>%s.includes(c.id)).flatMap(c=>{const rb=c.live&&c.live.replyBeats||{};return c.all.filter(l=>l.kind==='m'&&l.lt&&rb[l.id]).map(l=>({conv:c.id,id:l.id,lt:l.lt}));})""" % json.dumps(CONVS)


def cands(lt):
    segs = [x.strip() for x in re.findall(r'[^.!?]+[.!?]?', lt) if x.strip()]
    out = set(segs) if len(segs) > 1 else set()
    for sg in segs:
        m = re.match(r'^(Taip|Ne|Gerai|Ačiū|Atsiprašau),\s*(.+)$', sg)
        if m:
            out.add(m.group(2)[0].upper() + m.group(2)[1:])
            out.add(m.group(1) + '.')
    return sorted(c for c in out if c != lt)


rep = dict(source_sha256=hashes, tried=[], must_accept=[], must_reject=[], captions=[], spoken=[], errors=[])
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(R)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{srv.server_port}/'


def attempt(p, conv, lid, text, g='m'):
    p.evaluate(SETUP, dict(owner=conv, id=lid, g=g))
    p.locator('#cin').wait_for(timeout=8000)
    cue = p.locator('#msgs .qc-cue').last
    caption = cue.locator('.lv-essential').inner_text() if cue.count() and cue.locator('.lv-essential').count() else (cue.inner_text() if cue.count() else '')
    p.locator('#cin').fill(text)
    p.locator('#btn-check').click()
    p.wait_for_timeout(450)
    fb = p.locator('#turn').inner_text()
    ok = ('Correct' in fb or 'works too' in fb or 'works here' in fb or 'Puiku' in fb) and 'part of it' not in fb and 'Not quite' not in fb
    p.evaluate('stopConv()')
    return dict(conv=conv, id=lid, said=text, accepted=ok, caption=caption, doubled=bool(re.search(r'[!?]\.', fb)), feedback=fb.replace('\n', ' / ')[-200:],
                mid_capital=bool(re.search(r'[a-ząčęėįšųūž] (Aš|Mano|Tu) [a-ząčęėįšųūž]', fb)))


try:
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)
        c = b.new_context(service_workers='block', viewport={'width': 320, 'height': 568})
        p = c.new_page()
        p.on('pageerror', lambda e: rep['errors'].append(str(e)))
        p.goto(url + '?lang=lt')
        ready(p)
        p.evaluate(FOUNDATIONS_SEED)
        rep['build'] = p.evaluate("APP_RELEASE+'/'+APP_VERSION")
        for row in p.evaluate(SCAN):
            for t in cands(row['lt']):
                rep['tried'].append(dict(attempt(p, row['conv'], row['id'], t), target=row['lt']))
        for conv, lid, t in MUST_ACCEPT:
            rep['must_accept'].append(attempt(p, conv, lid, t))
        for conv, lid, t in MUST_REJECT:
            rep['must_reject'].append(attempt(p, conv, lid, t))
        for lid in ['cv7:3o0', 'cv7:3o1']:
            for g in ['m', 'f']:
                p.evaluate(SETUP, dict(owner='cv7', id=lid, g=g))
                p.locator('#cin').wait_for(timeout=8000)
                gap = p.evaluate("()=>{const cue=[...document.querySelectorAll('#msgs .qc-cue')].pop(),e=cue.querySelector('.lv-essential'),m=cue.querySelector('.msg .bub');return e&&m?m.getBoundingClientRect().top-11-e.getBoundingClientRect().bottom:null}")
                rep['captions'].append(dict(id=lid, g=g, caption=p.locator('#msgs .qc-cue').last.inner_text(), pointer_gap=gap))
                p.screenshot(path=str(O / f"caption-{lid.replace(':', '-')}-{g}.png"))
                p.evaluate('stopConv()')
        c.close()

        # Spoken practice: Rūta's counter-offer (cv6:5o1-0) is heard, not shown, until you answer
        for vw, vh in [(320, 568), (390, 844)]:
            c = b.new_context(service_workers='block', viewport={'width': vw, 'height': vh})
            p = c.new_page()
            p.on('pageerror', lambda e: rep['errors'].append(str(e)))
            p.goto(url + '?lang=lt')
            ready(p)
            p.evaluate(FOUNDATIONS_SEED)
            p.evaluate(SETUP.replace("startConv(c.id,'text',null,{id:c.id,mode:'text',", "startConv(c.id,'speak',null,{id:c.id,mode:'speak',")
                       .replace("S.sound=!!a.ear;", "S.sound=true;spkPrefSet({mode:'aloud',notNow:null});").replace("S.convs[a.owner]=a.quick?{text:true}:{};", "S.convs[a.owner]={text:true,done:true};"), dict(owner='cv6', id='cv6:5o1-0', g='f'))
            p.wait_for_function("CV&&CV.lines[CV.i]&&CV.lines[CV.i].id==='cv6:5o1-1'&&!!document.querySelector('#turn .turn')", timeout=15000)
            p.wait_for_timeout(600)
            s = p.evaluate("""()=>{const t=document.querySelector('#turn').innerText,cue=[...document.querySelectorAll('#msgs .qc-cue')].pop(),hidden=!!document.querySelector('#msgs [data-ear] .earlt[hidden]');
              return {ear_hidden:hidden,turn:t,cue_text:cue?cue.innerText:'',cue_images:cue?[...cue.querySelectorAll('img,image')].map(i=>i.src||i.getAttribute('href')):[]}}""")
            p.screenshot(path=str(O / f'spoken-cv6-counter-{vw}.png'))
            s['viewport'] = [vw, vh]
            rep['spoken'].append(s)
            c.close()
        b.close()
finally:
    srv.shutdown()
    rep['source_stable'] = hashes == H()
    (O / 'verification.json').write_text(json.dumps(rep, ensure_ascii=False, indent=2) + '\n', encoding='utf8')

bad_accept = [x for x in rep['must_accept'] if not x['accepted']]
bad_reject = [x for x in rep['must_reject'] if x['accepted']]
doubled = [x for x in rep['tried'] + rep['must_accept'] + rep['must_reject'] if x['doubled']]
assert rep['source_stable'] and not rep['errors'], rep['errors'][:3]
assert not bad_accept, bad_accept
assert not bad_reject, bad_reject
assert not doubled, doubled[:3]
mid = [x for x in rep['must_accept'] if x['mid_capital']]
assert not mid, mid[:3]
assert all(x['pointer_gap'] is None or x['pointer_gap'] >= 0 for x in rep['captions']), rep['captions']
assert all(('a lot' in x['caption']) if x['id'] == 'cv7:3o0' else ("don't like" in x['caption']) for x in rep['captions']), rep['captions']
for s in rep['spoken']:
    assert s['ear_hidden'], s
    low = (s['turn'] + ' ' + s['cue_text']).lower()
    assert 'septint' not in low and 'aštunt' not in low and 'seven' not in low and '7:00' not in low, s
    assert not any('accept-seven' in i or 'counter-time' in i for i in s['cue_images']), s
rep['passed'] = True
(O / 'verification.json').write_text(json.dumps(rep, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
still = [x for x in rep['tried'] if not x['accepted']]
print(json.dumps(dict(build=rep['build'], tried=len(rep['tried']), rejected_partials=len(still), must_accept=len(rep['must_accept']),
                      must_reject=len(rep['must_reject']), spoken=[(s['viewport'], s['ear_hidden']) for s in rep['spoken']]), ensure_ascii=False))
