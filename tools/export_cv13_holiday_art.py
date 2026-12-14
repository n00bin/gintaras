"""Make private WebP candidates and a review contact sheet for cv13 art."""
import hashlib,json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1];O=R/'output/cv13-holiday-art-candidates-3.190'
manifest=json.loads((O/'manifest.json').read_text(encoding='utf8'));exports=O/'exports';exports.mkdir(exist_ok=True)
for item in manifest['assets']:
 src=R/item['master'];dst=exports/(item['id']+'.webp')
 with Image.open(src) as im:
  assert im.size==(512,512);im.convert('RGBA').save(dst,'WEBP',quality=90,method=6)
 item['export']=dst.relative_to(R).as_posix();item['export_sha256']=hashlib.sha256(dst.read_bytes()).hexdigest();item['bytes']=dst.stat().st_size
manifest['status']='PRIVATE_ART_CANDIDATES_PENDING_REVIEW'
target=O/'candidate-manifest.json';target.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
integrity={'candidate_manifest':{'path':target.relative_to(R).as_posix(),'sha256':hashlib.sha256(target.read_bytes()).hexdigest()},'assets':{item['id']:item['export_sha256'] for item in manifest['assets']}}
(O/'integrity.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
im=Image.new('RGB',(800,((len(manifest['assets'])+3)//4)*220),'#f2eadc');draw=ImageDraw.Draw(im);font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',13)
for i,item in enumerate(manifest['assets']):
 asset=Image.open(R/item['export']).convert('RGBA');asset.thumbnail((170,175));x=(i%4)*200+15;y=(i//4)*220+4;im.paste(asset,(x,y),asset);draw.text((x,y+178),item['asset_key'],font=font,fill='#14264e')
im.save(O/'contact.png');print(json.dumps({'candidates':len(manifest['assets']),'manifest':str(target.relative_to(R)),'contact':str((O/'contact.png').relative_to(R))}))
