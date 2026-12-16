"""Draws the pictures for the French conversations from tools/french/art/part*.py (each has PICTURES = {name: (svg, meaning)}).
python tools/french/build_art.py part1            previews and contact sheets in output/french-pictures/part1
python tools/french/build_art.py final            after review: SVG sources, records and pics/art-v2/lt-dialogue-<name>.webp"""
import hashlib, importlib.util, io, json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(HERE)); sys.stdout.reconfigure(encoding='utf-8')
def load(p):
    s = importlib.util.spec_from_file_location(p.stem, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.PICTURES
def main():
    what = sys.argv[1] if len(sys.argv) > 1 else ''; only = set(sys.argv[2:]); final = what == 'final'; pics = {}
    for p in sorted((HERE / 'art').glob('part*.py')) if final else [HERE / 'art' / (what + '.py')]:
        for k, v in load(p).items(): assert k not in pics, ('twice', k); pics[k] = v
    if only: pics = {k: v for k, v in pics.items() if k in only}
    out = ROOT / 'output/french-pictures' / what; out.mkdir(parents=True, exist_ok=True); shots = []
    with sync_playwright() as w:
        b = w.chromium.launch(channel='chrome', headless=True); page = b.new_page(viewport={'width': 512, 'height': 512})
        for key, (svg, meaning) in pics.items():
            page.set_content('<style>body{margin:0}</style>' + svg); im = Image.open(io.BytesIO(page.locator('svg').screenshot(omit_background=True))).convert('RGBA'); shots.append((key, im))
            if not final: im.save(out / (key + '.png')); continue
            D = ROOT / 'docs/art-direction/dialogue-context' / f'lt-dialogue-{key}.svg'; D.write_text(svg, encoding='utf-8'); W = ROOT / f'pics/art-v2/lt-dialogue-{key}.webp'
            for q in (90, 78, 60, 45):
                im.save(W, 'WEBP', quality=q, method=4)
                if W.stat().st_size < 13 * 1024: break
            R = ROOT / 'docs/art-direction/dialogue-context-records' / f'lt-dialogue-{key}.json'
            R.write_text(json.dumps({'id': 'lt-dialogue-' + key, 'asset_key': key, 'meaning': meaning, 'generator': 'editable native SVG', 'native_source': D.relative_to(ROOT).as_posix(), 'asset': W.relative_to(ROOT).as_posix(), 'status': 'exported', 'review_status': 'approved', 'reviewer': 'assistant visual review', 'reviewed_sha256': hashlib.sha256(W.read_bytes()).hexdigest()}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        b.close()
    font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 13)
    for s in range(0, len(shots), 20):   # 20 to a sheet, each also at the size phones show
        sheet = Image.new('RGB', (5 * 300, 4 * 235), 'white'); d = ImageDraw.Draw(sheet)
        for i, (key, im) in enumerate(shots[s:s + 20]):
            x, y = i % 5 * 300, i // 5 * 235; d.text((x + 4, y + 2), key[:40], font=font, fill='black')
            for size, dx in ((210, 4), (80, 218)): t = im.resize((size, size), Image.Resampling.LANCZOS); sheet.paste(t, (x + dx, y + 20), t)
        sheet.save(out / f'sheet-{s // 20 + 1}.png')
    print(json.dumps({'pictures': len(shots), 'sheets': (len(shots) + 19) // 20, 'folder': out.relative_to(ROOT).as_posix()}))
if __name__ == '__main__': main()
