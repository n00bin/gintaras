"""Joins recorded lesson clips into the full A1 conversations (a1-dialogue-content.js) for Spanish and French; nothing is sent to
Google. Lithuanian has its own recordings (build_a1_dialogue_audio.py). Run: python tools/join_a1_dialogues.py"""
import hashlib, json, os, re, subprocess, sys
from pathlib import Path
import imageio_ffmpeg
ROOT = Path(__file__).resolve().parents[1]; OUT = ROOT / 'audio/a1'; RATE = 24000; FF = imageio_ffmpeg.get_ffmpeg_exe(); GAP = .45
sys.stdout.reconfigure(encoding='utf-8')
def pcm(p): return subprocess.run([FF, '-v', 'error', '-i', str(p), '-f', 's16le', '-ac', '1', '-ar', str(RATE), '-'], capture_output=True, check=True).stdout
def main():
    path = ROOT / 'a1-dialogue-assets.js'; t = path.read_text(encoding='utf-8'); A = json.loads(t[t.index('{'):t.rindex('}') + 1]); files = {}
    for lang in ('es', 'fr'):
        src = "global.window=global;global.LANG={code:process.argv[1]};require('./a1-dialogue-content.js');const c={};new Function('c',\"function norm(s){return s.toLowerCase().trim()}function esc(s){return s;}\"+require('fs').readFileSync('lang/'+process.argv[1]+'.js','utf8')+';c.i=ITEMS.map(i=>[i.lt,i.id]);c.s=SMAP')(c);console.log(JSON.stringify({d:WordamiA1DialogueContent,i:c.i,s:c.s}))"
        D = json.loads(subprocess.check_output(['node', '-e', src, lang], cwd=ROOT).decode('utf-8')); ids = {}
        for text, i in D['i']: ids.setdefault(text, i)
        for d in D['d']:
            raw, seg, at = bytearray(), [], 0.0
            for who, text in d['lines']:
                i = ids[text]; g = re.match(r'[a-z]+\d+', i)[0]; a, n = D['s'][who][g][i]; f = ROOT / 'audio' / lang / f'{who}_{g}.mp3'
                if f not in files: files[f] = pcm(f)
                clip = files[f][int(a * RATE) * 2:int((a + n) * RATE) * 2]; length = len(clip) / 2 / RATE
                seg.append({'speaker': who, 'text': text, 'start': round(at, 3), 'duration': round(length, 3)}); raw += clip + bytes(int(GAP * RATE) * 2); at += length + GAP
            h = hashlib.sha256(json.dumps([d['lines'], seg], ensure_ascii=False).encode()).hexdigest()[:10]; name = f"{lang}-{d['id']}.{h}.mp3"
            if not (OUT / name).exists(): subprocess.run([FF, '-v', 'error', '-y', '-f', 's16le', '-ar', str(RATE), '-ac', '1', '-i', '-', '-b:a', '64k', str(OUT / name)], input=bytes(raw), check=True)
            A[f"{lang}-{d['id']}"] = {'hash': h, 'url': 'audio/a1/' + name, 'duration': round(at, 3), 'segments': seg}; print(lang, d['id'], round(at, 1), 's')
    new = path.with_suffix('.js.new'); new.write_text('globalThis.WordamiA1DialogueAssets=' + json.dumps(A, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8', newline='\n'); os.replace(new, path)
if __name__ == '__main__': main()
