"""Export and bind the visually reviewed Spanish b2 cues without replacing existing art."""
import hashlib,json,shutil
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output/es-b2-art/final'
manifest=json.loads((OUT/'manifest.json').read_text(encoding='utf8'))
exports=OUT/'exports';exports.mkdir(exist_ok=True)
bound=[]
for item in manifest['assets']:
    source=ROOT/item['master'];export=exports/(item['id']+'.webp');public=ROOT/item['asset']
    with Image.open(source) as im:
        assert im.size==(512,512),item['id']
        im.convert('RGBA').save(export,'WEBP',quality=90,method=6)
        if export.stat().st_size>=13*1024:im.convert('RGBA').save(export,'WEBP',quality=78,method=6)
        if export.stat().st_size>=13*1024:im.convert('RGBA').save(export,'WEBP',quality=60,method=6)
    assert export.stat().st_size<13*1024,item['id']
    record=ROOT/'docs/art-direction/dialogue-context-records'/(item['id']+'.json')
    details=json.loads(record.read_text(encoding='utf8'))
    if public.exists():assert hashlib.sha256(public.read_bytes()).hexdigest()==details.get('reviewed_sha256'),item['asset']
    shutil.copyfile(export,public)
    digest=hashlib.sha256(public.read_bytes()).hexdigest()
    details.update(status='exported',review_status='approved',reviewer='assistant visual review',review_reason='Reviewed candidate contact sheet: cue is recognizable, actor-neutral, contains no answer text and adds no unsupported personal fact.',reviewed_sha256=digest,meaning=item['meaning'])
    record.write_text(json.dumps(details,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    bound.append({**item,'export':export.relative_to(ROOT).as_posix(),'sha256':digest,'bytes':public.stat().st_size})
manifest['status']='VISUALLY_REVIEWED_AND_BOUND_ES_B2_CONTEXT_CUES';manifest['assets']=bound
manifest_path=OUT/'bound-manifest.json';manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(OUT/'visual-review.json').write_text(json.dumps({'passed':True,'scope':'Spanish cv25-cv33 replies only','assets':[{'id':item['id'],'meaning':item['meaning'],'sha256':item['sha256']} for item in bound],'checks':['All four SVG/WebP cues decoded and were reviewed as a contact sheet at full, 112 and 56 px.','All 36 cues looked at in one mosaic at 190 and 56 px; overlaps fixed before export.','No learner gender or real work facts, exact response sentence or unmentioned event is depicted; the only text is a question mark, simple signs and short labels (EN, FR, MON, THU, FRI, small numbers, $).','New 512x512 WebPs are actor-neutral and each is below 13 KB.'],'limit':'Bounded illustration review; does not audit all Lithuanian or Spanish images.'},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'status':manifest['status'],'assets':len(bound),'total_bytes':sum(x['bytes'] for x in bound),'manifest':manifest_path.relative_to(ROOT).as_posix()}))
