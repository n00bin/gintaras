"""Keep unsubmitted unit-application writing per existing saved visit and task."""
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=R/'unit-application.js';s=p.read_text(encoding='utf8')
assert "function advance(){state.step++;" in s
s=s.replace("function advance(){state.step++;", "function advance(){if(state.drafts&&typeof state.drafts==='object')delete state.drafts[taskIds[state.step]];state.step++;")
needle="function advance(){"
at=s.index(needle)
s=s[:at]+"function savedDraft(taskId){const text=state?.drafts?.[taskId];return typeof text==='string'?text.slice(0,400):'';}\n function keepDraft(taskId,text){const prior=state.drafts&&typeof state.drafts==='object'&&!Array.isArray(state.drafts)?state.drafts:{};state.drafts={...prior,[taskId]:text.slice(0,400)};save();}\n "+s[at:]
s=s.replace("field.oninput=()=>ui.status('');", "field.value=savedDraft(taskId);field.oninput=()=>{keepDraft(taskId,field.value);ui.status('');};")
assert 'field.value=savedDraft(taskId)' in s;p.write_text(s,encoding='utf8')
p=R/'index.html';s=p.read_text(encoding='utf8');assert "APP_RELEASE='3.172'" in s;s=s.replace("APP_RELEASE='3.172'", "APP_RELEASE='3.173'").replace('const APP_VERSION=244;', 'const APP_VERSION=245;');a=s.index("const WHATS_NEW='");b=s.index('\n',a);s=s[:a]+"const WHATS_NEW='Unit writing tasks now keep unfinished replies when you save and close or reload. Each draft stays with its own task and visit; submitting it still uses the same checks.';"+s[b:];p.write_text(s,encoding='utf8')
p=R/'sw.js';s=p.read_text(encoding='utf8').replace('gintaras-shell-v244','gintaras-shell-v245');p.write_text(s,encoding='utf8')
