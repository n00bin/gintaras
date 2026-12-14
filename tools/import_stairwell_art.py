"""Preserve built-in output and exact request in the project before integration."""
import argparse,json,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('name',choices=['arrival','chat','spill','sorry','thanks','goodnight']);p.add_argument('source',type=Path);args=p.parse_args()
record=ROOT/'docs/art-direction/stairwell-records'/('lt-stairs-'+args.name+'-v1.json')
data=json.loads(record.read_text(encoding='utf8'));data['source']=str(args.source)
if args.name!='arrival':data['references']=['pics/art-v2/portrait-danute.webp','docs/art-direction/masters/lt-stairs-arrival-v1.png']
record.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
subprocess.run([sys.executable,str(ROOT/'tools/export_course_art.py'),str(record)],check=True,cwd=ROOT)
