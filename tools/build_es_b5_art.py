"""Build profile-neutral native SVG cue candidates for the Spanish conversations, b5 (PATH picture-led replies).

python tools/build_cv31_klaipeda_art.py preview   -> renders PNGs and a contact sheet into output/es-b5-art/preview
python tools/build_cv31_klaipeda_art.py final     -> writes the editable SVG sources, PNG masters and records into
                                                     docs/art-direction (refuses to overwrite) and a manifest for binding
No public asset is written here; tools/bind_cv44_soup_art.py exports reviewed masters to pics/art-v2.
"""
import hashlib, json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_home_weekend_context_cues import N, T, A, C, P, path, rect, circle, group, person, case, mark, wrap, calendar, clock, music, fork

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output/es-b5-art'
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


def jacket(x, y, s=1, color=C):
    b = path('M60 0 14 24 0 200h34l12-110v120h128V90l12 110h34L206 24 160 0q-50 34-100 0Z', N, 8, color) + path('M110 34v176', N, 6) + path('M60 0l50 34 50-34', N, 6) + circle(110, 90, 6, P, N, 3) + circle(110, 140, 6, P, N, 3)
    return group(b, x, y, s)


def receipt(x, y, s=1):
    return group(path('M0 0h110v170l-14-10-14 10-14-10-14 10-14-10-14 10-14-10-12 10Z', N, 7, P) + path('M18 30h74M18 56h60M18 82h74M18 108h50', T, 7), x, y, s)


def booth(x, y, s=1):
    return group(path('M0 0h170', N, 10) + path('M10 0v220M160 0v220', N, 8) + path('M14 10q20 20 0 40q20 20 0 40q20 20 0 40q20 20 0 40q20 20 0 40', T, 9) + rect(40, 30, 90, 150, P, 8, N, 5) + path('M85 30v150', N, 0), x, y, s)


def no_flag(x, y, s=1):
    b = rect(0, 0, 132, 92, C, 2, N, 4) + rect(36, 0, 24, 92, P, 0, P, 0) + rect(0, 34, 132, 24, P, 0, P, 0) + rect(42, 0, 12, 92, '#1f3d8f', 0, '#1f3d8f', 0) + rect(0, 40, 132, 12, '#1f3d8f', 0, '#1f3d8f', 0) + rect(0, 0, 132, 92, 'none', 2, N, 4) + path('M0 0v170', N, 8)
    return group(b, x, y, s)


def mountains(x, y, s=1):
    return group(path('M0 140 70 20l40 60 40-40 70 100Z', N, 7, T) + path('M58 40l12-20 12 20-12 8Z', P, 3, P), x, y, s)


def tent(x, y, s=1):
    return group(path('M0 150 100 0l100 150Z', N, 8, A) + path('M100 0v150M70 150l30-60 30 60', N, 7), x, y, s)


def jar(x, y, s=1):
    return group(rect(0, 30, 120, 130, P, 18) + rect(10, 10, 100, 24, T, 6, N, 6) + circle(60, 120, 22, A, N, 6) + circle(60, 80, 22, A, N, 6), x, y, s)


def sparkle(x, y, s=1):
    return group(path('M20 0l6 14 14 6-14 6-6 14-6-14-14-6 14-6Z', N, 4, A), x, y, s)


def cake(x, y, s=1):
    return group(rect(0, 60, 160, 90, A, 12) + path('M0 100q40 20 80 0t80 0', P, 8) + rect(74, 20, 12, 40, T, 3, N, 4) + path('M80 0q10 10 0 20q-10-10 0-20Z', N, 4, C), x, y, s)


def loud(x, y, s=1):
    return group(path('M0 40h30l40-34v120L30 92H0Z', N, 8, T) + path('M90 30q20 36 0 72M112 14q34 52 0 104M134 0q46 66 0 132', C, 8), x, y, s)


def sorry(x, y, s=1):
    # head slightly bowed, hands together in front: an apology, not a cheer
    return group(person(0, 0) + path('M26 92l18 16 18-16', N, 9) + path('M30 6q16-10 32 0', N, 5), x, y, s)


def shh(x, y, s=1):
    return group(loud(0, 0, 1.0) + path('M-10 -10 170 150M170 -10-10 150', C, 0) , x, y, s)


def farmhouse(x, y, s=1):
    return group(path('M0 80 90 10l90 70', N, 9, C) + rect(14, 78, 152, 92, A, 6) + rect(70, 110, 40, 60, T, 4, N, 6) + rect(26, 100, 30, 28, P, 3, N, 5) + rect(124, 100, 30, 28, P, 3, N, 5), x, y, s)


def granny(x, y, s=1):
    return group(person(0, 0, C) + circle(46, 4, 10, P, N, 4) + path('M30 30h32', N, 4), x, y, s)


def ball2(x, y, s=1):
    return group(circle(30, 30, 28, A) + path('M2 30h56M30 2v56', N, 5), x, y, s)


def pie(x, y, s=1):
    return group(path('M0 40h170l-14 40H14Z', N, 7, A) + path('M10 40q75-50 150 0', N, 7, '#e8a23a') + path('M40 24l14 10m26-18 6 14m30-8-4 14', N, 4), x, y, s)


def past_arrow(x, y, s=1):
    return group(path('M120 30H20m24-24-24 24 24 24', T, 9) + circle(140, 30, 22, P, N, 5) + path('M140 18v12l8 6', N, 4), x, y, s)


def boss(x, y, s=1):
    return group(person(0, 0, N) + path('M46 52l-8 14 8 30 8-30Z', P, 3, C), x, y, s)


def meeting(x, y, s=1):
    return group(rect(20, 70, 200, 30, A, 6) + group(person(0, 0), 0, 0, .7) + group(person(0, 0, C), 80, 0, .7) + group(person(0, 0, T), 160, 0, .7), x, y, s)


def door_office(x, y, s=1):
    return group(rect(0, 0, 130, 210, P, 6) + rect(20, 20, 90, 170, T, 4, N, 6) + circle(96, 110, 7, A, N, 3) + rect(30, 34, 70, 22, P, 3, N, 4), x, y, s)


def report(x, y, s=1):
    return group(rect(0, 0, 120, 160, P, 6) + path('M18 30h84M18 54h84M18 78h60', T, 7) + rect(18, 100, 24, 40, C, 2, N, 3) + rect(50, 86, 24, 54, A, 2, N, 3) + rect(82, 112, 24, 28, T, 2, N, 3), x, y, s)


def send_arrow(x, y, s=1):
    return group(path('M0 40 120 0 80 120 60 60Z', N, 7, T) + path('M60 60 120 0', N, 5), x, y, s)


def bowl(x, y, s=1, steam=False):
    b = path('M0 30h200q-10 90-100 90T0 30Z', N, 8, A) + path('M20 30q80-24 160 0', P, 6)
    if steam: b += path('M60 0q12-14 0-30M100 0q12-14 0-30M140 0q12-14 0-30', T, 6)
    return group(b, x, y, s)


def snow(x, y, s=1):
    return group(path('M60 0v120M8 30l104 60M8 90l104-60', T, 9), x, y, s)


def cream(x, y, s=1):
    # a pot of sour cream with a spoon and a white dollop
    return group(rect(0, 40, 110, 100, T, 14) + path('M10 44q45-40 90 0', N, 6, P) + path('M70 30l40-50', N, 8) + rect(10, 80, 90, 18, P, 4, N, 3), x, y, s)


def glass_lemon(x, y, s=1):
    return group(path('M0 0h120l-14 200H14Z', N, 8, '#d8f1ef') + path('M8 60h104', T, 6) + circle(110, 10, 34, A, N, 6) + path('M110 -20v60M80 10h60', N, 3), x, y, s)


def house_icon(x, y, s=1):
    return group(path('M60 175V70L180 0l120 70v105H60Z', N, 10, A) + rect(100, 104, 66, 71, P, 5) + rect(208, 104, 46, 71, C, 5), x, y, s)


def ticket(x, y, s=1, label=''):
    return group(path('M0 0h200v40a16 16 0 0 0 0 32v40H0V72a16 16 0 0 0 0-32Z', N, 7, A) + path('M60 8v96', N, 4) + (f'<text x="130" y="72" text-anchor="middle" font-family="Arial" font-size="40" font-weight="700" fill="{N}">{label}</text>' if label else ''), x, y, s)


def train(x, y, s=1):
    # a rail carriage: rounded nose, pantograph and rails with sleepers, so it is not the bus
    b = path('M0 20h190q50 0 50 60v40H0Z', N, 8, T) + ''.join(rect(16 + k * 56, 36, 40, 36, P, 6, N, 5) for k in range(3)) + path('M80 20 100 -10h40', N, 6)
    b += circle(50, 128, 14, N, N, 4) + circle(180, 128, 14, N, N, 4) + path('M-20 148h290', N, 8) + ''.join(path(f'M{-10 + k * 40} 148v14', N, 6) for k in range(8))
    return group(b, x, y, s)


def card(x, y, s=1):
    return group(rect(0, 0, 200, 126, '#3b6fd8', 14) + rect(0, 26, 200, 26, N, 0, N, 0) + rect(20, 76, 46, 30, A, 6, N, 4), x, y, s)


def contract(x, y, s=1):
    return group(rect(0, 0, 140, 180, P, 6) + path('M18 30h104M18 54h104M18 78h104M18 102h70', T, 6) + path('M20 150q20-20 40 0t40 0', N, 5), x, y, s)


def coins_up(x, y, s=1, up=True):
    arrow = 'M200 140V20m-22 26 22-26 22 26' if up else 'M200 20v120m-22-26 22 26 22-26'
    return group(circle(60, 120, 30, A, N, 6) + circle(60, 70, 30, A, N, 6) + circle(110, 120, 30, A, N, 6) + path(arrow, C, 10), x, y, s)


def envelope(x, y, s=1):
    return group(rect(0, 0, 180, 120, P, 8) + path('M0 0l90 70 90-70', N, 7), x, y, s)


def laptop(x, y, s=1):
    return group(rect(10, 0, 140, 90, N, 8) + rect(22, 12, 116, 66, T, 4, N, 3) + path('M0 100h160l-10 14H10Z', N, 6, P), x, y, s)


def ear(x, y, s=1):
    return group(path('M60 0q60 0 60 64 0 40-30 56-20 12-20 36 0 24-26 24', N, 10, A) + path('M60 40q30 0 30 30-20 0-20 20', N, 7), x, y, s)


def car_crossed(x, y, s=1):
    return group(path('M0 60l30-40h100l30 40v40H0Z', N, 7, '#3b6fd8') + circle(36, 104, 16, N, N, 4) + circle(124, 104, 16, N, N, 4) + path('M-10 -10 170 130M170 -10-10 130', C, 12), x, y, s)


def wheelchair(x, y, s=1):
    return group(rect(0, 0, 120, 120, '#3b6fd8', 14) + circle(54, 28, 10, P, P, 0) + path('M54 40v36h30l14 24M54 58h26', P, 9) + path('M40 64a28 28 0 1 0 40 30', P, 8), x, y, s)


def people_up(x, y, s=1):
    return group(group(person(0, 0), 0, 30, .7) + group(person(0, 0, C), 60, 30, .7) + group(person(0, 0, A), 120, 30, .7) + path('M210 120V20m-22 26 22-26 22 26', T, 10), x, y, s)


def team(x, y, s=1):
    return group(group(person(0, 0, C), 70, 0, .8) + group(person(0, 0), 0, 70, .65) + group(person(0, 0), 70, 80, .65) + group(person(0, 0), 140, 70, .65), x, y, s)


def sofa(x, y, s=1):
    return group(rect(0, 40, 200, 60, C, 14) + rect(10, 0, 180, 50, C, 14) + path('M20 100v20m160-20v20', N, 8), x, y, s)


def nextday_cal(x, y, s=1):
    return calendar_back(x, y, s).replace('M100 128H52m14-14-14 14 14 14', 'M52 128h48m-14-14 14 14-14 14')


def gr_flag(x, y, s=1):
    b = ''.join(rect(0, k * 14, 120, 14, '#1f5fbf' if k % 2 == 0 else P, 0, '#1f5fbf' if k % 2 == 0 else P, 0) for k in range(6)) + rect(0, 0, 50, 42, '#1f5fbf', 0, '#1f5fbf', 0) + path('M25 0v42M0 21h50', P, 8) + rect(0, 0, 120, 84, 'none', 2, N, 4) + path('M0 0v150', N, 8)
    return group(b, x, y, s)


def bored(x, y, s=1):
    return group(circle(80, 80, 72, A) + path('M48 66h20m24 0h20', N, 7) + path('M54 112h52', N, 7), x, y, s)


def headphones(x, y, s=1):
    return group(path('M10 110V80q0-70 70-70t70 70v30', N, 12) + rect(0, 100, 40, 60, C, 12) + rect(120, 100, 40, 60, C, 12), x, y, s)


def hospital(x, y, s=1):
    return group(rect(0, 30, 160, 150, P, 8) + rect(60, 0, 40, 40, C, 4, N, 4) + path('M80 6v28M66 20h28', P, 6) + ''.join(rect(16 + (k % 3) * 46, 60 + (k // 3) * 44, 30, 28, T, 3, N, 4) for k in range(6)), x, y, s)


def coffee2(x, y, s=1):
    return group(rect(20, 25, 92, 83, A, 10) + path('M112 44h18q16 0 16 17t-16 17h-18M37 18q-12-13 0-26M66 18q-12-13 0-26M94 18q-12-13 0-26', N, 7), x, y, s)


def table_doc(x, y, s=1):
    return group(rect(0, 0, 170, 140, P, 6) + path('M0 36h170M0 72h170M0 108h170M56 0v140M112 0v140', N, 5) + path('M70 50l10 10 20-20', T, 6), x, y, s)


def apple_tree(x, y, s=1):
    return group(rect(70, 120, 24, 110, A, 4, N, 6) + circle(82, 80, 80, T, N, 7) + circle(50, 70, 12, C, N, 4) + circle(110, 60, 12, C, N, 4) + circle(90, 110, 12, C, N, 4), x, y, s)


def fence(x, y, s=1):
    return group(''.join(rect(k * 34, 0, 24, 110, P, 4, N, 5) for k in range(5)) + path('M-6 40h170M-6 80h170', N, 6), x, y, s)


def scissors(x, y, s=1):
    return group(circle(20, 80, 18, P, N, 6) + circle(60, 80, 18, P, N, 6) + path('M28 66 100 0M52 66-20 0', N, 7), x, y, s)


def sprout(x, y, s=1):
    return group(path('M40 100V40', T, 7) + path('M40 60q-30-10-30-40 30 10 30 40ZM40 50q30-10 30-40-30 10-30 40Z', N, 5, T), x, y, s)


def percent(x, y, s=1):
    return group(f'<text x="60" y="80" text-anchor="middle" font-family="Arial" font-size="96" font-weight="700" fill="{C}" stroke="{N}" stroke-width="3">%</text>', x, y, s)


def chart_up(x, y, s=1):
    return group(rect(0, 0, 160, 130, P, 6) + rect(20, 80, 28, 40, T, 2, N, 4) + rect(66, 50, 28, 70, A, 2, N, 4) + rect(112, 20, 28, 100, C, 2, N, 4), x, y, s)


def handshake(x, y, s=1):
    return group(path('M0 60l40-30h40l30 20 40-20 40 30-60 50H60Z', N, 7, A), x, y, s)


def window_sea(x, y, s=1):
    return group(rect(0, 0, 150, 120, P, 6) + waves(16, 60, .4, 2) + path('M75 0v120M0 60h150', N, 5), x, y, s)


def robot(x, y, s=1):
    return group(rect(20, 30, 120, 100, P, 16) + path('M80 30V6', N, 7) + circle(80, 6, 8, C, N, 4) + circle(55, 70, 12, T, N, 5) + circle(105, 70, 12, T, N, 5) + path('M52 104h56', N, 7) + rect(40, 130, 80, 60, A, 10), x, y, s)


def scales(x, y, s=1):
    return group(path('M90 20v150M40 170h100M10 50h160', N, 8) + path('M10 50l-10 50h40zM170 50l-20 50h40z', N, 6, A), x, y, s)


def target(x, y, s=1):
    return group(circle(70, 70, 66, P) + circle(70, 70, 42, P) + circle(70, 70, 16, C) + path('M120 22l-14 14', N, 8) + circle(108, 34, 7, N, N, 2), x, y, s)


def magnifier(x, y, s=1):
    return group(circle(40, 40, 32, P, N, 8) + path('M64 64l36 36', N, 12), x, y, s)


def candle(x, y, s=1):
    return group(rect(20, 60, 50, 120, P, 6) + path('M45 60V44', N, 5) + path('M45 4q-18 22 0 38 18-16 0-38Z', N, 4, A), x, y, s)


def flowers(x, y, s=1):
    return group(path('M60 160 40 60M60 160V50M60 160l20-100', T, 7) + circle(40, 54, 18, C, N, 5) + circle(60, 40, 18, A, N, 5) + circle(82, 54, 18, C, N, 5) + path('M30 140h60l-10 40H40z', N, 6, P), x, y, s)


def tear(x, y, s=1):
    return group(path('M30 0q-30 40-30 60a30 30 0 0 0 60 0Q60 40 30 0Z', N, 6, T), x, y, s)


def house(x, y, s=1):
    return group(path('M0 80 90 0l90 80', N, 9) + rect(20, 80, 140, 110, P, 4) + rect(70, 120, 40, 70, A, 4, N, 6), x, y, s)


def bed(x, y, s=1):
    return group(rect(0, 60, 200, 50, P, 8) + rect(0, 30, 50, 40, T, 8, N, 6) + path('M0 110v30M200 110v30M0 20v120', N, 8), x, y, s)


def checklist(x, y, s=1):
    return group(rect(0, 0, 120, 150, P, 8) + ''.join(path(f'M16 {32 + k * 40}l10 10 18-18', T, 6) + path(f'M58 {36 + k * 40}h46', N, 6) for k in range(3)), x, y, s)


def trophy(x, y, s=1):
    return group(path('M30 10h100v40q0 50-50 50T30 50Z', N, 7, A) + path('M30 26H8q0 34 30 34M130 26h22q0 34-30 34', N, 6) + path('M80 100v30', N, 8) + rect(44, 130, 72, 24, P, 4), x, y, s)


def globe(x, y, s=1):
    return group(circle(70, 70, 66, T) + path('M4 70h132M70 4q-40 66 0 132M70 4q40 66 0 132M14 36h112M14 104h112', N, 5), x, y, s)


def townhall(x, y, s=1):
    return group(path('M0 60 100 0l100 60Z', N, 7, P) + rect(10, 60, 180, 20, P, 2) + ''.join(rect(24 + k * 42, 84, 18, 80, P, 2, N, 5) for k in range(4)) + rect(0, 164, 200, 20, P, 2), x, y, s)


def pointing(x, y, s=1):
    return group(path('M0 50h80l60-10q14 0 14 12t-14 12H96v12q0 14-14 14H20q-20 0-20-20Z', N, 6, A), x, y, s)


def box(x, y, s=1):
    return group(rect(0, 30, 120, 90, A, 4) + path('M0 30 20 0h80l20 30M60 30v90', N, 6), x, y, s)


def photo(x, y, s=1):
    return group(rect(0, 0, 170, 130, P, 6) + rect(12, 12, 146, 106, 'none', 2, N, 4) + circle(60, 70, 26, T, N, 5) + rect(56, 92, 8, 22, A, 2, N, 4) + circle(118, 74, 22, T, N, 5) + rect(114, 92, 8, 22, A, 2, N, 4), x, y, s)


def book(x, y, s=1):
    return group(path('M80 20Q40 0 0 10v110q40-10 80 10 40-20 80-10V10Q120 0 80 20Zm0 0v110', N, 7, P), x, y, s)


def task_card(x, y, s=1, fill=P):
    return group(rect(0, 0, 90, 70, fill, 8) + path('M16 24h58M16 46h40', N, 6), x, y, s)


def txt(t, x, y, size=56, fill=C):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial" font-size="{size}" font-weight="700" fill="{fill}" stroke="{N}" stroke-width="2">{t}</text>'


def cross(x, y, w, h):
    return path(f'M{x} {y}l{w} {h}M{x + w} {y}l{-w} {h}', C, 10)


def arrow(x, y, n=60):
    return path(f'M{x} {y}h{n}m-18-16 18 16-18 16', N, 9)


def clock_at(x, y, s=1, hour=10):
    import math
    a = math.radians(hour * 30)
    b = circle(80, 80, 70, P) + path('M80 80V28', N, 8) + path(f'M80 80L{80 + 34 * math.sin(a):.1f} {80 - 34 * math.cos(a):.1f}', C, 10) + circle(80, 80, 7, N, N, 2)
    b += ''.join(circle(round(80 + 56 * math.sin(math.radians(k * 30)), 1), round(80 - 56 * math.cos(math.radians(k * 30)), 1), 3, N, N, 1) for k in range(12))
    return group(b, x, y, s)


def ashamed(x, y, s=1):
    return group(circle(80, 80, 72, A) + path('M46 70q12 10 24 0M90 70q12 10 24 0', N, 7) + circle(42, 96, 12, C, C, 1) + circle(118, 96, 12, C, C, 1) + path('M62 122q18-12 36 0', N, 7), x, y, s)


def angry_face(x, y, s=1):
    return group(circle(80, 80, 72, A) + path('M40 50l30 14M120 50l-30 14', N, 8) + circle(56, 78, 7, N, N, 1) + circle(104, 78, 7, N, N, 1) + path('M54 124q26-20 52 0', N, 7), x, y, s)


def microphone(x, y, s=1):
    return group(rect(30, 0, 60, 90, T, 30) + path('M10 60v10q0 50 50 50t50-50V60M60 120v40M30 160h60', N, 8), x, y, s)


def chart_down(x, y, s=1):
    return group(rect(0, 0, 160, 130, P, 6) + rect(16, 16, 26, 104, T, 2, N, 4) + rect(54, 56, 26, 64, A, 2, N, 4) + rect(92, 76, 26, 44, C, 2, N, 4) + path('M20 10l110 60m-8-22 8 22-24 2', N, 6), x, y, s)


def eye(x, y, s=1):
    return group(path('M0 50Q70-20 140 50 70 120 0 50Z', N, 7, P) + circle(70, 50, 24, T) + circle(70, 50, 10, N, N, 1), x, y, s)


def bread(x, y, s=1):
    return group(path('M10 60q0-50 70-50t70 50v50q0 10-10 10H20q-10 0-10-10Z', N, 7, A) + path('M46 40l12 22M76 34l12 22M106 40l12 22', N, 6), x, y, s)


def bee(x, y, s=1):
    return group(circle(60, 14, 22, P, N, 5) + circle(90, 14, 22, P, N, 5) + path('M30 60a45 30 0 1 0 90 0a45 30 0 1 0-90 0', N, 6, A) + path('M60 34v52M84 32v56', N, 8), x, y, s)


def honey(x, y, s=1):
    return group(rect(10, 0, 90, 22, C, 6) + rect(4, 22, 102, 96, A, 14) + rect(20, 50, 70, 40, P, 4, N, 4) + path('M55 58q-14 8 0 24 14-16 0-24Z', N, 3, A), x, y, s)


def cupboard(x, y, s=1):
    return group(rect(0, 0, 160, 180, P, 6) + path('M80 0v180M0 60h160M0 120h160', N, 6) + circle(70, 30, 4, N, N, 1) + circle(90, 30, 4, N, N, 1), x, y, s)


def open_door(x, y, s=1):
    return group(rect(0, 0, 110, 190, P, 2) + path('M0 0l70 24v170L0 190Z', N, 7, A) + circle(56, 110, 5, N, N, 1), x, y, s)


def desk(x, y, s=1):
    return group(rect(0, 30, 170, 24, A, 4) + path('M16 54v70M154 54v70', N, 8) + rect(60, 0, 50, 30, T, 4, N, 5), x, y, s)


def day_tag(t, x, y, s=.6):
    return group(calendar(), x, y, s) + txt(t, round(x + 80 * s), round(y + 130 * s), round(40 * s + 8))


def bed_side(x, y, s=1):
    return group(path('M0 20v120M0 100h190v40M190 100V80q0-20-20-20H70v40', N, 9) + rect(10, 64, 52, 34, T, 8, N, 6), x, y, s)


def speaker(x, y, s=1):
    return group(path('M0 40h30l40-34v110L30 82H0Z', N, 7, T) + path('M92 34q18 27 0 54M116 18q30 43 0 86', C, 9), x, y, s)


def thermo(x, y, s=1, hot=False):
    b = path('M30 20a18 18 0 0 1 36 0v96a32 32 0 1 1-36 0Z', N, 7, P) + circle(48, 142, 18, C, C, 1)
    return group(b + path(f'M48 142V{30 if hot else 100}', C, 12), x, y, s)


def sick_face(x, y, s=1):
    return group(circle(80, 80, 72, A) + path('M40 70l24-12M120 70l-24-12', N, 7) + circle(56, 84, 6, N, N, 1) + circle(104, 84, 6, N, N, 1) + path('M54 122q13-14 26 0t26 0', N, 7), x, y, s)


def passport(x, y, s=1):
    return group(rect(0, 0, 120, 160, N, 10) + circle(60, 64, 28, 'none', A, 6) + path('M32 64h56M60 36q-20 28 0 56M60 36q20 28 0 56M34 124h52', A, 5), x, y, s)


def wifi(x, y, s=1):
    return group(path('M0 50q80-70 160 0M28 82q52-46 104 0M56 112q24-20 48 0', T, 13) + circle(80, 138, 11, T, T, 1), x, y, s)


def key(x, y, s=1):
    return group(circle(34, 34, 28, A, N, 7) + circle(34, 34, 9, P, N, 5) + path('M62 34h90v24M124 34v18', N, 10), x, y, s)


def shower(x, y, s=1):
    return group(path('M20 190V30q0-24 24-24h40q24 0 24 24v14', N, 10) + path('M70 60h76l-12-18H82Z', N, 6, T) + path('M82 76v22M108 76v30M134 76v22', T, 8), x, y, s)


def gift(x, y, s=1):
    return group(rect(10, 60, 140, 100, A, 6) + rect(0, 34, 160, 34, C, 6) + path('M80 34v126', N, 8) + path('M80 32q-50-40-56-6 4 14 56 6 50-40 56-6-4 14-56 6Z', N, 6, C), x, y, s)


def glass(x, y, s=1, tilt=0):
    return f'<g transform="translate({x} {y}) scale({s}) rotate({tilt})">' + path('M0 0h70l-8 70q-4 20-27 20T8 70Z', N, 7, A) + path('M35 90v50M8 142h54', N, 8) + '</g>'


def plate(x, y, s=1):
    return group(circle(80, 80, 72, P) + circle(80, 80, 46, A) + path('M60 74q20-16 40 0M64 92h32', N, 5), x, y, s)


def meat(x, y, s=1):
    return group(path('M20 70q0-60 70-56t60 60-70 50-60-54Z', N, 8, C) + circle(76, 62, 18, P, N, 6), x, y, s)


def old_town(x, y, s=1):
    return group(rect(0, 80, 60, 90, A, 2) + path('M-6 80l36-40 36 40Z', N, 7, C) + rect(66, 50, 46, 120, P, 2) + path('M60 50l29-50 29 50Z', N, 7, C) + rect(118, 90, 60, 80, T, 2) + path('M112 90l36-36 36 36Z', N, 7, C) + path('M22 170v-34h18v34M138 170v-34h18v34', N, 5) + circle(89, 80, 9, A, N, 4), x, y, s)


def star(x, y, s=1):
    return group(path('M40 0l12 26 28 4-20 20 5 28-25-14-25 14 5-28L0 30l28-4Z', N, 5, A), x, y, s)


def tired(x, y, s=1):
    return group(circle(80, 80, 72, A) + path('M40 76h26M94 76h26M62 116h36', N, 8) + path('M38 62l26-12M122 62l-26-12', N, 6), x, y, s)


def shrug(x, y, s=1):
    return group(circle(80, 34, 26, A) + path('M44 150V96q0-26 36-26t36 26v54Z', N, 7, T) + path('M46 100 10 90l4-26M114 100l36-10-4-26', N, 10), x, y, s)


def pill(x, y, s=1):
    return group(rect(0, 0, 120, 52, P, 26) + path('M60 0v52', N, 7) + path('M60 4H28a22 22 0 0 0 0 44h32Z', N, 5, C), x, y, s)


def tea(x, y, s=1):
    return group(rect(20, 25, 92, 83, T, 10) + path('M112 44h18q16 0 16 17t-16 17h-18M86 25v40', N, 7) + rect(72, 62, 28, 28, P, 3, N, 5), x, y, s)


def wave(x, y, s=1):
    return group(person(0, 0), x, y, s) + path(f'M{x + 66 * s:.0f} {y + 78 * s:.0f}l{38 * s:.0f}-{62 * s:.0f}', N, 13) + path(f'M{x + 122 * s:.0f} {y + 2 * s:.0f}q12 14 4 32M{x + 138 * s:.0f} {y - 8 * s:.0f}q18 22 6 50', C, 7)


def spoken(t, x, y, size=34):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial" font-size="{size}" font-weight="700" fill="{N}">{t}</text>'


def jacket(x, y, s=1, fill=T):
    return group(path('M40 10 10 40v70h24V60M100 10l30 30v70h-24V60', N, 7, fill) + path('M40 10h22l8 14 8-14h22l8 40v86H32V50Z', N, 7, fill) + path('M70 24v112', N, 5), x, y, s)


def cat(x, y, s=1):
    return group(path('M20 50 14 6l34 22h34L116 6l-6 44', N, 7, A) + circle(65, 66, 50, A) + circle(46, 60, 6, N, N, 1) + circle(84, 60, 6, N, N, 1) + path('M58 78h14l-7 8ZM65 86v8M30 78 4 74M30 88 6 94M100 78l26-4M100 88l24 6', N, 5), x, y, s)


def table(x, y, s=1, broken=False):
    legs = 'M24 40v90M176 40v40M176 92l22 40' if broken else 'M24 40v90M176 40v90'
    return group(rect(0, 14, 200, 26, A, 6) + path(legs, N, 10) + (path('M164 80l26 10', C, 8) if broken else ''), x, y, s)


def plane(x, y, s=1):
    return group(path('M0 60 150 40q30 0 30 14t-30 14L0 74ZM60 56 30 10h24l50 42M62 68l-24 44h22l44-46M10 62-4 34h16l16 24', N, 6, T), x, y, s)


def bus_side(x, y, s=1):
    return group(rect(0, 0, 180, 90, A, 14) + ''.join(rect(14 + k * 40, 16, 30, 28, P, 4, N, 5) for k in range(4)) + circle(44, 94, 17, P, N, 7) + circle(136, 94, 17, P, N, 7), x, y, s)


def kayak(x, y, s=1):
    return group(path('M0 40Q90 90 180 40 90 56 0 40Z', N, 7, C) + circle(90, 14, 15, A, N, 5) + path('M90 30v20M50 0l80 56', N, 7), x, y, s)


def tag(t, x, y, s=.9):
    return group(calendar(), x, y, s) + rect(round(x + 14 * s), round(y + 60 * s), round(132 * s), round(84 * s), P, 2, P, 0) + txt(t, round(x + 80 * s), round(y + 130 * s), round(50 * s + 6))


def q(x, y, size=100):
    return qmark(x, y, size)


def yes(x=50, y=60, s=.7):
    return group(mark(True), x, y, s)


def no(x=50, y=60, s=.7):
    return group(mark(False), x, y, s)


def car(x, y, s=1, flat=False):
    return group(path('M10 70q0-24 30-24L64 14h80l32 32q24 2 24 24v20H10Z', N, 7, T) + path('M72 24h30v22H58ZM112 24h28l20 22h-48Z', N, 5, P) + circle(56, 92, 20, P, N, 7) + (path('M140 108h44q-6-30-22-30t-22 30Z', N, 7, C) if flat else circle(158, 92, 20, P, N, 7)), x, y, s)


def rain(x, y, s=1):
    return group(path('M30 60q-26 0-26-24T32 14Q42-8 70 0q26 6 26 26 26 0 26 18t-26 16Z', N, 6, P) + path('M36 76l-8 22M64 76l-8 22M92 76l-8 22', T, 8), x, y, s)


def truck(x, y, s=1):
    return group(rect(0, 50, 110, 40, A, 4) + path('M110 24h44l24 30v36h-68Z', N, 7, C) + path('M16 50 70 0h20M90 0v24', N, 8) + circle(34, 96, 16, P, N, 7) + circle(140, 96, 16, P, N, 7), x, y, s)


def battery(x, y, s=1):
    return group(rect(0, 0, 130, 66, P, 8) + rect(130, 20, 14, 26, N, 3) + rect(10, 10, 20, 46, C, 3, C, 0), x, y, s)


def piggy(x, y, s=1):
    return group(path('M20 60q0-44 64-44t64 44q0 44-64 44T20 60Z', N, 7, C) + path('M46 100v20M122 100v20M148 50h16v24h-18M60 18 46 4v26', N, 7) + path('M74 16h26', N, 8) + circle(130, 48, 5, N, N, 1), x, y, s)


def bankcard(x, y, s=1):
    return group(rect(0, 0, 150, 94, T, 10) + rect(0, 20, 150, 18, N, 0, N, 0) + path('M16 66h50', P, 7), x, y, s)


def idcard(x, y, s=1):
    return group(rect(0, 0, 150, 94, P, 10) + circle(38, 36, 14, A, N, 5) + path('M16 76q22-30 44 0M76 30h56M76 50h56M76 70h36', N, 6), x, y, s)


def leaf_country(x, y, s=1):
    return group(rect(0, 0, 130, 86, P, 4) + rect(0, 0, 34, 86, C, 0, C, 0) + rect(96, 0, 34, 86, C, 0, C, 0) + path('M65 16l7 14 12-4-5 18 10 4-18 14v10h-12V62L41 48l10-4-5-18 12 4Z', C, 2, C), x, y, s)


def drip(x, y, s=1):
    return group(path('M0 0h220', N, 10) + ''.join(path(f'M{40 + k * 60} {22 + (k % 2) * 26}q-16 24 0 34 16-10 0-34Z', N, 4, T) for k in range(3)), x, y, s)


def wrench(x, y, s=1):
    return group(path('M20 110 84 46M84 46q-14-30 14-44l-2 22 18 10 18-12q4 30-26 34Z', N, 14) + path('M20 110 84 46', A, 6), x, y, s)


def uni(x, y, s=1, fill=T):
    return group(path('M0 50 80 10l80 40-80 40Z', N, 7, fill) + path('M36 70v40q44 26 88 0V70M160 50v50', N, 7), x, y, s)


def backpack(x, y, s=1):
    return group(path('M20 50q0-40 50-40t50 40v80H20Z', N, 7, C) + rect(38, 74, 64, 44, A, 6) + path('M52 12q0-18 18-18t18 18', N, 7), x, y, s)


def metro(x, y, s=1):
    return group(rect(0, 0, 130, 130, A, 20) + rect(18, 18, 94, 48, P, 6) + circle(34, 92, 9, P, N, 5) + circle(96, 92, 9, P, N, 5) + path('M24 130 6 156M106 130l18 26', N, 8), x, y, s)


def runner(x, y, s=1):
    return group(circle(84, 18, 18, A) + path('M72 44 50 90l34 20-10 44M50 90l-34 22M70 52l34 22 22-14M66 56 34 62', N, 12), x, y, s)


def chair(x, y, s=1):
    return group(path('M10 0v130M10 66h60v64', N, 10) + rect(10, 56, 60, 16, A, 3, N, 5), x, y, s)


def taco(x, y, s=1):
    return group(path('M0 80Q10 0 80 0t80 80Z', N, 7, A) + path('M14 70q10-20 24-8 10-20 26-6 12-18 28 0 14-16 26 4 12-8 24 10', T, 9), x, y, s)


def ticket(x, y, s=1):
    return group(path('M0 0h150v28a14 14 0 0 0 0 28v28H0V56a14 14 0 0 0 0-28Z', N, 7, A) + path('M60 20l36 22-36 22Z', N, 5, P), x, y, s)


def market(x, y, s=1):
    return group(path('M0 40 16 0h148l16 40Z', N, 7, C) + path('M36 0 28 40M72 0l-4 40M108 0l4 40M144 0l8 40', P, 8) + rect(10, 40, 160, 90, P, 2) + circle(50, 92, 14, A, N, 5) + circle(84, 92, 14, T, N, 5) + circle(118, 92, 14, C, N, 5) + path('M24 110h130', N, 7), x, y, s)


def bedroom(x, y, s=1):
    return bed_side(x, y, s)


def handshake(x, y, s=1):
    """Two people shaking hands (the old outline read as a pair of lips)."""
    return group(circle(26, 22, 18, A, N, 6) + circle(134, 22, 18, A, N, 6) + path('M4 104V66q0-20 22-20t22 20v38Z', N, 6, T) + path('M112 104V66q0-20 22-20t22 20v38Z', N, 6, C) + path('M44 70 80 80M116 70 80 80', N, 12) + circle(80, 80, 11, A, N, 5), x, y, s)


def ache(x, y, s=1):
    return group(head(0, 0, 1) + pain(70, -20, .7), x, y, s)


def crane_stop(x, y, s=1):
    """A wrecking ball in front of a building, crossed out."""
    return group(rect(90, 30, 90, 110, P, 4, N, 7) + path('M110 54h18M142 54h18M110 84h18M142 84h18', T, 12) + path('M20 0v70', N, 6) + circle(34, 92, 26, N, N, 4) + cross(0, 0, 190, 150), x, y, s)


def pct(t, x, y, size=90):
    return txt(t + '%', x, y, size)


def pen_sign(x, y, s=1):
    return group(contract(0, 0, 1.0) + path('M70 150l70-80 18 16-70 80-24 8Z', N, 6, A), x, y, s)


def road(x, y, s=1):
    return group(path('M30 120 70 0h40l40 120Z', N, 7, '#9aa3b2') + path('M90 12v20M90 48v24M90 88v28', P, 8), x, y, s)


def bike(x, y, s=1):
    return group(circle(34, 80, 30, P, N, 7) + circle(136, 80, 30, P, N, 7) + path('M34 80 66 34h44l26 46M66 34l20 46h-52M86 80l26-46M58 30h18M106 24h18', N, 7), x, y, s)


def knee(x, y, s=1):
    return group(path('M4 20 92 46 78 132', N, 44) + path('M4 20 92 46 78 132', A, 31) + path('M62 140h50q4 22-12 22H62Z', N, 6, T) + circle(92, 46, 15, C, N, 5) + path('M122 24l18-12M128 48h22M120 72l18 12', C, 8), x, y, s)


def scalpel(x, y, s=1):
    return group(path('M0 100 70 30l20 20-70 70Z', N, 6, '#9aa3b2') + path('M70 30 100 0q10 30-10 50Z', N, 6, P), x, y, s)


def router(x, y, s=1):
    return group(rect(0, 60, 150, 46, P, 8) + path('M30 60V24M120 60V24', N, 8) + circle(30, 84, 6, T, N, 3) + circle(54, 84, 6, T, N, 3), x, y, s)


def basket(x, y, s=1):
    return group(path('M0 50h140l-16 70H16Z', N, 7, A) + path('M26 50q44-70 88 0', N, 7) + circle(48, 40, 14, C, N, 5) + circle(86, 38, 14, T, N, 5), x, y, s)


def broom(x, y, s=1):
    return group(path('M60 0 40 84', N, 9) + path('M14 84h56l10 56H4Z', N, 6, A) + path('M26 100v36M42 100v36M58 100v36', N, 4), x, y, s)


def microphone2(x, y, s=1):
    return microphone(x, y, s)


def plant_row(x, y, s=1):
    return group(''.join(sprout(k * 70, 0, .8) for k in range(3)) + path('M-6 86h220', A, 14), x, y, s)


def bee2(x, y, s=1):
    return bee(x, y, s)


def flower(x, y, s=1):
    return group(path('M40 60v70', T, 8) + ''.join(circle(40 + dx, 40 + dy, 16, C, N, 4) for dx, dy in ((0, -22), (22, 0), (0, 22), (-22, 0))) + circle(40, 40, 12, A, N, 4), x, y, s)


def tomato(x, y, s=1):
    return group(circle(40, 46, 36, C) + path('M40 10q-16-8-24 4 14 2 24 8 10-6 24-8-8-12-24-4Z', N, 4, T), x, y, s)


def two_bubbles(x, y, s=1):
    return group(bubble(0, 0, 130, 90) + bubble(120, 60, 130, 90), x, y, s)


def me2(x, y, s=.9, c=T):
    return group(person(0, 0, c), x, y, s)


def coins(x, y, s=1):
    return group(circle(30, 90, 28, A, N, 6) + circle(80, 90, 28, A, N, 6) + circle(55, 46, 28, A, N, 6), x, y, s)


def plank(x, y, s=1):
    return group(''.join(rect(0, k * 34, 150, 28, A, 6, N, 6) + path(f'M20 {k * 34 + 14}h50M90 {k * 34 + 14}h30', N, 4) for k in range(3)), x, y, s)


def scan_phone(x, y, s=1):
    return group(phone(0, 0, 1) + heart(22, 34, .4), x, y, s)


def popcorn(x, y, s=1):
    return group(path('M10 50h100l-16 110H26Z', N, 7, P) + path('M40 52l6 106M74 52l-4 106', C, 12) + ''.join(circle(cx, cy, 18, A, N, 5) for cx, cy in ((24, 40), (54, 26), (84, 34), (102, 46), (44, 46), (72, 48))), x, y, s)


def soda(x, y, s=1):
    return group(path('M8 40h84l-12 120H20Z', N, 7, C) + path('M50 40V0l24-12', N, 7) + path('M2 40h96', N, 9), x, y, s)


def ring(x, y, s=1):
    return group(circle(50, 76, 40, 'none', A, 14) + path('M30 22h40l14 16-34 26-34-26Z', N, 6, T), x, y, s)


def clinic_bed(x, y, s=1):
    return group(path('M0 20v90M0 80h170v30M170 80V56', N, 9) + rect(8, 52, 160, 30, T, 8, N, 6) + circle(34, 40, 15, A, N, 6), x, y, s)


def cinema(x, y, s=1):
    return group(rect(0, 0, 170, 110, N, 10) + path('M64 30v50l46-25Z', A, 2, A), x, y, s)


def gavel(x, y, s=1):
    return group(path('M30 50 80 0l44 44-50 50Z', N, 7, A) + path('M78 72l70 70', N, 13) + path('M0 140h80', N, 13), x, y, s)


def warehouse(x, y, s=1):
    return group(path('M0 60 90 10l90 50v90H0Z', N, 8, P) + rect(30, 90, 36, 36, A, 3, N, 5) + rect(70, 90, 36, 36, A, 3, N, 5) + rect(110, 90, 36, 36, A, 3, N, 5) + rect(50, 54, 36, 36, A, 3, N, 5) + rect(90, 54, 36, 36, A, 3, N, 5), x, y, s)


def brush(x, y, s=1):
    return group(path('M60 0v70', N, 12) + rect(30, 66, 60, 24, '#9aa3b2', 4, N, 6) + path('M32 90h56l-6 50H38Z', N, 6, T), x, y, s)



def flag(x, y, s=1, c1=C, c2=T):
    return group(path('M10 0v130', N, 9) + rect(10, 4, 110, 70, P, 3, N, 6) + rect(13, 7, 35, 64, c1, 0) + rect(82, 7, 35, 64, c2, 0), x, y, s)


def usa(x, y, s=1):
    return group(path('M10 0v130', N, 9) + rect(10, 4, 120, 74, P, 3, N, 6) + ''.join(rect(13, 7 + k * 20, 114, 10, C, 0) for k in range(4)) + rect(13, 7, 48, 36, N, 0) + ''.join(circle(22 + (i % 3) * 15, 16 + (i // 3) * 16, 3, P) for i in range(6)), x, y, s)


def chickenleg(x, y, s=1):
    """A roast chicken on a plate, with both legs up."""
    return group(path('M0 120h200q-10 30-60 30H60q-50 0-60-30Z', N, 7, P) + path('M30 116q0-66 70-66t70 66Z', N, 7, A) + path('M50 96 22 52M150 96l28-44', N, 26) + path('M50 96 22 52M150 96l28-44', A, 14) + circle(18, 42, 11, P, N, 5) + circle(182, 42, 11, P, N, 5) + path('M80 78q20-12 40 0', N, 5) + path('M76 30q-8-10 0-20M100 26q-8-10 0-20M124 30q-8-10 0-20', T, 6), x, y, s)


def bottle(x, y, s=1):
    return group(path('M30 0h30v30q22 14 22 40v90H8V70q0-26 22-40Z', N, 7, T) + rect(10, 84, 70, 36, P, 0, N, 5), x, y, s)


def shirt(x, y, s=1, c=A):
    return group(path('M40 0 0 26l16 40 18-10v90h92V56l18 10 16-40-40-26q-40 26-80 0Z', N, 7, c), x, y, s)


def road_arrow(x, y, s=1):
    return group(path('M20 150V70q0-30 30-30h60m-34-32 36 32-36 32', T, 18), x, y, s)


def suitcase(x, y, s=1):
    return group(path('M50 30V4h50v26', N, 8) + rect(10, 30, 130, 96, A, 10, N, 7) + path('M44 30v96M106 30v96', N, 6), x, y, s)


def doctor(x, y, s=1):
    return group(person(0, 0, P) + path('M22 60v26q0 14 14 14t14-14V60', N, 5) + circle(36, 108, 6, C, N, 3), x, y, s)


def shopper(x, y, s=1):
    return group(path('M0 40h110l-12 110H12Z', N, 7, C) + path('M30 40q0-44 25-44t25 44', N, 7), x, y, s)


def mic_pencil(x, y, s=1):
    return group(path('M0 90 80 10l22 22-80 80-30 8Z', N, 6, A), x, y, s)


def charger(x, y, s=1):
    return group(phone(0, 0, .9) + battery(120, 30, .8) + path('M40 160v20h90v-60', N, 6), x, y, s)


def museum(x, y, s=1):
    return group(townhall(0, 0, 1) + rect(52, 70, 50, 40, A, 2, N, 5) + path('M56 104l14-18 12 12 8-8 10 14', N, 4), x, y, s)


def salsa(x, y, s=1):
    return group(path('M0 50h140q-6 70-70 70T0 50Z', N, 7, P) + path('M8 50q62-40 124 0Z', N, 6, C) + path('M150 6q30 10 20 44-30-6-20-44Z', N, 5, C) + path('M152 6l-8-14', T, 7), x, y, s)


def assets():
    me = me2
    return {
        'es-b1-morning-v1': (wrap(sun(90, 110, 1.3) + wave(260, 160, 1.3)), 'A sun and a waving hand.'),
        'es-b1-thanks-v1': (wrap(heart(180, 110, 1.7) + me(220, 280, 1.2)), 'A heart above you.'),
        'es-b1-my-name-v1': (wrap(me(70, 170, 1.6) + bubble(210, 90, 200, 150) + idcard(235, 110, 1.0)), 'A name card, and you pointing at yourself.'),
        'es-b1-nice-meet-v1': (wrap(handshake(120, 120, 1.6) + smile(190, 330, .8)), 'Two people shaking hands and a smile.'),
        'es-b1-very-well-v1': (wrap(smile(150, 120, 1.7) + star(330, 90, .8)), 'A big smile and a star.'),
        'es-b1-well-you-v1': (wrap(smile(40, 130, 1.1) + arrow(205, 200, 36) + me(290, 110, 1.3, C) + q(360, 400, 150)), 'A smile, then a question to the other person.'),
        'es-b1-from-home-v1': (wrap(globe(60, 130, 1.4) + arrow(250, 220, 50) + me(340, 150, 1.4)), 'A place on the globe, and you coming from it.'),
        'es-b1-morning-no-thanks-v1': (wrap(sun(50, 80, .9) + wave(210, 90, .9) + no(80, 260, 1.1) + heart(310, 280, 1.1)), 'Good morning, then a polite no.'),
        'es-b1-yes-please-v1': (wrap(yes(60, 150, 1.4) + smile(270, 170, 1.2)), 'A check mark and a smile.'),
        'es-b1-no-problem-v1': (wrap(smile(50, 130, 1.2) + txt('!', 290, 250, 130) + cross(240, 130, 100, 150) + yes(330, 290, .8)), 'A smile and a crossed-out problem.'),
        'es-b1-ok-later-v1': (wrap(yes(60, 130, 1.1) + wave(240, 120, 1.2) + clock_at(280, 290, .7, 3)), 'OK, and a wave: until later.'),
        'es-b1-bye-v1': (wrap(wave(90, 130, 1.5) + open_door(280, 140, 1.3)), 'A wave at the door.'),
        'es-b1-live-mexico-v1': (wrap(flag(50, 130, 1.4, '#006847', '#ce1126') + house(230, 170, 1.2)), 'A house next to the Mexican flag.'),
        'es-b1-student-v1': (wrap(backpack(60, 130, 1.3) + me(250, 130, 1.5) + book(250, 320, .9)), 'You with a school bag and a book.'),
        'es-b1-teacher-v1': (wrap(rect(60, 100, 230, 150, '#2f6f5e', 8, N, 8) + txt('A B C', 175, 195, 60, P) + me(330, 150, 1.6)), 'You in front of a blackboard.'),
        'es-b1-little-spanish-v1': (wrap(lang_bubble(60, 90, 220, 140, 'ES') + battery(90, 300, 1.2) + me(340, 200, 1.4)), 'A Spanish speech bubble and a low level.'),
        'es-b1-work-mexico-v1': (wrap(flag(60, 120, 1.4, '#006847', '#ce1126') + case_two(230, 180)), 'Work bags next to the Mexican flag.'),
        'es-b1-have-phone-v1': (wrap(yes(50, 80, .8) + phone(180, 130, 1.8)), 'A yes mark and a phone.'),
        'es-b1-two-oclock-v1': (wrap(clock_at(120, 100, 2.1, 2)), 'A clock showing two.'),
        'es-b1-work-morning-v1': (wrap(sun(60, 100, 1.2) + arrow(220, 190, 40) + case_two(260, 170)), 'A morning sun and work bags.'),
        'es-b1-get-up-early-v1': (wrap(bed(50, 250, 1.2) + sun(70, 80, 1.0) + clock_at(260, 80, 1.0, 6)), 'A bed, the rising sun and an early clock.'),
        'es-b1-at-eight-v1': (wrap(clock_at(120, 100, 2.1, 8)), 'A clock showing eight.'),
        'es-b1-me-too-v1': (wrap(me(90, 150, 1.6, C) + txt('=', 250, 270, 110) + me(310, 150, 1.6)), 'The other person and you: the same.'),
        'es-b1-go-work-v1': (wrap(me(60, 160, 1.5) + arrow(190, 240, 60) + desk(280, 170, 1.2)), 'You going to your desk.'),
        'es-b1-table-two-v1': (wrap(table(100, 210, 1.25) + me(50, 90, 1.0, C) + me(330, 90, 1.0) + txt('2', 235, 180, 120)), 'A table with two people.'),
        'es-b1-menu-v1': (wrap(checklist(110, 100, 1.5) + plate(290, 210, 1.1)), 'A menu and a plate.'),
        'es-b1-recommend-v1': (wrap(checklist(60, 110, 1.2) + star(250, 110, 1.1) + q(340, 380, 170)), 'A menu, a star and a question mark.'),
        'es-b1-chicken-v1': (wrap(chickenleg(90, 140, 1.5)), 'A chicken leg.'),
        'es-b1-no-meat-soup-v1': (wrap(meat(40, 110, .9) + cross(35, 100, 130, 130) + arrow(180, 170, 36) + bowl(210, 250, 1.0, True)), 'Meat crossed out, and a bowl of soup.'),
        'es-b1-still-water-v1': (wrap(bottle(100, 130, 1.5) + glass(270, 160, 1.3)), 'A bottle and a glass of water without bubbles.'),
        'es-b1-coffee-milk-v1': (wrap(coffee2(40, 150, 1.2) + txt('+', 250, 260, 100) + carton(300, 130, 1.2)), 'A coffee plus milk.'),
        'es-b1-bill-v1': (wrap(receipt(110, 100, 1.6) + coins(290, 220, 1.2)), 'A bill and some coins.'),
        'es-b1-card-v1': (wrap(bankcard(90, 130, 1.8) + q(370, 400, 150)), 'A bank card and a question mark.'),
        'es-b1-thanks-bye-v1': (wrap(heart(120, 110, 1.3) + wave(260, 180, 1.4)), 'A heart and a wave.'),
        'es-b1-help-me-v1': (wrap(hand(80, 120, 1.5) + txt('!', 260, 250, 120) + q(350, 360, 200)), 'A raised hand and a question mark.'),
        'es-b1-where-museum-v1': (wrap(museum(50, 130, 1.4) + q(370, 400, 170)), 'A museum and a question mark.'),
        'es-b1-how-many-blocks-v1': (wrap(flat_block(30, 110, .8) + flat_block(170, 110, .8) + flat_block(310, 110, .8) + path('M40 270h370', N, 10) + q(230, 420, 150)), 'Blocks in a row and a question mark.'),
        'es-b1-right-v1': (wrap(road_arrow(90, 130, 1.7) + q(350, 400, 170)), 'An arrow to the right and a question mark.'),
        'es-b1-understand-thanks-v1': (wrap(bulb(70, 110, 1.4) + heart(310, 180, 1.3)), 'A light bulb and a heart.'),
        'es-b1-to-park-v1': (wrap(me(60, 160, 1.4) + arrow(180, 240, 50) + tree(280, 110, 1.5)), 'You going to the park.'),
        'es-b1-to-museum-v1': (wrap(no(40, 50, .6) + me(50, 190, 1.3) + arrow(160, 260, 40) + museum(230, 170, 1.0)), 'No: you going to the museum.'),
        'es-b1-at-station-v1': (wrap(train(150, 110, 1.15) + me(50, 210, 1.4)), 'You beside a train.'),
        'es-b1-to-airport-v1': (wrap(yes(40, 50, .7) + me(50, 190, 1.3) + arrow(160, 260, 40) + plane(225, 180, 1.15)), 'Yes: you going to a plane.'),
        'es-b1-by-bus-v1': (wrap(no(40, 50, .6) + bus_side(110, 160, 1.5)), 'No: a bus.'),
        'es-b1-one-ticket-v1': (wrap(txt('1', 120, 300, 190) + ticket(190, 160, 1.5)), 'One ticket.'),
        'es-b1-what-time-v1': (wrap(bus_side(50, 110, 1.0) + arrow(230, 170, 50) + clock_at(120, 260, 1.1, 10) + q(330, 400, 170)), 'A bus leaving, a clock and a question mark.'),
        'es-b1-blue-jacket-v1': (wrap(jacket(120, 110, 1.9, '#3f7fd0')), 'A blue jacket.'),
        'es-b1-how-much-jacket-v1': (wrap(yes(40, 50, .6) + jacket(70, 160, 1.2, '#3f7fd0') + coins(280, 120, 1.0) + q(330, 400, 160)), 'Yes: the jacket, coins and a question mark.'),
        'es-b1-try-on-v1': (wrap(jacket(60, 140, 1.3, '#3f7fd0') + arrow(230, 220, 40) + me(310, 130, 1.4) + q(340, 410, 120)), 'The jacket on you, with a question mark.'),
        'es-b1-too-big-v1': (wrap(jacket(100, 100, 1.9, '#3f7fd0') + path('M70 400h300M98 372 70 400l28 28M342 372l28 28-28 28', C, 12)), 'A jacket with a wide arrow: very big.'),
        'es-b1-fits-v1': (wrap(jacket(90, 120, 1.6, '#3f7fd0') + yes(300, 230, 1.2)), 'The jacket and a check mark.'),
        'es-b1-no-bag-v1': (wrap(shopper(150, 130, 1.6) + cross(130, 110, 220, 270)), 'A shopping bag crossed out.'),
        'es-b1-happy-v1': (wrap(smile(120, 110, 2.0)), 'A happy face.'),
        'es-b1-two-children-v1': (wrap(me(60, 120, 1.7) + me(220, 220, 1.0, A) + me(310, 220, 1.0, C) + txt('2', 320, 180, 110)), 'You and two children.'),
        'es-b1-no-children-v1': (wrap(me(60, 120, 1.7) + me(220, 220, 1.0, A) + me(310, 220, 1.0, C) + cross(215, 210, 170, 140)), 'You, and children crossed out.'),
        'es-b1-siblings-v1': (wrap(me(60, 140, 1.4, C) + me(170, 140, 1.4, A) + me(280, 140, 1.4, '#9aa3b2') + q(250, 430, 150)), 'A person with a brother and a sister, and a question mark.'),
        'es-b1-where-live-v1': (wrap(house(60, 140, 1.4) + q(360, 360, 210)), 'A house and a question mark.'),
        'es-b1-your-job-v1': (wrap(me(50, 120, 1.5, C) + case_two(180, 130) + q(250, 430, 150)), 'The other person, work bags and a question mark.'),
        'es-b1-when-finish-v1': (wrap(case_two(40, 90) + arrow(280, 170, 50) + clock_at(90, 280, .9, 6) + q(330, 410, 170)), 'Work, a clock and a question mark.'),
        'es-b1-study-v1': (wrap(book(50, 150, 1.4) + me(310, 130, 1.5)), 'You with a book.'),
        'es-b1-cannot-work-v1': (wrap(no(50, 70, .9) + case_two(170, 190)), 'No: work instead.'),
        'es-b1-at-six-v1': (wrap(clock_at(120, 100, 2.1, 6)), 'A clock showing six.'),
        'es-b1-walk-v1': (wrap(star(60, 100, 1.0) + footsteps(190, 120, 1.9)), 'A star and footsteps.'),
        'es-b1-like-it-v1': (wrap(yes(40, 60, .9) + heart(290, 190, 1.7)), 'Yes and a heart.'),
        'es-b1-with-whom-v1': (wrap(me(80, 150, 1.5, C) + txt('+', 240, 270, 110) + q(340, 340, 240)), 'A person plus a question mark.'),
        'es-b1-good-luck-v1': (wrap(clover(130, 100, 1.9)), 'A four-leaf clover.'),
        'es-b1-tomorrow-bye-v1': (wrap(wave(60, 140, 1.3) + nextday_cal(250, 150, 1.4)), 'A wave and the next day.'),
        'es-b1-went-well-v1': (wrap(calendar_back(60, 150, 1.2) + smile(260, 160, 1.3)), 'A past day and a smile.'),
        'es-b1-to-market-v1': (wrap(calendar_back(50, 80, .9) + me(60, 260, 1.1) + arrow(170, 330, 40) + market(240, 190, 1.2)), 'Yesterday: you going to the market.'),
        'es-b1-shirt-v1': (wrap(coins(60, 190, 1.2) + arrow(200, 260, 40) + shirt(260, 130, 1.1)), 'Money for a shirt.'),
        'es-b1-home-end-v1': (wrap(calendar_back(50, 70, .8) + me(50, 230, 1.3) + arrow(160, 300, 40) + house(230, 200, 1.2)), 'You going back home.'),
        'es-b1-lived-mexico-v1': (wrap(calendar_back(50, 80, .9) + flag(60, 260, 1.1, '#006847', '#ce1126') + house(230, 220, 1.1)), 'In the past: a house in Mexico.'),
        'es-b1-had-dog-v1': (wrap(calendar_back(50, 80, .9) + dog(150, 220, 1.2)), 'In the past: a dog.'),
        'es-b1-yes-bye-v1': (wrap(yes(70, 140, 1.2) + wave(250, 160, 1.4)), 'Yes, and a wave.'),
        'es-b1-reservation-v1': (wrap(bed(50, 230, 1.3) + checklist(290, 80, 1.1) + yes(90, 70, .9)), 'A room that is already booked.'),
        'es-b1-two-nights-v1': (wrap(moon(80, 150, 1.4) + moon(240, 150, 1.4) + txt('2', 250, 410, 130)), 'Two moons.'),
        'es-b1-where-room-v1': (wrap(open_door(80, 120, 1.5) + key(230, 140, 1.2) + q(350, 400, 190)), 'A door, a key and a question mark.'),
        'es-b1-breakfast-v1': (wrap(coffee2(50, 110, 1.2) + bread(230, 130, 1.1) + q(250, 430, 160)), 'A breakfast and a question mark.'),
        'es-b1-internet-v1': (wrap(wifi(50, 130, 1.5) + q(360, 370, 210)), 'An internet sign and a question mark.'),
        'es-b1-checkout-v1': (wrap(open_door(50, 110, 1.1) + arrow(180, 190, 50) + clock_at(250, 110, 1.2, 12) + q(220, 420, 150)), 'Leaving the hotel, a clock and a question mark.'),
        'es-b1-leave-suitcase-v1': (wrap(suitcase(80, 150, 1.6) + q(370, 380, 220)), 'A suitcase and a question mark.'),
        'es-b1-ill-v1': (wrap(sick_face(90, 120, 1.7) + thermo(330, 130, 1.4, True)), 'A sick face and a thermometer.'),
        'es-b1-headache-v1': (wrap(ache(130, 150, 1.7)), 'A head with a pain sign.'),
        'es-b1-fever-v1': (wrap(thermo(90, 100, 1.9, True) + txt('39°', 320, 300, 110)), 'A thermometer at 39 degrees.'),
        'es-b1-need-doctor-v1': (wrap(yes(40, 50, .7) + doctor(90, 170, 1.8) + doctor_bag(250, 210, 1.3)), 'Yes: a doctor with a bag.'),
        'es-b1-speak-doctor-v1': (wrap(me(60, 220, 1.4) + bubble(150, 100, 150, 110) + doctor(310, 200, 1.5)), 'You talking with a doctor.'),
        'es-b1-allergy-v1': (wrap(pill(110, 130, 1.6) + cross(90, 100, 250, 180) + txt('!', 330, 410, 170)), 'A medicine crossed out, with a warning.'),
        'es-b1-thanks-everything-v1': (wrap(heart(210, 100, 1.5) + star(60, 260, .9) + star(190, 290, .9) + star(320, 260, .9)), 'A big heart and stars.'),
        'es-b1-tea-v1': (wrap(tea(110, 130, 1.9)), 'A cup of tea.'),
        'es-b1-coffee-v1': (wrap(coffee2(110, 130, 2.0)), 'A cup of coffee.'),
        'es-b1-love-food-v1': (wrap(taco(60, 180, 1.4) + heart(310, 130, 1.4)), 'A taco and a heart.'),
        'es-b1-spicy-v1': (wrap(salsa(70, 180, 1.5) + q(370, 400, 180)), 'A red salsa, a chilli and a question mark.'),
        'es-b1-tasty-v1': (wrap(plate(70, 170, 1.5) + smile(290, 120, 1.1) + star(310, 290, .9)), 'A plate, a smile and a star.'),
        'es-b1-travel-family-v1': (wrap(me(50, 140, 1.2) + me(140, 140, 1.2, C) + me(230, 190, .8, A) + plane(180, 290, 1.3)), 'A family and a plane.'),
        'es-b1-know-mexico-v1': (wrap(flag(60, 120, 1.3, '#006847', '#ce1126') + magnifier(250, 110, 1.2) + backpack(260, 280, .9)), 'Discovering Mexico.'),
        'es-b1-like-spanish-v1': (wrap(heart(120, 130, 1.2) + lang_bubble(210, 90, 200, 130, 'ES') + book(160, 290, 1.2)), 'A heart, a Spanish bubble and a book.'),
        'es-b1-keep-touch-v1': (wrap(phone(50, 130, 1.2) + path('M185 220h80m-60-20-20 20 20 20m40-40 20 20-20 20', T, 11) + phone(295, 130, 1.2)), 'Two phones connected.'),
        'es-b1-see-soon-v1': (wrap(wave(60, 140, 1.3) + smile(260, 170, 1.3)), 'A wave and a smile.'),
        'es-b1-write-it-v1': (wrap(report_blank(80, 110) + mic_pencil(250, 160, 1.3) + q(370, 420, 150)), 'Paper, a pencil and a question mark.'),
        'es-b1-send-message-v1': (wrap(phone(60, 130, 1.5) + arrow(210, 230, 50) + bubble(280, 140, 150, 120)), 'A phone sending a message.'),
        'es-b1-no-internet-v1': (wrap(wifi(110, 120, 1.8) + cross(90, 110, 260, 220)), 'An internet sign crossed out.'),
        'es-b1-not-working-v1': (wrap(phone(90, 110, 1.8) + no(270, 180, 1.4)), 'A phone and a no sign.'),
        'es-b1-charge-v1': (wrap(phone(60, 120, 1.6) + battery(250, 140, 1.1) + txt('0%', 340, 360, 90)), 'A phone with an empty battery.'),
        'es-b1-thanks-touch-v1': (wrap(heart(130, 120, .9) + wave(240, 90, 1.1) + phone(110, 270, .8) + phone(280, 270, .8) + path('M208 340h50', T, 11)), 'Thanks, two phones and a wave.'),
        'es-b1-so-so-you-v1': (wrap(circle(130, 200, 84, A, N, 8) + circle(102, 180, 9, N) + circle(158, 180, 9, N) + path('M96 236h68', N, 8) + me(270, 110, 1.3, C) + q(380, 400, 170)), 'A so-so face, then a question to the other person.'),
        'es-b1-learning-v1': (wrap(book(60, 90, 1.4) + me(300, 90, 1.4) + chart_up(170, 310, .7)), 'You with a book, getting better.'),
        'es-b1-not-understand-v1': (wrap(hand(70, 110, .9) + shrug(200, 90, 1.3) + q(250, 430, 170)), 'A raised hand, a shrug and a question mark.'),
        'es-b1-slower-v1': (wrap(bubble(60, 100, 170, 120) + snail(200, 250, 1.4)), 'A speech bubble and a snail: slower.'),
        'es-b1-this-word-v1': (wrap(bubble(70, 100, 260, 150) + path('M110 180h180', C, 20) + q(340, 410, 200)), 'One word in a speech bubble and a question mark.'),
        'es-b1-got-it-yes-v1': (wrap(bulb(70, 120, 1.5) + yes(270, 180, 1.4)), 'A light bulb and a check mark.'),
        'es-b1-say-in-spanish-v1': (wrap(tree(50, 130, 1.4) + arrow(200, 230, 40) + lang_bubble(255, 120, 170, 130, 'ES') + q(330, 420, 130)), 'A tree, a Spanish speech bubble and a question mark.'),
        'es-b1-again-v1': (wrap(bubble(130, 160, 180, 120) + path('M90 250a140 140 0 1 1 60 110m-8-52 6 54 52-10', T, 13)), 'A speech bubble with a repeat arrow.'),
        'es-b1-thanks-got-it-v1': (wrap(heart(150, 150, 1.4) + bulb(270, 150, 1.4)), 'A heart, then a light bulb.'),
        'es-b1-thanks-learning-v1': (wrap(heart(140, 110, 1.1) + book(90, 260, 1.3) + me(310, 240, 1.2)), 'A heart, and you with a book.'),
        'es-b1-likewise-bye-v1': (wrap(me(50, 120, 1.1, C) + path('M165 200h70m-52-18-18 18 18 18m34-36 18 18-18 18', T, 10) + me(250, 120, 1.1) + wave(160, 290, 1.1)), 'The same wish back, and a wave.'),
    }


def snail(x, y, s):
    return group(path('M0 110h150q30-4 30-40l-6-44M174 30l14-22M172 34l-10-24', N, 7) + path('M0 110h150q22 0 24-40h-30q-4 22-30 22Z', N, 6, T) + circle(84, 58, 46, A, N, 7) + path('M84 58q0-14 14-14t14 18-28 20-30-28 34-30', N, 6), x, y, s)


def case_two(x, y):
    return group(case(), x, y, 1.0) + group(case(), x + 70, y + 40, 1.0)


def carton(x, y, s):
    return group(path('M0 50 24 0h60l24 50v110H0Z', N, 7, P) + path('M0 50h108M24 0v50', N, 6) + drop(34, 76, .8), x, y, s)


def clover(x, y, s):
    return group(''.join(f'<g transform="rotate({a} 70 60)">{path("M70 60q-40-20-26-48 14-14 26 6 12-20 26-6 14 28-26 48Z", N, 5, T)}</g>' for a in (0, 90, 180, 270)) + path('M70 64q6 50 34 76', T, 9), x, y, s)


def report_blank(x, y):
    return group(rect(0, 0, 130, 180, P, 8, N, 8) + path('M24 50h80M24 84h80M24 118h50', T, 7), x, y, 1.2)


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
                            'roles': 'Actor-neutral; no learner gender, opinions are depicted.'})
                record.write_text(json.dumps(row, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
                row['native_sha256'] = hashlib.sha256(svg.read_bytes()).hexdigest()
            rows.append(row)
        browser.close()
    # contact sheet at full (240), 112 and 56 px
    font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 14)
    sheet = Image.new('RGB', (3 * 440, (len(rows) + 2) // 3 * 290), '#ffffff'); d = ImageDraw.Draw(sheet)
    for i, row in enumerate(rows):
        x, y = (i % 3) * 440, (i // 3) * 290
        d.text((x + 6, y + 4), row['asset_key'], font=font, fill=N)
        with Image.open(ROOT / row['master']) as im:
            im = im.convert('RGBA')
            for size, dx in [(240, 6), (112, 260), (56, 380)]:
                t = im.resize((size, size), Image.Resampling.LANCZOS); sheet.paste(t, (x + dx, y + 30), t)
    sheet.save(out / 'contact-sheet.png')
    (out / 'manifest.json').write_text(json.dumps({'status': 'PRIVATE_ES_B5_CANDIDATES_PENDING_VISUAL_REVIEW', 'assets': rows}, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    print(json.dumps({'mode': mode, 'candidates': len(rows), 'sheet': (out / 'contact-sheet.png').relative_to(ROOT).as_posix()}))


if __name__ == '__main__':
    render(sys.argv[1] if len(sys.argv) > 1 else 'preview')
