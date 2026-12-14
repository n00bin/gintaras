"""Export market previews privately for visual review; never bind unapproved art."""
import hashlib,json
from PIL import Image,ImageDraw,ImageFont
from build_market_writing_cues import ROOT,OUT
manifest=json.loads((OUT/'candidates.json').read_text(encoding='utf8'));folder=OUT/'exports';folder.mkdir(parents=True,exist_ok=True)
for row in manifest['assets']:
    with Image.open(ROOT/row['master']) as im:
        assert im.size==(512,512) and im.mode=='RGBA' and im.getchannel('A').getextrema()==(0,255)
        dest=folder/(row['id']+'.webp');im.save(dest,'WEBP',quality=90,method=6)
    row.update(export=dest.relative_to(ROOT).as_posix(),export_sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),bytes=dest.stat().st_size)
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',14)
for theme,bg,fg in [('light','#fff8ee','#14264e'),('dark','#14264e','#fff8ee')]:
    sheet=Image.new('RGB',(800,540),bg);draw=ImageDraw.Draw(sheet)
    for i,row in enumerate(manifest['assets']):
        x=i%2*400;y=i//2*270;draw.text((x+10,y+8),row['id'].replace('lt-market-',''),font=font,fill=fg)
        with Image.open(ROOT/row['export']) as im:
            for size,dx in [(190,10),(112,214),(56,336)]:
                small=im.copy();small.thumbnail((size,size),Image.Resampling.LANCZOS);sheet.paste(small,(x+dx,y+40),small)
    sheet.save(OUT/('gallery-'+theme+'.png'))
(OUT/'exports.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print('Four private WebP exports and light/dark review sheets; approval pending.')
