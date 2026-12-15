"""Records only the clips a group is missing and adds them at the end of its audio files; every clip already there keeps its place.

make_audio.py and make_voices.py record a whole group again when one line is added. This is for a line or two added to a big
group (me2: your own words). It refuses when a text that is already recorded has changed: that group needs the full tool.

Run:  python tools/append_clips.py me2 [--dry-run]     Costs about $0.03 per 1,000 letters beyond Google's free allowance."""
import json, os, subprocess, sys, tempfile, wave
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_audio import AUDIO, FFMPEG, GAP, MANIFEST, RATE, VOICES, course, google_key, pcm, write_smap  # noqa: E402
from make_voices import MANIFEST as VMANIFEST  # noqa: E402
from rerecord_clips import take  # noqa: E402
sys.stdout.reconfigure(encoding='utf-8')


def main():
    group = next(a for a in sys.argv[1:] if not a.startswith('-')); dry = '--dry-run' in sys.argv
    d = course(); entries, smap = d['groups'][group], d['smap']
    man, vman = json.load(open(MANIFEST, encoding='utf8')), json.load(open(VMANIFEST, encoding='utf8'))
    want = {v: entries for v in VOICES} if not group.startswith('cv') else {}
    if group.startswith('cv') or group == 'me2':
        for e in entries:
            who = d['speakers'].get(e['id'][4:].split('~')[0] if group == 'me2' else e['id'])
            for v in (list(d['meGv'].values()) if who == 'me' else [d['castGv'][who]] if who in d['castGv'] else []):
                want.setdefault(v, []).append(e)
    plan = {}
    for v, es in want.items():
        known = man[group] if v in VOICES else vman[f'{v}_{group}']
        changed = [e['id'] for e in es if e['id'] in known and known[e['id']] != e['text']]
        assert not changed, f'{v}: texts changed, record the whole group instead: {changed[:3]}'
        new = [e for e in es if e['id'] not in smap.get(v, {}).get(group, {})]
        if new: plan[v] = new
    print({v: [e['id'] for e in es] for v, es in plan.items()}, 'letters', sum(len(e['text']) for es in plan.values() for e in es))
    if dry or not plan: return 0
    key, letters, done = google_key(), 0, {}
    with tempfile.TemporaryDirectory() as tmp:
        for v, es in plan.items():   # every take first: nothing on disk changes unless all of them worked
            for e in es:
                print(v, e['id'], flush=True); raw, n = take(key, e['text'], v, tmp); letters += n
                if raw is None: sys.exit('A take stayed too quiet; nothing was changed.')
                done.setdefault(v, []).append((e, raw))
        for v, clips in done.items():
            path = os.path.join(AUDIO, f'{v}_{group}.mp3'); data = bytearray(pcm(path)); seg = smap[v][group]
            gap = b'\x00\x00' * int(GAP * RATE); end = max(s + n for s, n in seg.values()); need = int((end + GAP) * RATE) * 2
            if len(data) < need: data += b'\x00' * (need - len(data))
            for e, raw in clips:
                seg[e['id']] = [round(len(data) / 2 / RATE, 3), round(len(raw) / 2 / RATE, 3)]; data += raw + gap
            wav = os.path.join(tmp, 'g.wav')
            with wave.open(wav, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(bytes(data))
            subprocess.run([FFMPEG, '-v', 'error', '-y', '-i', wav, '-ac', '1', '-ar', str(RATE), '-b:a', '48k', path], check=True)
            if v in VOICES: man[group] = {e['id']: e['text'] for e in entries}
            else: vman[f'{v}_{group}'] = {e['id']: e['text'] for e in want[v]}
    write_smap(smap)
    json.dump(man, open(MANIFEST, 'w', encoding='utf8'), ensure_ascii=False, indent=0, sort_keys=True)
    json.dump(vman, open(VMANIFEST, 'w', encoding='utf8'), ensure_ascii=False, indent=0, sort_keys=True)
    print(f'Done. {letters} letters sent to Google.'); return 0


if __name__ == '__main__':
    sys.exit(main())
