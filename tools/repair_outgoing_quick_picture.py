"""Supply finite outgoing intention when an authored Quick reply has no partner row."""
from pathlib import Path
import shutil
R=Path(__file__).resolve().parents[1];O=R/'output/moving-shopping-3.180';assert not (O/'pre-outgoing-cue-index.html').exists();shutil.copyfile(R/'index.html',O/'pre-outgoing-cue-index.html');shutil.copyfile(R/'lithuanian-dialogue-context.js',O/'pre-outgoing-cue-dialogue-context.js')
for name in ['verification.json','flows-verification.json']:shutil.copyfile(O/name,O/('pre-outgoing-cue-'+name))
for name in ['tools/moving_shopping_context_fragment.js','lithuanian-dialogue-context.js']:
 p=R/name;s=p.read_text(encoding='utf8');needle=" const consider={label:'Consider the jacket purchase'";assert needle in s;s=s.replace(needle," const market=by?.cv5;if(market?.__dialogueContext)market.live.replyBeats={'cv5:10':essential('card-question-v1','Payment question: card.')};\n"+needle);p.write_text(s,encoding='utf8')
p=R/'index.html';s=p.read_text(encoding='utf8');needle="beat=k.they&&k.c.live?.beats?.[k.they.id]";assert needle in s;s=s.replace(needle,"beat=k.c.live?.replyBeats?.[k.id]||(k.they&&k.c.live?.beats?.[k.they.id])")
needle="if(!k.they){C.lastWho=k.c.cast[0].name;chatScroll();return later(()=>convTurn(k.me),500);}"
assert needle in s;s=s.replace(needle,"if(!k.they){C.lastWho=k.c.cast[0].name;if(C.pictureCue)msgs.insertAdjacentHTML('beforeend',qcPictureMessage(C.pictureCue,''));chatScroll();return later(()=>convTurn(k.me),500);}");p.write_text(s,encoding='utf8');print('Repaired finite outgoing Quick cue; no partner message or audio invented.')
