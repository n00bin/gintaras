"""Rasterize versioned SVG preview masters as private art-review candidates."""
import hashlib,json
from pathlib import Path
from PIL import Image

R=Path(__file__).resolve().parents[1]
O=R/'output/home-weekend-art-review-v6';src=json.loads((O/'manifest.json').read_text(encoding='utf8'))
out=O/'exports';out.mkdir(parents=True,exist_ok=True);rows=[]
for item in src['assets']:
    master=R/item['master'];dest=out/(item['id']+'.webp');assert not dest.exists()
    with Image.open(master) as image:
        assert image.size==(512,512) and image.mode=='RGBA'
        image.save(dest,'WEBP',quality=90,method=6)
    row={**item,'export':dest.relative_to(R).as_posix(),'export_sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'bytes':dest.stat().st_size,'master_sha256':hashlib.sha256(master.read_bytes()).hexdigest(),'source_sha256':hashlib.sha256((R/item['native_source']).read_bytes()).hexdigest()}
    rows.append(row)
candidate=O/'candidate-manifest.json';assert not candidate.exists()
candidate.write_text(json.dumps({'status':'PRIVATE_ART_REVIEW_CANDIDATES','approval':'pending','count':len(rows),'assets':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'candidates':len(rows),'status':'PRIVATE_ART_REVIEW_CANDIDATES','manifest':str(candidate.relative_to(R))}))
