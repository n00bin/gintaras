"""Check every bilingual-audit image file is readable and hash-bind an integrity report."""
import hashlib,json
from collections import Counter,defaultdict
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parents[1];O=R/'output/bilingual-image-audit-3.193'
inventory_path=O/'inventory.json';data=json.loads(inventory_path.read_text(encoding='utf8'))
seen=set();bad=[];sizes=Counter();formats=Counter();alpha=Counter();hashes=defaultdict(list);languages=Counter();uses=Counter()
for asset in data['assets']:
 path=asset['file']
 if path in seen:continue
 seen.add(path);file=R/path
 if not file.is_file():bad.append({'file':path,'error':'missing'});continue
 digest=hashlib.sha256(file.read_bytes()).hexdigest()
 try:
  with Image.open(file) as im:
   im.load();sizes[f'{im.width}x{im.height}']+=1;formats[im.format]+=1;alpha['has_alpha' if 'A' in im.getbands() else 'opaque_only']+=1
 except Exception as exc:
  bad.append({'file':path,'error':str(exc)});continue
 hashes[digest].append(path)
 for use in asset['uses']:
  if use.get('lang') in ('lt','es'):languages[use['lang']]+=1;uses[(use['lang'],use['type'])]+=1
duplicates=[rows for rows in hashes.values() if len(rows)>1]
report={'status':'PASS_FILE_INTEGRITY_NOT_VISUAL_APPROVAL' if not bad else 'FAIL_FILE_INTEGRITY','inventory':'output/bilingual-image-audit-3.193/inventory.json','inventory_sha256':hashlib.sha256(inventory_path.read_bytes()).hexdigest(),'unique_assets':len(seen),'readable_assets':len(seen)-len(bad),'bad_assets':bad,'formats':dict(formats),'dimensions':dict(sizes),'alpha':dict(alpha),'language_uses':dict(languages),'use_types':{f'{k[0]}:{k[1]}':v for k,v in uses.items()},'duplicate_content_groups':duplicates,'limitations':['This verifies file readability, dimensions and inventory references. It does not approve image meaning, visual quality, gender fit or learning effectiveness.']}
(O/'integrity.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'status':report['status'],'assets':len(seen),'bad_assets':len(bad),'formats':report['formats'],'dimensions':report['dimensions'],'duplicate_groups':len(duplicates)}))
if bad:raise SystemExit(1)
