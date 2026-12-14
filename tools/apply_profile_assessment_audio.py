"""Authorise current personalised recordings only for source cards in the active unit check."""
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=R/'unit-progress.js';s=p.read_text(encoding='utf8')
old="function canAssessPhrase(text){return placements.some(e=>canAssess(e.activityId)&&core.definition(e.activityId).requiredPhrases.includes(text));}"
new="// A supported profile change alters source wording while its assessment card IDs stay the same.\nfunction canAssessPhrase(text){return placements.some(e=>canAssess(e.activityId)&&e.sourceCardIds.some(id=>BYID[id]?.lt===text));}"
assert old in s;s=s.replace(old,new);p.write_text(s,encoding='utf8')
p=R/'index.html';s=p.read_text(encoding='utf8');assert "APP_RELEASE='3.176'" in s;s=s.replace("APP_RELEASE='3.176'", "APP_RELEASE='3.177'").replace('const APP_VERSION=248;', 'const APP_VERSION=249;');a=s.index("const WHATS_NEW='");b=s.index('\n',a);s=s[:a]+"const WHATS_NEW='Unit-check recordings now follow your current gender and name wording after a profile change. Recording access stays limited to the source cards in the active check.';"+s[b:];p.write_text(s,encoding='utf8')
p=R/'sw.js';s=p.read_text(encoding='utf8').replace('gintaras-shell-v248','gintaras-shell-v249');p.write_text(s,encoding='utf8')
