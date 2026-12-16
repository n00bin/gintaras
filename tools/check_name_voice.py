"""The voices say your name (name-voice.js), against a stand-in for the server: nothing is sent before a Yes; after it each line
is asked for once and kept; the next person with that name starts no new recording; it plays offline; a listening card then
wants the whole line; No, or another name, forgets it. Run: python tools/check_name_voice.py"""
import http.server, json, re, subprocess, sys, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_moving_shopping_context import Quiet, ready, ROOT, FOUNDATIONS_SEED
sys.stdout.reconfigure(encoding='utf-8')
import imageio_ffmpeg
MP3 = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-v', 'error', '-f', 'lavfi', '-i', 'sine=frequency=300:duration=1.5', '-f', 'mp3', '-'], capture_output=True, check=True).stdout
STORE, MADE, GETS = {}, [], []
class Server(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def reply(self, code, body=b'', kind='application/json'):
        self.send_response(code)
        for k, v in (('access-control-allow-origin', '*'), ('access-control-allow-headers', '*'), ('content-type', kind), ('content-length', str(len(body)))): self.send_header(k, v)
        self.end_headers(); self.wfile.write(body)
    def do_OPTIONS(self): self.reply(200)
    def do_GET(self):
        p = self.path.split('/name-voice/')[1]; GETS.append(p); self.reply(200, MP3, 'audio/mpeg') if p in STORE else self.reply(404, b'{}')
    def do_POST(self):
        import hashlib
        q = json.loads(self.rfile.read(int(self.headers['content-length']))); L = LINES[q['lang']][q['line']]; s = L[2] if q['g'] == 'f' and len(L) > 2 else L[0]
        assert q['voice'] in L[1] and set(q) == {'lang', 'line', 'g', 'voice', 'form'}, q
        path = f"{q['lang']}/{q['voice']}/{hashlib.sha256('|'.join([q['lang'], q['voice'], s, q['form']]).encode()).hexdigest()[:32]}.mp3"
        MADE.append((path, re.sub(r'\{\w+\}', q['form'], s), q['voice'])); STORE[path] = 1; self.reply(200, MP3, 'audio/mpeg')
LINES = {}
def main():
    global LINES
    src = (ROOT / 'name-voice.js').read_text(encoding='utf-8'); i = src.index('const LINES=') + 12; LINES = json.loads(src[i:src.index(';//lines', i)])
    app = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(ROOT))); api = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Server)
    for s in (app, api): threading.Thread(target=s.serve_forever, daemon=True).start()
    fails = []; say = lambda ok, what: (print('ok  ' if ok else 'FAIL', what), ok or fails.append(what))
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True, args=['--autoplay-policy=no-user-gesture-required'])
        def page(lang, ctx=None):
            ctx = ctx or b.new_context(service_workers='block', viewport={'width': 320, 'height': 568}); ctx.add_init_script(f"window.WORDAMI_NAME_VOICE_URL='http://127.0.0.1:{api.server_port}'")
            p = ctx.new_page(); p.errs = []; p.on('pageerror', lambda e: p.errs.append(str(e)[:200])); p.goto(f'http://127.0.0.1:{app.server_port}/?lang={lang}&preview=1'); ready(p); assert p.evaluate('LANG.code') == lang; p.evaluate(FOUNDATIONS_SEED); return p
        for lang, heard, full, card in (('lt', 'Mano vardas', 'Mano vardas Gregas', 'u1c-2:3'), ('es', 'Me llamo', 'Me llamo Greg', 'u1c-2:4'), ('fr', "Je m'appelle", "Je m'appelle Greg", 'u1c-2:4')):
            MADE.clear(); GETS.clear(); STORE.clear(); p = page(lang)
            p.evaluate("()=>{S.me=null;save();openMeForm()}"); box = p.locator('.me-pop [data-say-name]')
            say(not box.is_visible(), f'{lang}: no question before there is a name'); p.locator('#me-name').fill('Greg'); say(box.is_visible() and box.locator('.chip.in').count() == 0, f'{lang}: asks, with nothing picked')
            p.screenshot(path=f'output/name-voice-{lang}.png') if (ROOT / 'output').is_dir() else None
            p.locator('.me-pop [data-g="m"]').click(); p.locator('.me-pop [data-save]').click(); p.wait_for_timeout(400)
            p.evaluate("id=>{S.sound=true;say(BYID[id])}", card); p.wait_for_timeout(500); say(not MADE and not GETS, f'{lang}: nothing is sent without a yes')
            say(p.evaluate("id=>leavesNameOut(BYID[id])", card), f'{lang}: the card knows the name is left out')
            p.evaluate('openMeForm()'); p.locator('.me-pop [data-say="yes"]').click(); p.locator('.me-pop [data-save]').click(); p.wait_for_function("()=>!WordamiNameVoice.busy()&&WordamiNameVoice.has('cv1:5','orus')", timeout=15000); p.wait_for_timeout(400)
            say(len({m[0] for m in MADE}) == len(MADE) and len(MADE) > 4, f'{lang}: {len(MADE)} recordings, each made once'); print('    ', [m[1] for m in MADE][:8])
            say(not p.evaluate("id=>leavesNameOut(BYID[id])", card), f'{lang}: now the whole line is heard')
            say(p.evaluate("""async id=>{say(BYID[id]);await new Promise(r=>setTimeout(r,500));return !!players.mine&&!players.mine.paused&&players.mine.currentTime>0}""", card), f'{lang}: plays with the name'); say(abs(p.evaluate("clipLen('cv1:5','orus')") - 1.5) < .2, f'{lang}: the chat waits as long as the line takes')
            for typed, ok in ((full, True), (heard, False)):
                p.evaluate("id=>{S.autoNext=false;Q={mode:'review',queue:[{type:'dictate',item:BYID[id]}],idx:0,correct:0,total:1,items:[BYID[id]],lesson:null,answer:null,wrongOnce:{},barPct:0,knownBefore:0,crownsBefore:crownSnap(),missed:[],startedAt:Date.now()};document.querySelector('#sheet').hidden=false;renderStep()}", card); p.locator('#ans').fill(typed); p.evaluate('()=>check()'); p.wait_for_timeout(200)
                say(('good' in p.evaluate("document.querySelector('#foot').className").split()) == ok, f'{lang}: "{typed}" is {"right" if ok else "not the whole line"}')
            p.evaluate("document.querySelector('#sheet').hidden=true"); n = len(MADE); g = len(GETS); ctx = p.context
            q = page(lang, ctx); q.evaluate("()=>WordamiNameVoice.prepare()"); say(len(GETS) == g and q.evaluate("WordamiNameVoice.has('cv1:5','orus')"), f'{lang}: kept on the device after a restart, nothing fetched')
            ctx.set_offline(True); say(q.evaluate("async id=>{say(BYID[id]);await new Promise(r=>setTimeout(r,500));return !!players.mine&&players.mine.currentTime>0}", card), f'{lang}: plays offline'); ctx.set_offline(False)
            other = page(lang); other.evaluate("()=>{S.me={name:'Greg',g:'m',sayName:true};personalise();return WordamiNameVoice.prepare()}"); say(len(MADE) == n and other.evaluate("WordamiNameVoice.has('cv1:5','orus')"), f'{lang}: another Greg gets the same recordings, no new one is made')
            q.evaluate('openMeForm()'); q.locator('.me-pop [data-say="no"]').click(); q.locator('.me-pop [data-save]').click(); q.wait_for_timeout(400); say(not q.evaluate("WordamiNameVoice.has('cv1:5','orus')") and not q.evaluate("caches.has('wordami-name-voice-v1')"), f'{lang}: No forgets the recordings on this device')
            g = len(GETS); bad = other.evaluate("async()=>{S.me={name:'Иван',g:'m',sayName:true};personalise();return [WordamiNameVoice.on(),await WordamiNameVoice.prepare()]}"); say(bad == [False, 0] and len(GETS) == g, f'{lang}: a name the voices cannot read is left alone')
            say(not (p.errs + q.errs + other.errs), f'{lang}: no page errors {p.errs + q.errs + other.errs}')
        b.close()
    print(json.dumps({'passed': not fails, 'fails': len(fails)})); return 1 if fails else 0
if __name__ == '__main__': sys.exit(main())
