"""Build profile-neutral native SVG cue candidates for the cv32 doctor conversation (PATH picture-led replies).

python tools/build_cv31_klaipeda_art.py preview   -> renders PNGs and a contact sheet into output/cv32-doctor-art-3.205/preview
python tools/build_cv31_klaipeda_art.py final     -> writes the editable SVG sources, PNG masters and records into
                                                     docs/art-direction (refuses to overwrite) and a manifest for binding
No public asset is written here; tools/bind_cv32_doctor_art.py exports reviewed masters to pics/art-v2.
"""
import hashlib, json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_home_weekend_context_cues import N, T, A, C, P, path, rect, circle, group, person, case, mark, wrap

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output/cv32-doctor-art-3.205'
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


def assets():
    cold = group(person(0, 0), 52, 196, 1.85) + drop(176, 262, .7) + tissue(210, 330, .9) + snowflake(330, 70, 1.0) + path('M330 230q50-24 100 0M310 274q60-28 120 0', T, 8)
    cough_runny = group(mark(True), 40, 40, .72) + group(person(0, 0), 52, 196, 1.85) + cough(204, 196, .95) + drop(176, 262, .7) + tissue(330, 330, .95)
    spinning = group(mark(True), 40, 40, .72) + head(150, 220, 1.3) + swirl(150, 70, 1.25) + swirl(290, 60, 1.25) + path('M120 250l-30-10M392 250l30-10', T, 7)
    back = group(mark(False), 40, 40, .72) + side_person(170, 150, 1.6) + pain(126, 290, .95)
    medicine = pills(70, 120, 1.15) + circle(430, 100, 36, P, N, 7) + qmark(430, 122, 60)
    sea_ok = group(person(0, 0), 52, 230, 1.5) + path('M196 330h92m-26-24 26 24-26 24', N, 11) + waves(310, 300, .85, 3) + bubble(290, 60, 170, 130) + qmark(375, 152, 76)
    thanks = group(mark(True), 52, 60, 1.0) + heart(330, 250, 1.35) + heart(420, 120, .6)
    better = smile(80, 150, 1.4) + path('M352 380V170m-40 44 40-44 40 44', T, 16) + heart(410, 390, .55)
    # (3.206) v2 after the 3.205 review: cough as white puffs (red waves read as heat, and "hot" is a wrong option here);
    # the back-pain mark moved up onto the upper back (it sat at the hip)
    puffs = path('M214 236l34-10M214 262l40 0M214 288l34 10', N, 7) + circle(282, 218, 20, P, N, 6) + circle(300, 262, 26, P, N, 6) + circle(282, 306, 20, P, N, 6)
    cough_runny2 = group(mark(True), 40, 40, .72) + group(person(0, 0), 52, 196, 1.85) + puffs + drop(176, 262, .7) + tissue(330, 330, .95)
    back2 = group(mark(False), 40, 40, .72) + side_person(170, 150, 1.6) + pain(166, 258, .95)
    return {
        'cv32-cough-runny-v2': (wrap(cough_runny2), 'A yes mark, a person coughing white puffs with a runny nose, and a tissue box.'),
        'cv32-back-hurts-v2': (wrap(back2), 'A no mark beside a person with a red pain mark on the upper back.'),
        'cv32-caught-cold-v1': (wrap(cold), 'A person with a runny nose and a tissue box beside a snowflake and cold wind.'),
        'cv32-cough-runny-v1': (wrap(cough_runny), 'A yes mark, a person coughing with a runny nose, and a tissue box.'),
        'cv32-head-spinning-v1': (wrap(spinning), 'A yes mark beside a face with a spinning swirl above it.'),
        'cv32-back-hurts-v1': (wrap(back), 'A no mark beside a person with a red pain mark on the back.'),
        'cv32-need-medicine-v1': (wrap(medicine), 'A medicine bottle and pills with a question mark.'),
        'cv32-sea-allowed-v1': (wrap(sea_ok), 'A person, an arrow toward the sea and a question bubble.'),
        'cv32-agree-thanks-v1': (wrap(thanks), 'A green check beside a big heart and a small heart.'),
        'cv32-feel-better-v1': (wrap(better), 'A smiling face beside an upward arrow and a heart.'),
    }


def render(mode):
    out = OUT / ('preview' if mode == 'preview' else 'final')
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    with sync_playwright() as w:
        browser = w.chromium.launch(channel='chrome', headless=True)
        page = browser.new_page(viewport={'width': 512, 'height': 512})
        only = sys.argv[2].split(',') if len(sys.argv) > 2 else None
        for key, (source, meaning) in assets().items():
            if only and key not in only: continue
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
                            'roles': 'Actor-neutral; no learner gender, illness history or personal health facts are depicted.'})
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
    (out / 'manifest.json').write_text(json.dumps({'status': 'PRIVATE_CV32_CANDIDATES_PENDING_VISUAL_REVIEW', 'assets': rows}, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    print(json.dumps({'mode': mode, 'candidates': len(rows), 'sheet': (out / 'contact-sheet.png').relative_to(ROOT).as_posix()}))


if __name__ == '__main__':
    render(sys.argv[1] if len(sys.argv) > 1 else 'preview')
