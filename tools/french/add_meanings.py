"""Add word meanings ("word=meaning", one a line) to extras.json: python tools/french/add_meanings.py FILE [extras.json]. Existing ones are kept."""
import json, sys
from pathlib import Path
p = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent / 'extras.json'; X = json.loads(p.read_text(encoding='utf-8')); n = 0
have = {k.replace("'", '') for k in X['GLUE']}
for line in Path(sys.argv[1]).read_text(encoding='utf-8').splitlines():
    if '=' not in line: continue
    k, v = (x.strip() for x in line.split('=', 1)); k = k.replace('’', "'").replace("'", '').lower()
    if k and v and k not in have: X['GLUE'][k] = v; have.add(k); n += 1
p.write_bytes(json.dumps(X, ensure_ascii=False, indent=0).encode('utf-8')); print(n, 'added')
