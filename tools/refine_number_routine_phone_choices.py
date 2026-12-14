"""Make the opted-in practice calendar and role instructions readable on phones."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
for name in ['lithuanian-dialogue-context.js','output/number-time-routine-fragment.js']:
 p=R/name;s=p.read_text(encoding='utf8')
 old="return '<svg viewBox=\"0 0 128 92\" aria-hidden=\"true\" focusable=\"false\">'+body+'</svg>';"
 new="return '<svg viewBox=\"0 0 128 '+(kind==='day'?'126':'92')+'\" aria-hidden=\"true\" focusable=\"false\">'+body+(kind==='day'?'<text x=\"64\" y=\"120\" text-anchor=\"middle\" font-family=\"sans-serif\" font-size=\"40\" font-weight=\"700\" fill=\"#14264e\">'+value+'</text>':'')+'</svg>';"
 assert old in s;s=s.replace(old,new)
 s=s.replace("context:'Practice week starts Monday.',html:","context:'Practice week starts Monday.',wide:true,html:")
 p.write_text(s,encoding='utf8')
p=R/'index.html';s=p.read_text(encoding='utf8')
old="+(c.live?.compact?' lv-context-chat':'')"
assert s.count(old)==2;s=s.replace(old,old+"+(c.live?.retainRoleCue?' lv-role-context':'')")
old="'<span class=\"choice-visual\">'+visual.options[k].html"
new="'<span class=\"choice-visual'+(visual.options[k].wide?' choice-visual-wide':'')+'\">'+visual.options[k].html"
assert old in s;s=s.replace(old,new)
css='''
.lv-role-context.lv-choice .choice-visual.choice-visual-wide{width:80px}
@media(max-height:660px){#stage .chat.lv-role-context.lv-choice .turn .hint.big{position:static;width:auto;height:auto;overflow:visible;clip-path:none;white-space:normal;font-size:16px;line-height:1.2}#stage .chat.lv-role-context.lv-choice .lv-pics img.lv-stairs{height:80px}}
'''
at=s.index('.lv-panel p{');s=s[:at]+css+s[at:];p.write_text(s,encoding='utf8')
print('Refined practice calendar and visible short-phone choice instructions.')
