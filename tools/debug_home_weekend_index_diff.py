import difflib,re
from pathlib import Path
old=Path('output/reference-snapshot-3.186/index.html').read_text(encoding='utf8')
new=Path('index.html').read_text(encoding='utf8')
def norm(src):
 for pattern in [r"const APP_RELEASE='[^']+';",r'const APP_VERSION=\d+;',r"const WHATS_NEW='[^']*';"]:
  src=re.sub(pattern,'',src,count=1)
 return src
oldfn=next(line for line in old.splitlines() if line.startswith('function qcPictureCue('))
newfn=next(line for line in new.splitlines() if line.startswith('function qcPictureCue('))
a=norm(old).splitlines();b=norm(new.replace(newfn,oldfn,1)).splitlines()
for line in list(difflib.unified_diff(a,b,fromfile='snapshot',tofile='current',n=1))[:30]:print(line[:500])
