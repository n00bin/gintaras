"""Let the source clarification button keep native Enter/Space activation."""
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=R/'index.html';s=p.read_text(encoding='utf8')
anchor="const ae=document.activeElement,abf=!!ae&&ae.id==='aheadbuf';if(ae&&ae.tagName==='INPUT'&&!ae.disabled&&!abf)return;"
assert s.count(anchor)==1 and "ae?.matches('[data-context-meaning]')" not in s
out=R/'output/train-reply-note-3.183/pre-keyboard-repair-index.html';assert not out.exists();out.write_text(s,encoding='utf8')
s=s.replace(anchor,anchor+"if(ae?.matches('[data-context-meaning]')&&(e.key==='Enter'||e.key===' '))return;")
p.write_text(s,encoding='utf8');print('Preserved native clarification-button keys; unrelated keyboard routes unchanged.')
