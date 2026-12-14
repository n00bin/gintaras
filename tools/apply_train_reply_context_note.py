"""Explain one source non-answer after reading, never before incoming listening."""
from pathlib import Path

R=Path(__file__).resolve().parents[1]
p=R/'lithuanian-dialogue-context.js'
s=p.read_text(encoding='utf8')
anchor=' luggageFamilyApply(by);\n'
assert s.count(anchor)==1 and 'replyContextNotes' not in s
s=s.replace(anchor,anchor+" const train=by?.cv26;if(train)train.replyContextNotes={'cv26:12':'Agnė tells you how long she works. She has not said when she finishes.'};\n")
p.write_text(s,encoding='utf8')
p=R/'index.html';s=p.read_text(encoding='utf8')
old="  return '<span class=\"lt\">'+lt+'</span><span class=\"tr\" hidden>'+esc(ln.en)+'</span>';}"
new="""  const context=CV.c.replyContextNotes?.[ln.id],note=context?'<small class="note reply-context-note">'+esc(context)+'</small>':'';
  /* An explicit meaning reveal explains an incoming non-answer without giving it away before listening. */
  return '<span class="lt">'+lt+'</span>'+(context&&CV.mode!=='text'?'<button type="button" class="earnote reply-context-prompt" data-context-meaning aria-expanded="false">Meaning and context</button>':'')+'<span class="tr" hidden>'+esc(ln.en)+(CV.mode==='text'?'':note)+'</span>'+(CV.mode==='text'?note:'');}"""
assert s.count(old)==1;s=s.replace(old,new)
anchor="  const ear=e.target.closest('[data-ear]');"
assert s.count(anchor)==1
s=s.replace(anchor,"  const context=e.target.closest('[data-context-meaning]');if(context){const tr=context.closest('.bub').querySelector('.tr');tr.hidden=!tr.hidden;context.setAttribute('aria-expanded',String(!tr.hidden));chatScroll();return;}\n"+anchor)
s=s.replace('.msg .tr{font-size:14px;opacity:.75}', '.msg .tr{font-size:14px;opacity:.75}\n.reply-context-note{display:block;margin-top:8px;padding-top:6px;border-top:1px solid currentColor}')
s=s.replace("APP_RELEASE='3.182'","APP_RELEASE='3.183'").replace('const APP_VERSION=254;','const APP_VERSION=255;')
old="const WHATS_NEW='Lost-luggage and family-photo conversations now use reviewed picture intentions, explicit owners and fictional practice roles. More source-bound shorter replies work with optional English help.';"
assert old in s;s=s.replace(old,"const WHATS_NEW='The train conversation now explains that a work-duration reply leaves the finishing-time question unanswered. Listening keeps this explanation behind the meaning reveal.';")
p.write_text(s,encoding='utf8')
p=R/'sw.js';s=p.read_text(encoding='utf8');assert "gintaras-shell-v254" in s;s=s.replace('gintaras-shell-v254','gintaras-shell-v255');p.write_text(s,encoding='utf8')
print('Applied source-bound train reply context note; no native/audio/credit changes.')
