"""Preview the exact cropped illustration panels used in visual choices."""
import json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont

R=Path(__file__).resolve().parents[1];O=R/'output/home-weekend-art-review-v6'
manifest=json.loads((O/'candidate-manifest.json').read_text(encoding='utf8'));by={x['id']:R/x['export'] for x in manifest['assets']}
entries=[
 ('tired-happy-choice-v6','Tired · 112×112', (70,205,125,125)),('tired-happy-choice-v6','Happy · 112×112',(315,205,125,125)),
 ('hobby-options-v6','Read · 112×112',(20,215,150,120)),('hobby-options-v6','Travel · 112×112',(180,205,145,130)),('hobby-options-v6','Cook · 112×112',(338,220,142,130)),
 ('time-offer-v6','Seven · 112×112',(90,190,165,170)),('time-offer-v6','Eight · 112×112',(282,190,165,170)),
]
im=Image.new('RGB',(700,360),'#f2eadc');draw=ImageDraw.Draw(im);font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',14)
for i,(name,label,(x,y,w,h)) in enumerate(entries):
 with Image.open(by['lt-dialogue-'+name]) as src:
  crop=src.crop((x,y,x+w,y+h)).convert('RGBA').resize((150,150),Image.Resampling.LANCZOS)
 cx=(i%4)*175+12;cy=(i//4)*180+2
 im.paste(crop,(cx,cy),crop);draw.text((cx,cy+150),label,font=font,fill='#14264e')
out=O/'choice-crops.png';im.save(out);print(out)
