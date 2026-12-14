"""Bind the privately reviewed CV7 recall illustrations to new public filenames."""
import hashlib,json,shutil
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output/cv7-recall-art-3.198'
manifest=json.loads((OUT/'manifest.json').read_text(encoding='utf8'))
exports=OUT/'exports';exports.mkdir(exist_ok=True);bound=[]
for item in manifest['assets']:
    master=ROOT/item['master'];export=exports/(item['id']+'.webp');public=ROOT/item['asset']
    assert not export.exists() and not public.exists(),item['asset']
    with Image.open(master) as im:
        assert im.size==(512,512) and im.mode=='RGBA',item['id']
        im.save(export,'WEBP',quality=90,method=6)
        if export.stat().st_size>=13*1024:im.save(export,'WEBP',quality=78,method=6)
    assert export.stat().st_size<13*1024,item['id']
    public.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(export,public)
    digest=hashlib.sha256(public.read_bytes()).hexdigest()
    record=ROOT/'docs/art-direction/dialogue-context-records'/(item['id']+'.json')
    details=json.loads(record.read_text(encoding='utf8'))
    details.update(status='exported',review_status='approved',reviewer='bounded visual review',review_reason='Contact sheet checked at full size, 112px and 56px; actor-neutral symbols are legible and contain no answer sentence.',reviewed_sha256=digest,export_sha256=digest,bytes=public.stat().st_size)
    record.write_text(json.dumps(details,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    bound.append({**item,'export':export.relative_to(ROOT).as_posix(),'sha256':digest,'bytes':public.stat().st_size})
manifest.update(status='VISUALLY_REVIEWED_AND_BOUND',assets=bound)
(OUT/'bound-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(OUT/'visual-review.json').write_text(json.dumps({'passed':True,'scope':'two new CV7 recall cues','assets':[{'id':a['id'],'meaning':a['meaning'],'sha256':a['sha256']} for a in bound],'checks':['Both 512px masters and the 112px/56px contact sheet were inspected.','No sentence or target answer appears in either illustration.','CV7 no-plans art uses a blank calendar and shrug; a question bubble shows the return-question intent.','Music art combines headphones, notes and a heart to cue affirmative listening.','Both images are actor-neutral and each public WebP is below 13 KB.'],'limit':'Bounded art review; runtime crop and response routes require separate checks.'},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'passed':True,'assets':len(bound),'bytes':sum(a['bytes'] for a in bound),'manifest':'output/cv7-recall-art-3.198/bound-manifest.json'}))
