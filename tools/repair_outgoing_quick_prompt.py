"""Known prepared outgoing picture intentions use the existing independent prompt stage."""
from pathlib import Path
import shutil
R=Path(__file__).resolve().parents[1];O=R/'output/moving-shopping-3.180';p=R/'index.html';s=p.read_text(encoding='utf8');old="C.promptL=k.they?(r.lvl>=3?4:3):1;";assert old in s;assert not (O/'pre-outgoing-prompt-index.html').exists();shutil.copyfile(p,O/'pre-outgoing-prompt-index.html');p.write_text(s.replace(old,"C.promptL=(k.they||C.pictureCue)?(r.lvl>=3?4:3):1;"),encoding='utf8');print('Prepared outgoing picture cues now use the existing independent prompt policy.')
