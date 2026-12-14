"""Build profile-neutral native SVG cue candidates for the cv31 Klaipėda conversation (PATH picture-led replies).

python tools/build_cv31_klaipeda_art.py preview   -> renders PNGs and a contact sheet into output/cv31-klaipeda-art-3.204/preview
python tools/build_cv31_klaipeda_art.py final     -> writes the editable SVG sources, PNG masters and records into
                                                     docs/art-direction (refuses to overwrite) and a manifest for binding
No public asset is written here; tools/bind_cv31_klaipeda_art.py exports reviewed masters to pics/art-v2.
"""
import hashlib, json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_home_weekend_context_cues import N, T, A, C, P, path, rect, circle, group, person, case, mark, wrap

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output/cv31-klaipeda-art-3.204'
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


def assets():
    ask_sea = group(person(0, 0), 46, 226, 1.55) + path('M156 300l38-74', N, 14) + circle(196, 220, 16, A, N, 6) \
        + bubble(232, 70, 236, 190) + waves(258, 168, .95, 2) + qmark(350, 150, 70)
    how_long = bus(46, 250, 1.12) + clock_face(282, 58, 1.05) + circle(430, 92, 36, P, N, 7) + qmark(430, 114, 60)
    stop_sign = path('M352 452V190', N, 12) + circle(352, 150, 62, P, T, 10) + group(bus(0, 0, 1), 304, 120, .38)
    thanks_station = heart(140, 210, 1.25) + stop_sign + circle(444, 92, 36, P, N, 7) + qmark(444, 114, 60)
    yes_from = group(mark(True), 52, 60, 1.0) + globe(220, 190, 1.2)
    not_yet = waves(98, 350, 1.18, 2) + eye_crossed(84, 128, 1.0) + group(mark(False), 318, 52, .78) + hourglass(352, 190, .8)
    forest_sea = tree(52, 210, 1.05) + tree(150, 240, .85) + waves(270, 330, .82, 3) + heart(256, 150, .95)
    light_case = group(case(), 150, 230, 1.55) + feather(312, 118, .95) + group(mark(False), 48, 48, .78)
    heavy_case = group(case(), 130, 250, 1.6) + weight(196, 120, 1.05) + path('M86 300v96m-18-24 18 24 18-24M430 300v96m-18-24 18 24 18-24', C, 9) + group(mark(True), 48, 48, .78)
    bye = path('M196 330 250 236', N, 16) + group(person(0, 0), 58, 214, 1.55) + hand(214, 104, .95) + path('M196 112q-22 32 0 64M332 112q22 32 0 64', T, 8) + heart(392, 330, .85)
    # (3.205) v2 after the 3.204 review: a bus station building (not a stop sign), a shaded span on the clock for "how long",
    # and a thumbs-up for "like" so the heart only means "thank you"
    station = rect(212, 150, 268, 34, A, 8) + rect(224, 184, 244, 150, P, 6) + path('M244 334v-70q0-34 32-34t32 34v70M318 334v-70q0-34 32-34t32 34v70M392 334v-70q0-34 32-34t32 34v70', N, 8) + circle(346, 120, 26, P, N, 6) + path('M346 120v-14m0 14 10 6', N, 5) + path('M212 334h268', N, 10) + group(bus(0, 0, 1), 262, 352, .68)
    thanks_station2 = heart(112, 220, 1.0) + station + circle(440, 100, 36, P, N, 7) + qmark(440, 122, 60)
    span = path('M362 138L362 72A66 66 0 0 1 419 171Z', N, 0, A)
    how_long2 = bus(46, 250, 1.12) + group(circle(80, 80, 70, P) + path('M80 80V14A66 66 0 0 1 137 113Z', N, 0, A) + path('M80 80V35M80 80l30 18', N, 10) + circle(80, 80, 7, C, N, 4), 282, 58, 1.05) + path('M290 64q-30 40 0 80', T, 0) + circle(440, 92, 36, P, N, 7) + qmark(440, 114, 60)
    thumbs = path('M30 90h34v86H30ZM64 96l40-62q20-10 22 14l-8 40h52q20 2 16 22l-14 60q-4 14-20 14H64', N, 8, A)
    forest_sea2 = tree(52, 210, 1.05) + tree(150, 240, .85) + waves(270, 330, .82, 3) + group(thumbs, 230, 60, .95)
    return {
        'cv31-how-long-v2': (wrap(how_long2), 'A bus beside a clock with a shaded span and a question mark: how long does the ride take?'),
        'cv31-thanks-bus-station-v2': (wrap(thanks_station2), 'A thank-you heart beside a bus station building and a question mark.'),
        'cv31-like-forest-sea-v2': (wrap(forest_sea2), 'Trees and sea waves with a thumbs-up.'),
        'cv31-ask-sea-v1': (wrap(ask_sea), 'A person raises a hand to ask; a question bubble shows the sea.'),
        'cv31-how-long-v1': (wrap(how_long), 'A bus beside a clock and a question mark: how long does the ride take?'),
        'cv31-thanks-bus-station-v1': (wrap(thanks_station), 'A thank-you heart beside a bus-stop sign and a question mark.'),
        'cv31-yes-from-v1': (wrap(yes_from), 'A green check beside a globe with a home pin: yes, and where you are from.'),
        'cv31-not-yet-sea-v1': (wrap(not_yet), 'The sea, a crossed-out eye, a no mark and an hourglass: not seen yet.'),
        'cv31-like-forest-sea-v1': (wrap(forest_sea), 'Trees and sea waves under a heart.'),
        'cv31-suitcase-light-v1': (wrap(light_case), 'A no mark beside a suitcase as light as a feather.'),
        'cv31-suitcase-heavy-v1': (wrap(heavy_case), 'A yes mark beside a suitcase weighed down by a heavy weight.'),
        'cv31-thanks-bye-v1': (wrap(bye), 'A person waves goodbye beside a thank-you heart.'),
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
                            'roles': 'Actor-neutral; no learner gender, country or personal travel facts are depicted.'})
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
    (out / 'manifest.json').write_text(json.dumps({'status': 'PRIVATE_CV31_CANDIDATES_PENDING_VISUAL_REVIEW', 'assets': rows}, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    print(json.dumps({'mode': mode, 'candidates': len(rows), 'sheet': (out / 'contact-sheet.png').relative_to(ROOT).as_posix()}))


if __name__ == '__main__':
    render(sys.argv[1] if len(sys.argv) > 1 else 'preview')
