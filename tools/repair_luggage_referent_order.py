"""Keep suitcase descriptions with their referents without disabling free word order."""
from pathlib import Path
import shutil
R=Path(__file__).resolve().parents[1];p=R/'index.html';s=p.read_text(encoding='utf8');O=R/'output/luggage-family-3.182';assert not (O/'pre-referent-repair-index.html').exists();shutil.copyfile(p,O/'pre-referent-repair-index.html')
at=s.index('function fixedOk(g,t)');helper='''/* Source-bound meaning blocks for cv24:8: offered blue; owned black.
   Words can move within either description, and whole descriptions can swap places. */
function meaningOrderOK(g,t){
  if(LANG_CODE!=='lt')return true;
  const words=s=>strip(s).split(' ').filter(w=>w&&w!=='jis'&&w!=='yra'),key=a=>a.slice().sort().join(' '),parts=[['ne','melynas'],['mano','lagaminas','juodas']];
  const fit=(w,remaining)=>{if(!remaining.length)return !w.length;return remaining.some((p,i)=>key(w.slice(0,p.length))===key(p)&&fit(w.slice(p.length),remaining.filter((_,k)=>k!==i)));};
  const tw=words(t),gw=words(g),expected=parts.flat();
  if(key(tw)!==key(expected)||!fit(tw,parts)||key(gw)!==key(tw))return true;
  return fit(gw,parts);
}
''';s=s[:at]+helper+s[at:]
old="return tw.every((w,k)=>!F.includes(w)||k+1>=tw.length||gw.some((x,m)=>x===w&&gw[m+1]===tw[k+1]));}";assert old in s;s=s.replace(old,"return meaningOrderOK(g,t)&&tw.every((w,k)=>!F.includes(w)||k+1>=tw.length||gw.some((x,m)=>x===w&&gw[m+1]===tw[k+1]));}")
old="  if(!G.length||!T.length)return null;";assert old in s;s=s.replace(old,old+"\n  if(!meaningOrderOK(given,target))return {html:'Keep each colour with its suitcase: the offered bag is blue; your practice bag is black.',typo:false,cmp:''};")
old="part=a.split(' ').every(w=>lw.some(x=>strip(x)===strip(w)));";assert old in s;s=s.replace(old,"part=a.split(' ').every(w=>lw.some(x=>strip(x)===strip(w)))&&meaningOrderOK(a,ln.lt);")
p.write_text(s,encoding='utf8');print('Applied source-bound referent guard to typed and speech-token free-order matching.')
