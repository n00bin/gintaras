"""Infer a displayed choice milestone from its completed selected reply, without credit."""
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=R/'index.html';s=p.read_text(encoding='utf8')
old="const got=id=>{const ix=C.lines.findIndex(l=>l.id===id);return ix>=0&&ix<C.i;}"
new="const got=id=>{const ix=C.lines.findIndex(l=>l.id===id);if(ix>=0)return ix<C.i;const choice=C.c.all.find(l=>l.kind==='c'&&l.id===id);return !!choice?.opts.some(o=>{const k=C.lines.findIndex(l=>l.id===o.line.id);return k>=0&&k<C.i;});}"
assert s.count(old)==1
out=R/'output/train-context-3.184/pre-goal-repair-index.html';out.parent.mkdir(parents=True,exist_ok=True);assert not out.exists();out.write_text(s,encoding='utf8')
p.write_text(s.replace(old,new),encoding='utf8');print('Repaired displayed choice milestones; no progress or credit writes added.')
