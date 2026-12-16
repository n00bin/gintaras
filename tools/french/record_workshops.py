"""Records the French all-skills workshops with the project's Google voices and lists them in workshops-audio-fr.js (loaded only for
French). Same file names, voices and fingerprints as the Lithuanian and Spanish ones, so unchanged texts are never paid for twice.
Run: python tools/french/record_workshops.py [--dry-run | --check]"""
import hashlib, json, os, subprocess, sys, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / 'tools')); sys.argv.append('fr')
import make_audio as audio
from build_interaction_practice_audio import voice_for_id
sys.stdout.reconfigure(encoding='utf-8')
OUT = ROOT / 'workshops-audio-fr.js'; PAUSE = .75
PROGRAM = ("global.LANG={code:'fr'};require('./tools/course_content_loader.js');console.log(JSON.stringify({units:WordamiSkillsContent.units,vocabulary:WordamiVocabularyContent.units,"
           "listening:WordamiListeningTransferContent.units,interaction:WordamiInteractionPracticeContent.units,capstones:WordamiCapstoneContent.units}))")

LISTEN = {'B1-housing': 'Iapetus'}   # the plumber is a man

def digest(text, voice): return hashlib.sha256(json.dumps(['fr', text, voice], ensure_ascii=False).encode()).hexdigest()[:12]

def wanted(c):
    """(list, id, text, voice, folder)"""
    joined = {x['id'] for x in c['capstones']}
    for u in c['units']:
        if u['id'] in joined: continue
        yield 'skills', f"fr.{u['id']}.listen", u['listen'], LISTEN.get(u['id'], 'Achernar'), 'skills'
        for i, t in enumerate(u['turns']): yield 'skills', f"fr.{u['id']}.turn-{i}", t[0], 'Iapetus', 'skills'
        for i, w in enumerate(c['vocabulary'][u['id']]): yield 'skills', f"fr.{u['id']}.word-{i}", w['text'], 'Achernar', 'skills'
    for uid, spec in c['listening'].items():
        for v in spec['variants']: yield 'listening', f"fr.{uid}.{v['id']}", v['text'], v.get('voice', 'Achernar'), 'listening-transfer'
    for uid, spec in c['interaction'].items():
        for branch, text in list(spec['replies'].items()) + [(f'question-{q[0]}', q[1]) for q in spec['questions']]:
            i = f'fr.{uid}.{branch}'; yield 'interaction', i, text, voice_for_id(i), 'interaction-practice'

def main():
    c = json.loads(subprocess.check_output(['node', '-e', PROGRAM], cwd=ROOT).decode('utf8')); old = {}
    if OUT.exists(): t = OUT.read_text(encoding='utf-8'); old = json.loads(t[t.index('=', t.index('const A')) + 1:t.index(';\n')])
    A = {'skills': {}, 'listening': {}, 'interaction': {}}; jobs = {}; alias = []; made = {a['hash']: a for x in old.values() for a in x.values()}
    for kind, i, text, voice, folder in wanted(c):
        h = digest(text, voice)
        if h in made and (ROOT / made[h]['url']).is_file(): A[kind][i] = made[h]
        else: jobs.setdefault(h, (text, voice, ROOT / 'audio' / folder / f'{i}.{h}.mp3')); alias.append((kind, i, h))
    letters = sum(len(j[0]) for j in jobs.values()); print(f'{len(jobs)} recordings to make, {letters} letters')
    if '--dry-run' in sys.argv: return 0
    if '--check' in sys.argv and jobs: return 1
    key = audio.google_key() if jobs else None; lock = threading.Lock()
    def write():
        text = '/* Recordings for the French workshops. Made by tools/french/record_workshops.py. */\n(()=>{const A=' + json.dumps(A, ensure_ascii=False, separators=(',', ':')) + ';\nObject.assign(globalThis.WordamiSkillsAudio,A.skills);Object.assign(globalThis.WordamiListeningTransferAudio,A.listening);Object.assign(globalThis.WordamiInteractionPracticeAudio,A.interaction);})();\n'
        new = OUT.with_suffix('.js.new'); new.write_text(text, encoding='utf-8', newline='\n'); os.replace(new, OUT)
    def record(item):
        h, (text, voice, target) = item; target.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory() as tmp:
            f = str(Path(tmp) / 'x.mp3')
            for words in (text, text, text.rstrip('.!?… ') + '.', text.rstrip('.!?… ').capitalize() + '!'):
                audio.synth(key, words, voice, f); s = np.frombuffer(audio.pcm(f), dtype=np.int16).astype(np.float32)
                if s.size and float(np.abs(s).mean()) >= 40: break
            else: print('TOO QUIET', target.name, text, flush=True); return
            os.replace(f, target) if os.path.splitdrive(f)[0] == target.drive else target.write_bytes(Path(f).read_bytes())
        a = {'hash': h, 'url': target.relative_to(ROOT).as_posix(), 'duration': round(s.size / audio.RATE, 3), 'characters': len(text), 'voice': voice, 'language': 'fr'}
        with lock:
            for kind, i, x in alias:
                if x == h: A[kind][i] = a
            write()
    with ThreadPoolExecutor(3) as pool: list(pool.map(record, jobs.items()))
    # the end-of-level workshops: two recordings joined, words and partner lines shared with their sources
    for spec in c['capstones']:
        uid = spec['id']; u = next(x for x in c['units'] if x['id'] == uid); h = digest(u['listen'], 'Achernar'); i = f'fr.{uid}.listen'; target = ROOT / 'audio/skills' / f'{i}.{h}.mp3'
        src = [A['skills'][f'fr.{s}.listen'] for s in spec['sourceUnits']]
        if not target.is_file():
            raw = audio.pcm(str(ROOT / src[0]['url'])) + bytes(round(audio.RATE * PAUSE) * 2) + audio.pcm(str(ROOT / src[1]['url']))
            subprocess.run([audio.FFMPEG, '-v', 'error', '-y', '-f', 's16le', '-ar', str(audio.RATE), '-ac', '1', '-i', '-', '-b:a', '64k', str(target)], input=raw, check=True)
        A['skills'][i] = {'hash': h, 'url': target.relative_to(ROOT).as_posix(), 'duration': round(len(audio.pcm(str(target))) / 2 / audio.RATE, 3), 'characters': len(u['listen']), 'voice': 'Achernar', 'language': 'fr', 'preparedSourceCombination': True, 'sourceUnits': spec['sourceUnits']}
        for n, (s, k) in enumerate(spec['wordSources']): A['skills'][f'fr.{uid}.word-{n}'] = A['skills'][f'fr.{s}.word-{k}']
        for n, (s, k) in enumerate(spec['turnSources']): A['skills'][f'fr.{uid}.turn-{n}'] = A['skills'][f'fr.{s}.turn-{k}']
    write(); missing = [i for k, i, t, v, f in wanted(c) if i not in A[k]]
    print(f"ready: {sum(map(len, A.values()))} entries, missing {missing[:10]}"); return 1 if missing else 0

if __name__ == '__main__': sys.exit(main())
