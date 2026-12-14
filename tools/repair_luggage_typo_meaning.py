"""Spelling forgiveness must not bypass the source referent constraints."""
import shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1];O=R/'output/luggage-family-3.182';p=R/'index.html';s=p.read_text(encoding='utf8');assert not (O/'pre-typo-repair-index.html').exists();shutil.copyfile(p,O/'pre-typo-repair-index.html')
for name in ['verification.json','flows-verification.json','referent-verification.json']:
 if (O/name).exists():shutil.copyfile(O/name,O/('pre-typo-'+name))
needle="  const issues=[],bare=x=>norm(x).replace(/\\s+/g,' ');";assert needle in s
insert="""  /* Check identified source tokens in the learner's order before forgiving a spelling slip. */
  const bound=G.map((w,k)=>{const i=match.findIndex(m=>m&&m.k===k&&['ok','marks','spell'].includes(m.kind));return i>=0?T[i]:w;}).join(' ');
  if(!meaningOrderOK(bound,target))return {html:'Keep each colour with its suitcase: the offered bag is blue; your practice bag is black.',typo:false,cmp:''};
"""
s=s.replace(needle,insert+needle);p.write_text(s,encoding='utf8');print('Spelling fallback now retains source referents; ordinary typo policy unchanged.')
