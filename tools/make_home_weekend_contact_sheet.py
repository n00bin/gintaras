from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont

root=Path(__file__).resolve().parents[1]
manifest=json.loads((root/'output/home-weekend-art-review-v6/candidate-manifest.json').read_text(encoding='utf8'))
files=[root/row['export'] for row in manifest['assets']]
im=Image.new('RGB',(800,((len(files)+3)//4)*220),'#f2eadc')
draw=ImageDraw.Draw(im);font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',13)
for i,path in enumerate(files):
    asset=Image.open(path).convert('RGBA');asset.thumbnail((170,175))
    x=(i%4)*200+15;y=(i//4)*220+4
    im.paste(asset,(x,y),asset)
    draw.text((x,y+178),manifest['assets'][i]['id'].removeprefix('lt-dialogue-'),font=font,fill='#14264e')
out=root/'output/home-weekend-art-review-v6/contact.png';out.parent.mkdir(parents=True,exist_ok=True);im.save(out)
print(out)
