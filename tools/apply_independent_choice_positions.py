"""Remove answer-position history conditioning; retain each existing independent shuffle."""
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=R/'index.html';s=p.read_text(encoding='utf8');assert "APP_RELEASE='3.178'" in s
a=s.index('/* (Round 12) the right answer never sits');b=s.index('function shuffle(a)',a);s=s[:a]+s[b:]
old="    {const key=o=>o.map(x=>x.id).join('|'),last=(Q.optsSeen=Q.optsSeen||{})[it.id];let n=0;while(n++<8&&key(opts)===last)opts=shuffle(opts);Q.optsSeen[it.id]=key(opts);}\n    opts=evenSlot(opts,it);\n";assert old in s;s=s.replace(old,'')
old="evenSlot(shuffle([d.ans].concat(optsNow(d))),d.ans)";assert old in s;s=s.replace(old,"shuffle([d.ans].concat(optsNow(d)))")
assert 'evenSlot' not in s and 'Q.lastSlot' not in s and 'Q.optsSeen' not in s
s=s.replace("APP_RELEASE='3.178'","APP_RELEASE='3.179'").replace('const APP_VERSION=250;','const APP_VERSION=251;');a=s.index("const WHATS_NEW='");b=s.index('\n',a);s=s[:a]+"const WHATS_NEW='Lesson choices now shuffle independently, so the previous answer position cannot dictate the next one. Existing lesson progress, memory scheduling and answer checks stay intact.';"+s[b:];p.write_text(s,encoding='utf8')
p=R/'sw.js';s=p.read_text(encoding='utf8');assert 'gintaras-shell-v250' in s;p.write_text(s.replace('gintaras-shell-v250','gintaras-shell-v251'),encoding='utf8');print('Independent lesson-choice positions applied; app verification pending.')
