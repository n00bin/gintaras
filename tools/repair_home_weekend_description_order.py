"""Place v6 art descriptions after the existing description object initializes."""
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
assert "const APP_RELEASE='3.187';" in (R/'index.html').read_text(encoding='utf8')
module=R/'lithuanian-dialogue-context.js';s=module.read_text(encoding='utf8')
needle='Object.assign(descriptions,{"rain-cold-v6"'
assert s.count(needle)==1
line_start=s.rfind('\n',0,s.index(needle))+1
end=s.index('\n',line_start)
insertion=s[line_start:end]+'\n';s=s[:line_start]+s[end+1:]
anchor='function image(key,g)'
assert s.count(anchor)==1
s=s.replace(anchor,insertion+anchor,1)
module.write_text(s,encoding='utf8')
print('Art descriptions now initialize after their registry; diagram IDs remain unchanged.')
