"""Copy a built-in river-story output into the repo with its exact prompt record."""
import argparse,json,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('name',choices=['arrival','chat','invitation','clarify','walk','river','goodbye']);p.add_argument('source',type=Path);args=p.parse_args()
record=ROOT/'docs/art-direction/river-records'/('lt-river-'+args.name+'-v1.json');d=json.loads(record.read_text(encoding='utf8'));assert d['status']=='queued','Refuse to replace an existing export'
d['source']=str(args.source)
if args.name!='arrival':d['references']=['pics/art-v2/portrait-ruta.webp','docs/art-direction/masters/lt-river-arrival-v1.png']
record.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8');subprocess.run([sys.executable,str(ROOT/'tools/export_course_art.py'),str(record)],cwd=ROOT,check=True)
