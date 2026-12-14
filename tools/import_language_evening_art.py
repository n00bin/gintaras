"""Preserve built-in generation and export a sibling web asset; approval stays pending."""
import argparse,hashlib,json,shutil
from pathlib import Path
from PIL import Image
r=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('name',choices=['arrival','chat','drinks','cups','reading','goodbye']);p.add_argument('source');a=p.parse_args()
record_path=r/('docs/art-direction/language-evening-records/lt-language-evening-'+a.name+'-v1.json');d=json.loads(record_path.read_text(encoding='utf8'))
source=Path(a.source).resolve();master=r/d['master'];asset=r/d['asset']
assert source.is_file() and source.suffix.lower()=='.png'
assert not master.exists() and not asset.exists(),'Keep prior export; use a new version for changes.'
master.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,master)
with Image.open(master) as image:
    assert image.mode=='RGBA' and image.getchannel('A').getextrema()==(0,255),'Expected actual transparent master'
    exported=image.copy();exported.thumbnail((512,512),Image.Resampling.LANCZOS);exported.save(asset,'WEBP',quality=90,method=6)
d.update(status='exported',review_status='pending',generation_prompt=d['prompt'],generated_source=str(source),master_sha256=hashlib.sha256(master.read_bytes()).hexdigest(),export_sha256=hashlib.sha256(asset.read_bytes()).hexdigest(),bytes=asset.stat().st_size)
record_path.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'asset':d['asset'],'review_status':'pending','bytes':d['bytes']}))
