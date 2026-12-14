"""Save independent receptive targets for new Lithuanian generated application visits."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
p=R/'unit-application-content.js';s=p.read_text(encoding='utf8');assert 'const first=v?1:0,second=v?3:2;' in s
s=s.replace("for(const row of rows){", "// Four independently drawn source selections: two reading and two listening targets.\n// Visits without a plan keep their original variant so saved work never changes.\nconst selection=LANG.code==='lt'?Object.freeze({create:()=>Array.from({length:4},()=>Math.random()<.5?0:1),valid:p=>Array.isArray(p)&&p.length===4&&p.every(v=>v===0||v===1)}):null;\nfor(const row of rows){")
s=s.replace("speech:'a',build:v=>{", "speech:'a',selection,build:(v,plan)=>{")
s=s.replace('const first=v?1:0,second=v?3:2;', 'const chosen=selection?.valid(plan)?plan:null,first=chosen?chosen[0]:v?1:0,second=chosen?2+chosen[1]:v?3:2,heardFirst=chosen?chosen[2]:1-first,heardSecond=chosen?2+chosen[3]:5-second;')
s=s.replace('audio:keys[1-first]', 'audio:keys[heardFirst]').replace('answer:keys[1-first]', 'answer:keys[heardFirst]').replace('audio:keys[5-second]', 'audio:keys[heardSecond]').replace('answer:keys[5-second]', 'answer:keys[heardSecond]');p.write_text(s,encoding='utf8')
p=R/'unit-application.js';s=p.read_text(encoding='utf8');assert s.count('topic.build(state.variant)')==2
s=s.replace('&&[0,1].includes(s.variant))state=s;', "&&[0,1].includes(s.variant)&&(!Object.hasOwn(s,'plan')||!!topic.selection?.valid(s.plan)))state=s;")
s=s.replace('variant:Math.random()<.5?0:1};save();', 'variant:Math.random()<.5?0:1,...(topic.selection?{plan:topic.selection.create()}:{})};save();')
s=s.replace('topic.build(state.variant)', 'topic.build(state.variant,state.plan)');p.write_text(s,encoding='utf8')
p=R/'index.html';s=p.read_text(encoding='utf8');assert "APP_RELEASE='3.171'" in s;s=s.replace("APP_RELEASE='3.171'", "APP_RELEASE='3.172'").replace('const APP_VERSION=243;', 'const APP_VERSION=244;');a=s.index("const WHATS_NEW='");b=s.index('\n',a);s=s[:a]+"const WHATS_NEW='New Lithuanian unit visits choose listening details independently from reading details. Saved visits keep their questions, so guessing the opposite answer no longer works as a fixed rule.';"+s[b:];p.write_text(s,encoding='utf8')
p=R/'sw.js';s=p.read_text(encoding='utf8').replace('gintaras-shell-v243','gintaras-shell-v244');p.write_text(s,encoding='utf8')
