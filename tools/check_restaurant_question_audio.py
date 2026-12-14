"""Paired gender text/real recording, profile recovery and offline byte-range playback."""
import hashlib
import http.server
import json
import threading
from functools import partial
from playwright.sync_api import sync_playwright
from check_pattern_application import ROOT, Quiet, RELEASE
from check_quick_chat_help_resume import ready
from curriculum_fixtures import FOUNDATIONS_SEED

OUT = ROOT / ('output/restaurant-question-' + RELEASE)
PROFILE = """g=>{S.me={g,name:'',from:'us'};S.sound=true;personalise();save();const c=CONV_BY.cv3,l=BYID['cv3:9'],v=castVoice(c.cast[0]);return {lt:l.lt,au:l.au||null,voice:v,url:audioAt(l.id,v),reply:BYID['cv3:10o0'].lt};}"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    files = ['index.html', 'sw.js', 'lang/lt.js', 'lang/es.js', 'lithuanian-dialogue-audio.js', 'cue-audio/lt-egle-allergy-female-v1.mp3']
    hashes = {f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in files}
    parent = ROOT / 'output/reference-snapshot-3.164'
    for f in ['lang/lt.js', 'lang/es.js', 'learning-design.js', 'activity-core.js', 'course-path.js']:
        assert (ROOT / f).read_bytes() == (parent / f).read_bytes(), f
    before = (parent / 'index.html').read_text(encoding='utf8')
    after = (ROOT / 'index.html').read_text(encoding='utf8')
    for start, end in [('const CAN_LVL=', 'let canAll=false;'), ('const FW=', '/* Every answer is logged'), ('function grade(', '/* Answers are saved')]:
        assert before[before.index(start):before.index(end)] == after[after.index(start):after.index(end)]
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    url = f'http://127.0.0.1:{s.server_port}/'
    rows = []
    try:
      with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True)
        c = b.new_context(service_workers='block'); p = c.new_page(); errors = []
        p.on('pageerror', lambda e: errors.append(str(e)))
        p.goto(url + '?lang=lt'); ready(p); p.evaluate(FOUNDATIONS_SEED)
        progress = p.evaluate('JSON.stringify({items:S.items,replies:S.replies,convs:S.convs,lessons:S.lessons,cando:S.cando,xp:S.xp})')
        for g in ['f', 'm', 'f', '']:
            got = p.evaluate(PROFILE, g)
            assert got['voice'] == 'aoede'
            assert got['lt'] == ('Ar jūs alergiška?' if g == 'f' else 'Ar jūs alergiškas?'), got
            assert ('cue-audio/' in got['url']) == (g == 'f')
            assert ('alergiška ' in got['reply']) == (g == 'f')
        assert progress == p.evaluate('JSON.stringify({items:S.items,replies:S.replies,convs:S.convs,lessons:S.lessons,cando:S.cando,xp:S.xp})')
        rows.append(dict(case='gender-switches-and-default-preserve-progress-and-named-speaker', passed=True))
        got = p.evaluate(PROFILE, 'f'); p.reload(); ready(p)
        assert p.evaluate("BYID['cv3:9'].lt") == got['lt']
        p.evaluate("()=>{const c=CONV_BY.cv3,K=cvKeys(c);startConv(c.id,'text',null,{id:c.id,mode:'text',i:c.lines.findIndex(l=>l.id==='cv3:10'),lines:c.lines.map(l=>K.r.get(l)),mistakes:0,turns:0,heard:0,peeks:0,played:[],startedAt:Date.now()});}")
        p.locator('[data-ch]').first.wait_for()
        assert got['lt'] in p.locator('#msgs').inner_text()
        p.screenshot(path=str(OUT / 'female-question.png'))
        p.evaluate('stopAllAudio()')
        p.evaluate("()=>{const a=getPlayer('aoede','cue3');window.audioProbe={started:false};a.addEventListener('playing',()=>audioProbe.started=true,{once:true});say(BYID['cv3:9'],false,'aoede');}")
        p.wait_for_function("audioProbe.started&&players.aoede_cue3.currentTime>1&&players.aoede_cue3.paused", timeout=10000)
        rows.append(dict(case='actual-conversation-text-and-real-player-use-female-clip', url=got['url'].split('/')[-1], passed=True))
        result = p.evaluate("async()=>{await WordamiPracticeUI.listen(BYID['cv3:9'].lt,BYID['cv3:9'],'aoede');return true;}")
        assert result
        rows.append(dict(case='full-practice-listener-real-audio-completes', passed=True))
        assert not errors, errors; c.close()
        c = b.new_context(); p = c.new_page(); p.goto(url + '?lang=lt'); ready(p)
        p.wait_for_function('!!navigator.serviceWorker.controller', timeout=60000)
        got = p.evaluate(PROFILE, 'f')
        p.wait_for_function('haveReady'); p.evaluate('refreshHave()')
        assert p.evaluate("()=>readyPlan().files.includes(audioAt('cv3:9','aoede'))&&offlineFiles().includes(audioAt('cv3:9','aoede'))")
        c.set_offline(True); p.reload(); ready(p); p.wait_for_function('haveReady')
        assert p.evaluate("hearable(BYID['cv3:9'],'aoede')")
        result = p.evaluate("async()=>{const u=audioAt('cv3:9','aoede'),r=await fetch(u,{headers:{Range:'bytes=0-99'}});return {status:r.status,range:r.headers.get('Content-Range'),bytes:(await r.arrayBuffer()).byteLength};}")
        assert result == dict(status=206, range='bytes 0-99/5472', bytes=100), result
        assert p.evaluate("async()=>{await WordamiPracticeUI.listen(BYID['cv3:9'].lt,BYID['cv3:9'],'aoede');return true;}")
        rows.append(dict(case='cached-offline-reload-range-and-real-playback', **result, passed=True))
        c.set_offline(False); c.close()
        c = b.new_context(service_workers='block'); p = c.new_page(); p.goto(url + '?lang=es'); ready(p)
        assert p.evaluate("!SMAP.aoede?.cue3&&!WordamiDialogueAudio.files().some(f=>offlineFiles().includes(absUrl(f)))")
        rows.append(dict(case='spanish-not-personalised-with-lithuanian-audio', passed=True)); c.close(); b.close()
    finally:
        s.shutdown()
    assert hashes == {f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in files}
    (OUT / 'verification.json').write_text(json.dumps(dict(passed=True, sources_sha256=hashes, cases=rows, protected_sources_and_progress=True, limits=['Actual decoded generated audio and browser playback; native pronunciation not independently certified.', 'Gender switch and established progress fixtures, not spontaneous learner performance.']), indent=2) + '\n', encoding='utf8')
    print(json.dumps(dict(passed=True, cases=len(rows))))


if __name__ == '__main__':
    main()
