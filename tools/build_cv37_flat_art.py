"""Build profile-neutral native SVG cue candidates for the cv37 flat-rental conversation (PATH picture-led replies).

python tools/build_cv31_klaipeda_art.py preview   -> renders PNGs and a contact sheet into output/cv37-flat-art-3.208/preview
python tools/build_cv31_klaipeda_art.py final     -> writes the editable SVG sources, PNG masters and records into
                                                     docs/art-direction (refuses to overwrite) and a manifest for binding
No public asset is written here; tools/bind_cv37_flat_art.py exports reviewed masters to pics/art-v2.
"""
import hashlib, json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_home_weekend_context_cues import N, T, A, C, P, path, rect, circle, group, person, case, mark, wrap, calendar

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output/cv37-flat-art-3.208'
SVG = ROOT / 'docs/art-direction/dialogue-context'
RECORDS = ROOT / 'docs/art-direction/dialogue-context-records'


def waves(x, y, s=1, n=3):
    rows = ''.join(path(f'M0 {k*34}q27-26 54 0t54 0t54 0t54 0', T, 10) for k in range(n))
    return group(rows, x, y, s)


def bubble(x, y, w, h):
    return path(f'M{x+26} {y}h{w-52}q26 0 26 26v{h-52}q0 26-26 26H{x+70}l-34 34v-34h-10q-26 0-26-26V{y+26}q0-26 26-26z', N, 8, P)


def qmark(x, y, size=64, color=A):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial" font-size="{size}" font-weight="700" fill="{color}" stroke="{N}" stroke-width="3">?</text>'


def heart(x, y, s=1, color=C):
    return group(path('M0 -22c-34-46-92-12-60 30L0 60 60 8c32-42-26-76-60-30z', N, 7, color), x, y, s)


def bus(x, y, s=1):
    body = rect(0, 0, 250, 132, A, 24) + ''.join(rect(18 + k * 56, 18, 44, 46, P, 8, N, 6) for k in range(4))
    body += path('M0 92h250', N, 6) + circle(56, 136, 22, N, N, 4) + circle(194, 136, 22, N, N, 4) + circle(56, 136, 8, P, N, 3) + circle(194, 136, 8, P, N, 3)
    return group(body, x, y, s)


def clock_face(x, y, s=1):
    b = circle(80, 80, 70, P) + path('M80 80V35M80 80l30 18', N, 10) + circle(80, 80, 7, C, N, 4)
    b += ''.join(f'<circle cx="{80+52*__import__("math").sin(i*__import__("math").pi/6):.1f}" cy="{80-52*__import__("math").cos(i*__import__("math").pi/6):.1f}" r="4" fill="{N}"/>' for i in range(12))
    return group(b, x, y, s)


def tree(x, y, s=1):
    return group(path('M60 0 0 96h34L8 150h104L86 96h34Z', N, 7, T) + rect(48, 150, 24, 40, A, 4, N, 6), x, y, s)


def hand(x, y, s=1):
    fingers = ''.join(rect(8 + k * 22, 0 + (k in (0, 3)) * 12, 18, 66, A, 9, N, 6) for k in range(4))
    palm = rect(4, 50, 92, 78, A, 24, N, 6) + rect(-30, 64, 50, 20, A, 10, N, 6)
    return group(fingers + palm, x, y, s)


def feather(x, y, s=1):
    return group(path('M0 120Q10 30 110 0Q90 90 0 120Z', N, 6, P) + path('M0 120 86 22M30 86l-14-20m40-8-12-24m38-6-8-22', T, 5), x, y, s)


def weight(x, y, s=1):
    return group(path('M26 0h58l26 84H0Z', N, 7, N) + path('M43 0q12-28 24 0', N, 7) + f'<text x="55" y="66" text-anchor="middle" font-family="Arial" font-size="34" font-weight="700" fill="{P}">kg</text>', x, y, s)


def globe(x, y, s=1):
    g = circle(100, 100, 92, T) + path('M8 100h184M100 8q-56 92 0 184m0-184q56 92 0 184M24 52h152M24 148h152', N, 6)
    pin = path('M150 -30c-28 0-44 20-44 42 0 30 44 66 44 66s44-36 44-66c0-22-16-42-44-42z', N, 7, C) + circle(150, 12, 13, P, N, 5)
    return group(g + pin, x, y, s)


def eye_crossed(x, y, s=1):
    return group(path('M8 60Q90-20 172 60 90 140 8 60Z', N, 8, P) + circle(90, 60, 26, T, N, 6) + path('M22 120 158 0', C, 12), x, y, s)


def hourglass(x, y, s=1):
    return group(path('M0 0h96M0 150h96M10 0q0 50 38 75Q10 100 10 150m76-150q0 50-38 75 38 25 38 75', N, 8, P) + path('M30 132h36l-18-22z', A, 4, A), x, y, s)


def snowflake(x, y, s=1):
    return group(path('M60 0v120M8 30l104 60M8 90l104-60M48 10l12 12 12-12M48 110l12-12 12 12', T, 9), x, y, s)


def tissue(x, y, s=1):
    # a tissue box with a sheet puffing out of the top
    return group(rect(0, 40, 130, 74, T, 10) + path('M34 42q-6-40 26-32 14-26 36 0 26-6 4 32', N, 7, P) + path('M20 70h90', P, 6), x, y, s)


def drop(x, y, s=1, color=T):
    return group(path('M20 0C8 22 0 32 0 44a20 20 0 0 0 40 0C40 32 32 22 20 0Z', N, 6, color), x, y, s)


def cough(x, y, s=1):
    return group(path('M0 20q22-20 44 0t44 0M10 60q22-20 44 0t44 0M0 100q22-20 44 0t44 0', C, 9), x, y, s)


def head(x, y, s=1):
    return group(circle(80, 80, 72, A) + circle(56, 70, 7, N, N, 2) + circle(104, 70, 7, N, N, 2) + path('M56 116q24-14 48 0', N, 7), x, y, s)


def swirl(x, y, s=1):
    return group(path('M60 60m-8 0a8 8 0 1 1 16 0a16 16 0 1 1-32 0a24 24 0 1 1 48 0a32 32 0 1 1-64 0', T, 8), x, y, s)


def side_person(x, y, s=1):
    body = circle(60, 34, 26, A) + path('M30 70q30-14 60 0l14 110H16Z', N, 8, T) + path('M86 92l40 40', N, 12)
    return group(body, x, y, s)


def pain(x, y, s=1):
    return group(path('M40 0l10 26 28-8-16 24 24 16-30 4 4 30-20-22-20 22 4-30-30-4 24-16-16-24 28 8Z', N, 6, C), x, y, s)


def pills(x, y, s=1):
    b = rect(20, 40, 110, 150, P, 14) + rect(10, 6, 130, 42, C, 10) + rect(36, 90, 78, 52, T, 6, N, 5) + path('M75 100v32M59 116h32', P, 8)
    b += group(rect(0, 0, 70, 30, A, 15, N, 6) + path('M35 0v30', N, 5), 150, 150, 1) + circle(250, 168, 18, P, N, 6)
    return group(b, x, y, s)


def footsteps(x, y, s=1):
    f = lambda a, b: f'<ellipse cx="{a}" cy="{b}" rx="13" ry="20" fill="{N}"/>'
    return group(f(0, 60) + f(34, 30) + f(70, 64) + f(104, 34), x, y, s)


def smile(x, y, s=1):
    return group(circle(80, 80, 72, A) + circle(56, 66, 7, N, N, 2) + circle(104, 66, 7, N, N, 2) + path('M48 96q32 34 64 0', N, 8), x, y, s)


def thief(x, y, s=1):
    b = circle(70, 34, 26, N) + rect(50, 26, 40, 12, P, 6, N, 3) + path('M40 70l60 0 20 70-40 10 10 60M80 150l-50 56', N, 14) + path('M100 84l50 30', N, 12)
    b += rect(140, 104, 64, 54, C, 10) + path('M152 104q20-28 40 0', N, 7)
    return group(b, x, y, s)


def calendar_back(x, y, s=1):
    b = rect(7, 20, 146, 130, P, 10) + path('M7 54h146M42 8v26m75-26v26', N, 8) + rect(92, 80, 26, 24, T, 3, N, 4) + rect(42, 80, 26, 24, A, 3, N, 4)
    b += path('M100 128H52m14-14-14 14 14 14', C, 7)
    return group(b, x, y, s)


def town(x, y, s=1):
    return group(path('M0 150V60h50v90M50 150V20h60v130M110 150V80h50v70M0 150h170', N, 8, P) + path('M14 80h20m-20 26h20m30-62h30m-30 30h30m-30 30h30m40-6h20m-20 26h20', T, 6), x, y, s)


def passport(x, y, s=1):
    return group(rect(0, 0, 120, 160, N, 12) + circle(60, 66, 26, 'none', A, 6) + path('M34 66h52M60 40q-14 26 0 52q14-26 0-52', A, 4) + path('M30 124h60', A, 6), x, y, s)


def money(x, y, s=1):
    note = lambda dx, dy: rect(dx, dy, 150, 80, T, 8) + circle(dx + 75, dy + 40, 20, P, N, 5)
    return group(note(0, 0) + note(18, 22) + note(36, 44), x, y, s)


def doctor_bag(x, y, s=1):
    return group(rect(0, 30, 150, 110, T, 14) + path('M48 30V10h54v20', N, 8) + path('M75 60v52M49 86h52', P, 16), x, y, s)


def embassy(x, y, s=1):
    b = path('M0 70 130 10l130 60Z', N, 8, A) + rect(10, 70, 240, 20, P, 4) + ''.join(rect(28 + k * 54, 92, 26, 110, P, 4, N, 6) for k in range(4)) + rect(0, 202, 260, 22, P, 4)
    b += path('M130 10V-60', N, 7) + rect(132, -60, 64, 40, T, 4, N, 5)
    return group(b, x, y, s)


def lt_book(x, y, s=1):
    b = path('M8 25Q45 8 80 28v125Q45 105 8 123ZM80 28q35-20 72-3v98q-37-18-72 5Z', N, 8, P)
    b += rect(92, 46, 46, 18, A, 2, N, 3) + rect(92, 64, 46, 18, '#2e8b57', 2, N, 3) + rect(92, 82, 46, 18, C, 2, N, 3)
    b += path('M22 56q22-8 40 0m-40 22q22-8 40 0m-40 22q22-8 40 0', N, 5)
    return group(b, x, y, s)


def surprised(x, y, s=1):
    return group(circle(80, 80, 72, A) + circle(56, 62, 8, N, N, 2) + circle(104, 62, 8, N, N, 2) + '<ellipse cx="80" cy="110" rx="14" ry="18" fill="#25345d" stroke="#14264e" stroke-width="5"/>', x, y, s)


def phone(x, y, s=1):
    return group(rect(0, 0, 110, 190, N, 18) + rect(12, 22, 86, 130, P, 6, N, 3) + circle(55, 170, 9, P, N, 3) + ''.join(rect(22 + (k % 3) * 24, 40 + (k // 3) * 26, 18, 18, T, 4, N, 3) for k in range(9)), x, y, s)


def bulb(x, y, s=1):
    return group(circle(60, 60, 50, A) + path('M38 104v26h44v-26M42 144h36', N, 8) + path('M60 -18v-14M8 10-4 0m116 10 12-10', T, 7), x, y, s)


def chat_pair(x, y, s=1):
    return group(path('M0 0h150v90H60l-30 28V90H0Z', N, 7, P) + path('M110 70h150v90h-20v28l-30-28H110Z', N, 7, T) + heart(75, 44, .45) + path('M140 112h90m-90 24h60', P, 6), x, y, s)


def moon(x, y, s=1):
    return group(path('M60 0a60 60 0 1 0 50 90A48 48 0 1 1 60 0Z', N, 7, A), x, y, s)


def lt_flag(x, y, s=1):
    return group(rect(0, 0, 120, 26, A, 2, N, 4) + rect(0, 26, 120, 26, '#2e8b57', 2, N, 4) + rect(0, 52, 120, 26, C, 2, N, 4) + path('M0 0v150', N, 8), x, y, s)


def desk_bell(x, y, s=1):
    return group(rect(0, 80, 260, 110, T, 10) + path('M0 80h260', N, 10) + path('M150 66a40 40 0 0 1 80 0Z', N, 7, A) + path('M140 70h100M190 26v-10', N, 7), x, y, s)


def lang_bubble(x, y, w, h, label, s=1):
    return group(path(f'M0 0h{w}v{h}H40l-24 24V{h}H0Z', N, 7, P) + f'<text x="{w/2}" y="{h/2+16}" text-anchor="middle" font-family="Arial" font-size="44" font-weight="700" fill="{N}">{label}</text>', x, y, s)


def sun(x, y, s=1):
    return group(circle(50, 50, 30, A) + path('M50 0v-14M50 100v14M0 50h-14M100 50h14M15 15 5 5m80 80 10 10M85 15l10-10M15 85 5 95', A, 7), x, y, s)


def flat_block(x, y, s=1):
    b = rect(0, 0, 160, 230, P, 8) + ''.join(rect(18 + (k % 3) * 46, 20 + (k // 3) * 46, 30, 30, T, 3, N, 4) for k in range(12)) + rect(58, 196, 44, 34, A, 4, N, 6)
    return group(b, x, y, s)


def key(x, y, s=1):
    return group(circle(30, 30, 26, A) + circle(30, 30, 9, P, N, 4) + path('M56 30h90m-30 0v22m24-22v16', N, 10), x, y, s)


def dog(x, y, s=1):
    b = path('M40 60h120q20 0 20 20v40H40Z', N, 7, A) + path('M60 120v40m100-40v40M40 120v40m130-40v40', N, 10)
    b += circle(176, 50, 30, A) + path('M190 30l10-30 10 34', N, 6, A) + circle(184, 46, 4, N, N, 2) + path('M40 70q-30-20-20-50', N, 8)
    return group(b, x, y, s)


def banknote(x, y, s=1):
    return group(rect(0, 0, 150, 80, T, 8) + circle(75, 40, 20, P, N, 5), x, y, s)


def sunset(x, y, s=1):
    return group(path('M0 80a60 60 0 0 1 120 0Z', N, 7, A) + path('M-20 80h160', N, 8) + path('M60 0v-14M10 30 0 20m110 10 10-10', A, 6), x, y, s)


def assets():
    calling = phone(50, 150, .95) + flat_block(210, 150, 1.0) + key(260, 70, .8) + circle(440, 360, 36, P, N, 7) + qmark(440, 382, 60)
    rent = flat_block(60, 140, 1.0) + banknote(260, 200, 1.1) + group(calendar(), 270, 320, .6) + circle(440, 110, 36, P, N, 7) + qmark(440, 132, 60)
    dog_ok = flat_block(290, 150, .95) + dog(40, 230, 1.15) + circle(440, 100, 36, P, N, 7) + qmark(440, 122, 60)
    office = rect(0, 0, 90, 150, P, 6) + ''.join(rect(12 + (k % 2) * 40, 14 + (k // 2) * 34, 26, 22, A, 3, N, 4) for k in range(8))
    nextday = calendar_back(60, 170, .9).replace('M100 128H52m14-14-14 14 14 14', 'M52 128h48m-14-14 14 14-14 14')
    come = group(mark(True), 48, 48, .72) + nextday + sunset(250, 110, .8) + group(office, 210, 300, .8) + path('M300 380h50m-18-16 18 16-18 16', N, 9) + flat_block(370, 280, .55) + circle(440, 100, 36, P, N, 7) + qmark(440, 122, 60)
    see_tomorrow = group(thumbs, 60, 70, 1.0) if False else group(path('M30 90h34v86H30ZM64 96l40-62q20-10 22 14l-8 40h52q20 2 16 22l-14 60q-4 14-20 14H64', N, 8, A), 60, 90, 1.0) + calendar_back(270, 120, 1.0).replace('M100 128H52m14-14-14 14 14 14', 'M52 128h48m-14-14 14 14-14 14') + hand(180, 300, .9)
    return {
        'cv37-calling-flat-free-v1': (wrap(calling), 'A phone, a block of flats with a key, and a question mark.'),
        'cv37-rent-price-v1': (wrap(rent), 'A block of flats, a banknote, a calendar month and a question mark.'),
        'cv37-dog-allowed-v1': (wrap(dog_ok), 'A dog beside a block of flats with a question mark.'),
        'cv37-come-tomorrow-v1': (wrap(come), 'A yes mark, a calendar pointing to the next day, an evening sun, an office with an arrow to the flats, and a question mark.'),
        'cv37-great-see-tomorrow-v1': (wrap(see_tomorrow), 'A thumbs-up, a calendar pointing to the next day and a waving hand.'),
    }


def render(mode):
    out = OUT / ('preview' if mode == 'preview' else 'final')
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    with sync_playwright() as w:
        browser = w.chromium.launch(channel='chrome', headless=True)
        page = browser.new_page(viewport={'width': 512, 'height': 512})
        for key, (source, meaning) in assets().items():
            if mode == 'final':
                svg, png, record = SVG / f'lt-dialogue-{key}.svg', SVG / f'lt-dialogue-{key}.png', RECORDS / f'lt-dialogue-{key}.json'
                assert not any(p.exists() for p in (svg, png, record)), key
                svg.write_text(source, encoding='utf8')
            else:
                png = out / f'{key}.png'
            page.set_content('<style>body{margin:0}</style>' + source)
            page.locator('svg').screenshot(path=str(png), omit_background=True)
            row = {'id': 'lt-dialogue-' + key, 'asset_key': key, 'meaning': meaning, 'master': png.relative_to(ROOT).as_posix()}
            if mode == 'final':
                row.update({'generator': 'editable native SVG', 'native_source': svg.relative_to(ROOT).as_posix(), 'status': 'PRIVATE_ART_CANDIDATE',
                            'review_status': 'pending', 'asset': 'pics/art-v2/lt-dialogue-' + key + '.webp',
                            'roles': 'Actor-neutral; no learner gender, housing, pets, money or personal plans are depicted.'})
                record.write_text(json.dumps(row, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
                row['native_sha256'] = hashlib.sha256(svg.read_bytes()).hexdigest()
            rows.append(row)
        browser.close()
    # contact sheet at full (240), 112 and 56 px
    font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 14)
    sheet = Image.new('RGB', (3 * 440, 3 * 290), '#ffffff'); d = ImageDraw.Draw(sheet)
    for i, row in enumerate(rows):
        x, y = (i % 3) * 440, (i // 3) * 290
        d.text((x + 6, y + 4), row['asset_key'], font=font, fill=N)
        with Image.open(ROOT / row['master']) as im:
            im = im.convert('RGBA')
            for size, dx in [(240, 6), (112, 260), (56, 380)]:
                t = im.resize((size, size), Image.Resampling.LANCZOS); sheet.paste(t, (x + dx, y + 30), t)
    sheet.save(out / 'contact-sheet.png')
    (out / 'manifest.json').write_text(json.dumps({'status': 'PRIVATE_CV37_CANDIDATES_PENDING_VISUAL_REVIEW', 'assets': rows}, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    print(json.dumps({'mode': mode, 'candidates': len(rows), 'sheet': (out / 'contact-sheet.png').relative_to(ROOT).as_posix()}))


if __name__ == '__main__':
    render(sys.argv[1] if len(sys.argv) > 1 else 'preview')
