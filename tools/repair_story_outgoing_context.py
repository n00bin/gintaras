"""Use an authored outgoing intention after a story branch, retaining its real message."""
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=R/'index.html';s=p.read_text(encoding='utf8')
old="if(!cue?.role)return;const last="
new="if(!cue?.role&&!C.c.live?.replyBeats?.[ln.id])return;const last="
assert s.count(old)==1
out=R/'output/train-context-3.184/pre-outgoing-story-repair-index.html';assert not out.exists();out.write_text(s,encoding='utf8')
p.write_text(s.replace(old,new),encoding='utf8');print('Story branch rejoining now retains explicit outgoing context alongside the real previous message.')
