"""Private review exports for the next conversation batch; no public artwork copied."""
import hashlib,json,math
from PIL import Image,ImageDraw,ImageFont
from build_number_time_routine_cues import ROOT,OUT
d=json.loads((OUT/'candidates.json').read_text(encoding='utf8'));folder=OUT/'exports';folder.mkdir(parents=True,exist_ok=True)
prior={a['id']:a for a in json.loads((OUT/'exports.json').read_text(encoding='utf8'))['assets']} if (OUT/'exports.json').exists() else {}
for a in d['assets']:
    dest=folder/(a['id']+'.webp')
    old=prior.get(a['id']);unchanged=old and dest.exists() and hashlib.sha256((ROOT/a['master']).read_bytes()).hexdigest()==old['master_sha256'] and hashlib.sha256(dest.read_bytes()).hexdigest()==old['export_sha256']
    if not unchanged:
        with Image.open(ROOT/a['master']) as im:
            assert im.size==(512,512) and im.mode=='RGBA' and im.getchannel('A').getextrema()==(0,255);im.save(dest,'WEBP',quality=90,method=6)
    a.update(export=dest.relative_to(ROOT).as_posix(),export_sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),native_source_sha256=hashlib.sha256((ROOT/a['native_source']).read_bytes()).hexdigest(),master_sha256=hashlib.sha256((ROOT/a['master']).read_bytes()).hexdigest(),bytes=dest.stat().st_size)
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',13)
for theme,bg,fg in [('light','#fff8ee','#14264e'),('dark','#14264e','#fff8ee')]:
    sheet=Image.new('RGB',(1200,math.ceil(len(d['assets'])/3)*260),bg);draw=ImageDraw.Draw(sheet)
    for i,a in enumerate(d['assets']):
        x=i%3*400;y=i//3*260;draw.text((x+8,y+8),a['id'].replace('lt-context-',''),font=font,fill=fg)
        with Image.open(ROOT/a['export']) as im:
            for size,dx in [(190,8),(112,214),(56,336)]:
                small=im.copy();small.thumbnail((size,size),Image.Resampling.LANCZOS);sheet.paste(small,(x+dx,y+38),small)
    sheet.save(OUT/('gallery-'+theme+'.png'))
(OUT/'exports.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print('Exported 15 private review candidates with light/dark size sheets; approval pending.')
