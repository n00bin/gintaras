"""Bind bounded functional captions and keep counter-time art behind heard story reply."""
from pathlib import Path

R=Path(__file__).resolve().parents[1]
assert "const APP_RELEASE='3.187';" in (R/'index.html').read_text(encoding='utf8')
context=R/'lithuanian-dialogue-context.js';source=context.read_text(encoding='utf8')
start_marker='/* Next PATH scenes: image-first outgoing cues; complete source replies stay unchanged. */'
assert source.count(start_marker)==1 and 'storyReplyBeats' not in source
start=source.index(start_marker);end=source.index('globalThis.WordamiDialogueCues=',start)
fragment=(R/'tools/home_weekend_context_fragment.js').read_text(encoding='utf8')
source=source[:start]+fragment+'\n'+source[end:]
context.write_text(source,encoding='utf8')
print('Updated28 approved cues with concise visible captions; counter-time pair is story-only after incoming reply.')
