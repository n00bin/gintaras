"""Record only Eglė's missing female-addressed question; never rewrite a course/audio map."""
import base64
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import urllib.error
import urllib.request

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_audio as audio

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output' / 'restaurant-question-audio'
TEXT = 'Ar jūs alergiška?'


def main():
    course = audio.course()
    assert course['castGv']['Eglė'] == 'aoede'
    assert course['speakers']['cv3:9'] == 'Eglė'
    assert next(e['text'] for e in course['groups']['cv3'] if e['id'] == 'cv3:9') == 'Ar jūs alergiškas?'
    OUT.mkdir(parents=True, exist_ok=True)
    dest = OUT / 'lt-egle-allergy-female-v1.mp3'
    if dest.exists():
        raise SystemExit('Recording exists; refusing an accidental duplicate paid request.')
    body = {'input': {'text': TEXT}, 'voice': {'languageCode': 'lt-LT', 'name': 'lt-LT-Chirp3-HD-Aoede'}, 'audioConfig': {'audioEncoding': 'MP3'}}
    # Keep the credential and authenticated URL inside this process; errors are sanitized.
    request = urllib.request.Request('https://texttospeech.googleapis.com/v1/text:synthesize?key=' + audio.google_key(), data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(request, timeout=40) as response:
            result = json.load(response)
    except urllib.error.HTTPError as error:
        raise SystemExit('Google TTS HTTP ' + str(error.code) + '; no recording saved.') from None
    except (OSError, ValueError):
        raise SystemExit('Google TTS connection/response failed; no recording saved.') from None
    dest.write_bytes(base64.b64decode(result['audioContent'], validate=True))
    samples = audio.pcm(str(dest))
    duration = len(samples) / 2 / audio.RATE
    assert 0.5 < duration < 8
    record = {'text': TEXT, 'voice': body['voice'], 'source_line': 'cv3:9', 'named_speaker': 'Eglė', 'learner_gender': 'f', 'duration_seconds': duration, 'sha256': hashlib.sha256(dest.read_bytes()).hexdigest(), 'bytes': dest.stat().st_size, 'source': 'Existing Google Cloud TTS integration; one bounded synthesis request.', 'limits': 'Decoded generated audio, not a native-speaker pronunciation certification.'}
    (OUT / 'record.json').write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    print(json.dumps({'recorded': True, 'duration_seconds': duration, 'bytes': record['bytes']}))


if __name__ == '__main__':
    main()
