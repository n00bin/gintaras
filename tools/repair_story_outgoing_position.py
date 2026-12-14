"""Put the current outgoing intention after prior replies rather than around an old utterance."""
import shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1];O=R/'output/train-context-3.184';p=R/'index.html';s=p.read_text(encoding='utf8')
old="if(!cue?.role&&!C.c.live?.replyBeats?.[ln.id])return;const last="
new="""if(!cue?.role){if(!C.c.live?.replyBeats?.[ln.id])return;const msgs=$('#msgs');msgs.querySelectorAll('[data-story-outgoing]').forEach(el=>{if(el.dataset.storyOutgoing===ln.id)el.remove();});msgs.insertAdjacentHTML('beforeend',qcPictureMessage(cue,'').replace('<div ','<div data-story-outgoing="'+esc(ln.id)+'" '));C.beat=1;chatScroll();return;}const last="""
assert s.count(old)==1
out=O/'pre-outgoing-position-repair-index.html';assert not out.exists();out.write_text(s,encoding='utf8')
for name in ['verification.json','flows-verification.json','choice-goals-verification.json']:
 src=O/name;dest=O/('pre-layout-'+name)
 if src.exists():assert not dest.exists();shutil.copyfile(src,dest)
src=R/'output/train-reply-note-3.184/verification.json'
if src.exists():shutil.copyfile(src,O/'pre-layout-note-verification.json')
p.write_text(s.replace(old,new),encoding='utf8');print('Placed explicit outgoing story intention after prior replies, with no fabricated partner message.')
