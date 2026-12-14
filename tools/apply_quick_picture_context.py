"""Restore existing reviewed scenes and immediate choice roles in Quick; no answer/grade changes."""
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=R/'index.html';s=p.read_text(encoding='utf8');assert "APP_RELEASE='3.170'" in s
at=s.index('function qcNext(){')
s=s[:at]+'''// A shuffled reply needs its situation and selected practice role, not the old script order.
function qcPictureCue(k){if(LANG.code!=='lt')return null;const choice=(k.c.all||[]).find(l=>l.kind==='c'&&l.opts.some(o=>o.line.id===k.id)),index=choice?.opts.findIndex(o=>o.line.id===k.id),role=choice&&k.c.live?.choiceVisuals?.[choice.id]?.options[index],beat=k.they&&k.c.live?.beats?.[k.they.id];return role?{role}:beat?{beat}:null;}
function qcPictureMessage(cue,message){if(!cue)return message;const pictures=cue.role?'<div class="qc-role-visual" role="img" aria-label="'+esc(cue.role.label)+'">'+cue.role.html+'</div>':cue.beat[0].map(lvPic).join('');return '<div class="lv-panel lv-beat qc-cue">'+(cue.role?'<p class="qc-role-label">Practice role</p>':'')+'<div class="lv-pics"'+(cue.role?'':' role="img" aria-label="'+esc(cue.beat[1])+'"')+'>'+pictures+'</div>'+message+'</div>';}
''' +s[at:]
s=s.replace("C.stage=['pick','tap','fill','type'][Math.min(3,r.lvl)];", "C.pictureCue=qcPictureCue(k);const chat=$('#stage .chat');for(const cls of ['lv-stair-chat','lv-context-chat','qc-context'])chat.classList.toggle(cls,!!C.pictureCue);\n  C.stage=['pick','tap','fill','type'][Math.min(3,r.lvl)];")
# Only the Quick insertion, not the ordinary story insertion.
a=s.index('function qcNext(){');b=s.index('function qcGrade(',a);block=s[a:b]
block=block.replace("msgs.insertAdjacentHTML('beforeend','<div class=\"msg them\">'", "msgs.insertAdjacentHTML('beforeend',qcPictureMessage(C.pictureCue,'<div class=\"msg them\">'")
block=block.replace("+'</div>');chatScroll();", "+'</div>'));chatScroll();")
s=s[:a]+block+s[b:]
s=s.replace("pictureConversation(C.c)&&!C.quick&&stage!=='tap'", "pictureConversation(C.c)&&(!C.quick||C.pictureCue)&&stage!=='tap'").replace("if(pictureConversation(C.c)&&!C.quick){const request", "if(pictureConversation(C.c)&&(!C.quick||C.pictureCue)){const request")
at=s.index('.lv-panel p{')
s=s[:at]+'''.qc-cue .qc-role-visual{display:flex;align-items:center;justify-content:center;width:170px;height:150px}.qc-cue .qc-role-visual svg,.qc-cue .qc-role-visual img{width:auto;max-width:100%;height:140px;object-fit:contain}.qc-cue .qc-role-label{font-size:14px;margin:0 0 4px}.qc-context .scene small{font-size:13px}
@media(max-height:660px){.qc-cue .qc-role-visual{height:112px}.qc-cue .qc-role-visual svg,.qc-cue .qc-role-visual img{height:104px}.qc-context .scene .tiny{display:none}.qc-context .scene strong{font-size:18px}.qc-context .qc-cue .qc-role-label{display:block;font-size:12px}}
''' +s[at:]
s=s.replace("const APP_RELEASE='3.170';","const APP_RELEASE='3.171';").replace('const APP_VERSION=242;','const APP_VERSION=243;')
a=s.index("const WHATS_NEW='");b=s.index('\n',a);s=s[:a]+"const WHATS_NEW='Quick chat now brings back reviewed scene pictures and selected practice roles, so you can work out your reply from the situation. Audio-only messages stay hidden until requested.';"+s[b:];p.write_text(s,encoding='utf8')
p=R/'sw.js';s=p.read_text(encoding='utf8').replace('gintaras-shell-v242','gintaras-shell-v243');p.write_text(s,encoding='utf8')
