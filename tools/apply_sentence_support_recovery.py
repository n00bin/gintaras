"""Persist requested MAKE support immediately and restore the same support on draw."""
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=R/'index.html';s=p.read_text(encoding='utf8');assert "APP_RELEASE='3.180'" in s
old='''    {const h=st.querySelector('#mkhint');if(h)h.onclick=()=>{ex.helped=true;h.hidden=true;const w=st.querySelector('#mkwords');w.hidden=false;
      w.innerHTML='The words, mixed up: '+shuffle(m.lt.replace(/[.,!?]/g,'').split(/\\s+/)).map(x=>'<b lang="'+LANG.code+'">'+esc(x.toLowerCase())+'</b>').join(' · ');};}}'''
new='''    const showMakeWords=()=>{const w=st.querySelector('#mkwords');w.hidden=false;
      w.innerHTML='The words, mixed up: '+shuffle(m.lt.replace(/[.,!?]/g,'').split(/\\s+/)).map(x=>'<b lang="'+LANG.code+'">'+esc(x.toLowerCase())+'</b>').join(' · ');};
    if(ex.helped)showMakeWords();
    {const h=st.querySelector('#mkhint');if(h)h.onclick=()=>{ex.helped=true;keepPlace();h.hidden=true;showMakeWords();};}}'''
assert old in s;s=s.replace(old,new).replace("APP_RELEASE='3.180'","APP_RELEASE='3.181'").replace('const APP_VERSION=252;','const APP_VERSION=253;');a=s.index("const WHATS_NEW='");b=s.index('\n',a);s=s[:a]+"const WHATS_NEW='Requested sentence-building word help now stays saved through reload. The word bank reopens with your draft, and assisted answers stay separate from independent sentence recall.';"+s[b:];p.write_text(s,encoding='utf8')
p=R/'sw.js';s=p.read_text(encoding='utf8');assert 'gintaras-shell-v252' in s;p.write_text(s.replace('gintaras-shell-v252','gintaras-shell-v253'),encoding='utf8');print('Sentence-building assistance persistence/restoration applied; app checks pending.')
