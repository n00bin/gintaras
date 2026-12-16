"""French conversation pictures, part 2 (cv21 to cv32)."""
from art_kit import *
import math

GREY, BROWN, DARK, WINE, ORANGE, SKY = '#9aa3b2', '#a0623a', '#5b3018', '#a3264a', '#ff8a3d', '#d8f0ef'
# top left corner of the kit icons used here, so that put() can place them by it
BOX = {'metro': (0, 0), 'card': (0, 0), 'hourglass': (0, 0), 'checklist': (0, 0), 'suitcase': (10, 4), 'mic_pencil': (-8, 10), 'hand': (-30, 0), 'chickenleg': (0, 6),
       'passport': (0, 0), 'money': (0, 0), 'runner': (16, 0), 'knee': (4, 12), 'snail': (0, 8), 'moon': (-2, 0), 'wave': (8, -8), 'town': (0, 20), 'bulb': (-4, -32),
       'clover': (16, 6), 'sofa': (0, 0), 'table': (0, 14), 'star': (0, 0), 'drop': (0, 0), 'shrug': (10, 8), 'nextday_cal': (7, 8), 'eye': (0, 15),
       'music_notes': (-8, 2), 'sparkle': (0, 0), 'train': (-20, -10), 'cat': (4, 6)}


def put(f, x, y, s=1, *a):
    b = BOX[f.__name__]; return f(x - b[0] * s, y - b[1] * s, s, *a)


def ok(x, y, d=90): return group(mark(True), x - 8 * d / 124, y - 8 * d / 124, d / 124)
def nope(x, y, d=90): return group(mark(False), x - 8 * d / 124, y - 8 * d / 124, d / 124)
def pers(x, y, s=1, c=T): return group(person(c), x - 5 * s, y - 4 * s, s)
def bag(x, y, s=1): return group(briefcase(), x - 8 * s, y - 12 * s, s)
def pot(x, y, s=1): return group(cooking(), x + 12 * s, y - 9 * s, s)
def ell(cx, cy, rx, ry, fill=P, stroke=N, sw=7): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def plus(cx, cy, r=26, sw=15): return path(f'M{cx - r} {cy}h{2 * r}M{cx} {cy - r}v{2 * r}', C, sw)
def turn(body, a, cx=0, cy=0): return f'<g transform="rotate({a} {cx} {cy})">{body}</g>'
def num(t, x, y, size, fill=C): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial" font-size="{size}" font-weight="700" fill="{fill}" stroke="{N}" stroke-width="{max(2, size / 40):.1f}">{t}</text>'
def ask(x, y, size=160): return num('?', x, y, size, A)
def bang(x, y, size=160): return num('!', x, y, size, C)
def euro(x, y, size=170): return num('€', x, y, size, C)


def tip(x, y, dx, dy, l, col, sw):
    n = math.hypot(dx, dy); dx, dy = dx / n, dy / n; out = []
    for a in (2.45, -2.45):
        c, s = math.cos(a), math.sin(a); out.append((x + l * (dx * c - dy * s), y + l * (dx * s + dy * c)))
    return path(f'M{out[0][0]:.1f} {out[0][1]:.1f}L{x:.1f} {y:.1f}L{out[1][0]:.1f} {out[1][1]:.1f}', col, sw)


def arr(x1, y1, x2, y2, col=N, sw=13, l=30): return path(f'M{x1} {y1}L{x2} {y2}', col, sw) + tip(x2, y2, x2 - x1, y2 - y1, l, col, sw)


def arc_arrow(cx, cy, r, a0, a1, col=C, sw=13, l=32):
    """an arrow along a circle; angles in degrees, anticlockwise from the right; a1 > a0 turns anticlockwise"""
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1); k = 1 if a1 > a0 else -1; t = math.radians(a1 - k * 8)
    return path(f'M{x0:.1f} {y0:.1f}A{r} {r} 0 {int(abs(a1 - a0) > 180)} {int(k < 0)} {x1:.1f} {y1:.1f}', col, sw) + tip(x1, y1, -k * math.sin(t), -k * math.cos(t), l, col, sw)


def crossed(x, y, w, h, sw=18, halo=14):
    d = f'M{x} {y}l{w} {h}M{x + w} {y}l{-w} {h}'; return path(d, P, sw + halo) + path(d, C, sw)


EYES = {'open': circle(56, 70, 7, N, N, 2) + circle(104, 70, 7, N, N, 2),
        'wide': circle(54, 68, 16, P, N, 5) + circle(106, 68, 16, P, N, 5) + circle(54, 68, 6, N, N, 2) + circle(106, 68, 6, N, N, 2),
        'happy': path('M40 72q14-22 28 0M92 72q14-22 28 0', N, 8), 'asleep': path('M38 68q15 16 30 0M92 68q15 16 30 0', N, 8)}
MOUTH = {'smile': path('M48 98q32 34 64 0', N, 8), 'lick': path('M80 112q0 34 18 32t14-40Z', N, 6, C) + path('M44 94q36 38 74 2', N, 8),
         'laugh': path('M40 88h80q-4 48-40 48t-40-48Z', N, 7, N) + path('M60 126q20-20 40 0-20 12-40 0Z', C, 3, C), 'o': ell(80, 117, 16, 20, N, N, 4),
         'wavy': path('M46 118q8-15 17 0t17 0t17 0t17 0', N, 8), 'sad': path('M50 120q30-30 60 0', N, 8), 'flat': path('M62 112h36', N, 8),
         'shout': path('M46 128q0-34 34-34t34 34Z', N, 7, N) + path('M62 125q18-14 36 0Z', C, 3, C), 'sing': ell(80, 112, 22, 26, N, N, 4) + ell(80, 126, 13, 9, C, C, 1),
         'zip': rect(26, 98, 104, 20, GREY, 6, N, 6) + path('M42 98v20m13-20v20m13-20v20m13-20v20m13-20v20', N, 5) + rect(112, 102, 18, 36, P, 6, N, 5)}
BROWS = {'': '', 'raised': path('M38 40q16-16 32-4M90 36q16-12 32 4', N, 7), 'worried': path('M34 50l28-18M98 32l28 18', N, 8), 'angry': path('M36 44l32 16M124 44l-32 16', N, 8),
         'curious': path('M38 52q16-8 32-2M90 34q16-12 32 6', N, 7)}


def fc(cx, cy, r, eyes='open', mouth='smile', brows=''):
    k = r / 75; return group(circle(80, 80, 72, A) + EYES[eyes] + MOUTH[mouth] + BROWS[brows], cx - 80 * k, cy - 80 * k, k)


def dial(cx, cy, r, h=None, m=0, shade=0):
    b = circle(0, 0, 70, P, N, 9)
    if shade:
        a = math.radians(shade); b += path(f'M0 0V-64A64 64 0 {int(shade > 180)} 1 {64 * math.sin(a):.1f} {-64 * math.cos(a):.1f}Z', C, 1, C)
    b += ''.join(circle(round(54 * math.sin(i * math.pi / 6), 1), round(-54 * math.cos(i * math.pi / 6), 1), 4, N, N, 1) for i in range(12))
    if h is not None:
        ha, ma = math.radians(h * 30 + m / 2), math.radians(m * 6)
        b += path(f'M0 0L{30 * math.sin(ha):.1f} {-30 * math.cos(ha):.1f}M0 0L{45 * math.sin(ma):.1f} {-45 * math.cos(ma):.1f}', N, 10) + circle(0, 0, 6, C, N, 3)
    return group(b, cx, cy, r / 74)


def cal(x, y, w, h, body='', head=C):
    t = round(h * .24); b = rect(x, y + 14, w, h - 14, P, 14, N, 9) + path(f'M{x} {y + 14 + t}V{y + 28}q0-14 14-14h{w - 28}q14 0 14 14V{y + 14 + t}Z', N, 9, head)
    return b + path(f'M{x + w * .27:.0f} {y}v30M{x + w * .73:.0f} {y}v30', N, 10) + body


def fig(head, neck, hip, arms, legs, r=24, color=T, sw=12):
    """a plain figure in any pose: points in card coordinates"""
    l = lambda p: path('M' + 'L'.join(f'{a} {b}' for a, b in p), N, sw); t = f'M{neck[0]} {neck[1]}L{hip[0]} {hip[1]}'
    return ''.join(l([hip] + p) for p in legs) + path(t, N, sw * 3) + path(t, color, sw * 3 - 13) + ''.join(l([neck] + p) for p in arms) + circle(*head, r, A, N, 7)


def water(y, h, x=55, w=402):
    n = int((w - 50) // 60)
    return rect(x, y, w, h, T, 14, N, 8) + ''.join(path(f'M{x + (w - n * 60) / 2:.0f} {y + 34 + k * 38}' + 'q15-16 30 0t30 0' * n, P, 8) for k in range(int((h - 30) // 38)))


def steam(x, y, s=1, col=T): return group(path('M0 44q-12-11 0-22t0-22M30 44q-12-11 0-22t0-22M60 44q-12-11 0-22t0-22', col, 8), x, y, s)


def parcel(x, y, w=180, h=150, dashed=False):
    if dashed:
        return f'<g stroke-dasharray="20 17">{rect(x, y, w, h, "none", 10, N, 9)}</g><g stroke-dasharray="14 15">{path(f"M{x + w * .4} {y + 8}v{h * .4}h{w * .2}v-{h * .4}", N, 7)}</g>'
    return rect(x, y, w, h, A, 10, N, 9) + rect(x + w * .4, y, w * .2, h * .42, P, 2, N, 6) + path(f'M{x + w * .64} {y + h * .68}h{w * .22}M{x + w * .64} {y + h * .82}h{w * .14}', N, 7)


def sheet(x, y, w, h):
    b = rect(x, y, w, h, P, 10, N, 9) + path(f'M{x + w * .2} {y + h * .2}h{w * .6}M{x + w * .2} {y + h * .37}h{w * .6}M{x + w * .2} {y + h * .54}h{w * .4}', T, 9)
    return b + path(f'M{x + w * .2} {y + h * .82}q10-22 20-4t18-4 16 2 20-4', N, 7)


def plate_top(cx, cy, r): return circle(cx, cy, r, P, N, 9) + circle(cx, cy, r * .7, 'none', GREY, 5)
def fish(x, y, s=1): return group(path('M112 44l42-34q-8 34 0 68Z', N, 7, T) + path('M0 44Q50-14 124 44 50 102 0 44Z', N, 8, T) + circle(30, 38, 6, P, N, 5) + path('M54 22q16 22 0 44m26-34v24', N, 6), x, y, s)
def cutlery(x1, x2, y, s=1): return group(path('M-13 0v30q0 16 13 16t13-16V0M0 0v128', N, 9), x1, y, s) + group(path('M0 128V0q-24 20-20 72H0', N, 9, P), x2, y, s)
def spoon(x, y, s=1): return group(path('M18 58v116', N, 11) + ell(18, 28, 18, 27, GREY, N, 7), x, y, s)
def lap(x, y, s=1): return group(rect(16, 0, 178, 122, GREY, 12, N, 9) + rect(34, 18, 142, 86, P, 4, N, 6) + path('M0 126h210l-12 24H12Z', N, 8, GREY), x, y, s)   # 210 x 150
def pin(x, y, s=1): return group(path('M45 0C18 0 0 20 0 44c0 34 45 78 45 78s45-44 45-78C90 20 72 0 45 0Z', N, 8, C) + circle(45, 44, 16, P, N, 6), x, y, s)            # 90 x 122
def cloud_box(x, y, s=1): return group(path('M36 150q-40-6-34-44 2-28 32-32 0-50 48-56 30-28 72-6 46-18 68 22 34 6 32 42 14 60-40 74Z', N, 8, P), x, y, s)                # 256 x 150
def zed(x, y, s=1): return group(path('M0 0h30L0 34h30', N, 9), x, y, s)
def wine(x, y, s=1): return group(path('M4 0h112q10 104-56 112Q-6 104 4 0Z', N, 9, P) + path('M4 42h112q-4 64-56 70Q8 106 4 42Z', N, 6, WINE) + path('M60 112v84M20 198h80', N, 11), x, y, s)   # 120 x 200
def shield(x, y, s=1): return group(path('M75 0q36 24 75 22 6 108-75 158Q-6 130 0 22 39 24 75 0Z', N, 9, T) + path('M42 86l24 26 44-52', P, 15), x, y, s)                # 150 x 180
def hat(x, y, s=1): return group(path('M34 90Q-12 84 4 44 18 14 52 28 80-18 112 26q36-16 48 18 14 40-32 48v50H34Z', N, 9, P) + path('M34 116h94M62 92v-16m38 16v-16', N, 7), x, y, s)    # 165 x 145
def camera(x, y, s=1): return group(path('M40 24l12-22h40l12 22', N, 8, N) + rect(0, 22, 144, 92, T, 14, N, 9) + circle(72, 68, 29, P, N, 8) + circle(72, 68, 11, N, N, 2) + circle(124, 42, 5, A, N, 4), x, y, s)
def speaker1(x, y, s=1): return group(path('M0 36h36l48-36v130L36 94H0Z', N, 9, T), x, y, s)


def choc(x, y, s=1, body=BROWN, ice=DARK):   # 170 x 186
    b = rect(0, 70, 170, 96, body, 12, N, 8) + path('M0 84q0-14 14-14h142q14 0 14 14v18q-10 22-22 0-12 34-26 4-14 18-26 0-12 34-26 0-14 20-26-2-12 34-26 0-8 16-16-2Z', N, 6, ice)
    return group(b + rect(76, 22, 18, 46, T, 4, N, 6) + path('M85-18q18 20 0 34-18-14 0-34Z', N, 5, A), x, y + 18 * s, s)


def lock(x, y, s=1):                         # 130 x 166
    d = 'M26 74V42q0-38 39-38t39 38v32'
    return group(path(d, N, 24) + path(d, GREY, 9) + rect(0, 66, 130, 100, A, 16, N, 9) + circle(65, 106, 13, N, N, 2) + path('M65 110v26', N, 11), x, y, s)


def overdraft(x, y, s=1, col=C):                    # 190 x 250: coins under the zero line
    c = lambda a, b: circle(a, b, 29, A, N, 8) + path(f'M{a} {b - 11}v22', N, 7)
    return group(num('0', 30, 66, 88, N) + path('M0 84h190', N, 13) + c(38, 142) + c(88, 188) + c(40, 228) + arr(154, 110, 154, 244, col, 17, 38), x, y, s)


def flex(x, y, s=1):                         # about 190 x 195
    b = path('M46 66C40 100 20 128 22 158q4 36 44 38 70 4 136-4V112C186 92 166 82 140 82c-26 2-40 18-44 36 -2-18 0-34 2-54Z', N, 9, A) + path('M96 118q16 22 44 14', N, 7)
    return group(b + rect(30, 8, 82, 62, A, 22, N, 9) + path('M56 12v26m20-26v26', N, 7) + path('M112 44q-22-8-40 6', N, 7), x - 22 * s, y - 8 * s, s)


def van(x, y, s=1):                          # 330 x 170
    b = rect(0, 0, 220, 138, T, 12, N, 9) + path('M220 34h58l48 50v54H220Z', N, 9, A) + path('M242 54h28l28 32h-56Z', N, 6, P) + parcel(76, 34, 74, 62)
    return group(b + ''.join(circle(a, 140, 26, N, N, 5) + circle(a, 140, 10, P, N, 3) for a in (62, 262)), x, y, s)


def ferry(x, y, s=1):                        # 280 x 235 with the waves
    b = rect(150, 0, 34, 50, C, 4, N, 8) + rect(84, 40, 124, 44, P, 6, N, 8) + rect(46, 82, 188, 46, P, 6, N, 8) + path('M106 62h12m20 0h12m20 0h12M74 105h12m26 0h12m26 0h12m26 0h12', T, 15) + path('M0 126h280l-34 64H34Z', N, 9, C)
    return group(b + path('M4 200q20-20 40 0t40 0t40 0t40 0t40 0t40 0t32 0M20 228q20-20 40 0t40 0t40 0t40 0t40 0t40 0', T, 11), x, y, s)


def pipe(x, y, s=1):                         # 235 x 170, leaking at the bend
    b = rect(0, 30, 150, 54, GREY, 4, N, 9) + path('M130 30h36q54 0 54 54v86h-54V92q0-8-8-8h-28Z', N, 9, GREY)
    return group(b + rect(112, 18, 30, 78, A, 6, N, 9) + rect(152, 112, 82, 30, A, 6, N, 9), x, y, s)


def trainfront(x, y, s=1):                   # 160 x 236
    b = path('M30 200 0 236M130 200l30 36M14 220h132', N, 10) + path('M10 60Q14 0 80 0t70 60v118q0 26-26 26H36q-26 0-26-26Z', N, 9, T)
    return group(b + path('M28 66q2-40 52-40t52 40v28H28Z', N, 7, P) + path('M80 26v68', N, 6) + circle(44, 156, 13, A, N, 6) + circle(116, 156, 13, A, N, 6) + path('M66 180h28', N, 7), x, y, s)


def seat(x, y, leg=80, s=1):                 # side view of a person in a train seat, facing right: 190 wide, 240 + leg high
    b = path(f'M12 230v{leg + 10}M146 230v{leg + 10}', N, 12) + rect(0, 50, 48, 176, C, 20, N, 9) + rect(0, 196, 160, 42, C, 18, N, 9)
    return group(b + fig((88, 36), (84, 92), (82, 174), [[(112, 142), (146, 134)]], [[(160, 180), (164, 236 + leg), (186, 236 + leg)]], 33, T, 14), x, y, s)


STEW = ''.join(turn(rect(a - 24, b - 9, 48, 18, ORANGE, 9, N, 5), r, a, b) for a, b, r in ((166, 326, 14), (232, 346, -12), (286, 322, 18), (350, 338, -16)))
BELLY = path('M344 350v94h-22M396 350v94h22', N, 15) + path('M318 190q50-34 104 0 34 34 34 86-4 84-86 86-84-2-86-86 0-52 34-86Z', N, 10, T) + circle(370, 116, 46, A, N, 8) + path('M346 108q8-12 16 0M378 108q8-12 16 0', N, 6) + path('M352 128q18 18 36 0', N, 7)
BELLY += path('M312 206q-18 50 22 84M428 206q18 50-22 84', N, 13) + circle(336, 292, 13, A, N, 6) + circle(404, 292, 13, A, N, 6) + circle(370, 320, 5, N, N, 2)
CHEESE = ell(310, 414, 146, 32, P, N, 9) + path('M184 334 300 278l34 56Z', N, 7, '#ffd766') + rect(184, 334, 150, 68, A, 3, N, 8) + circle(222, 372, 11, P, N, 5) + circle(270, 358, 8, P, N, 5) + circle(300, 382, 10, P, N, 5)
CHEESE += path('M350 362v32q0 18 42 18t42-18v-32Z', N, 8, P) + ell(392, 362, 42, 18, P, N, 8)
WALLET = path('M92 290Q96 70 180 78t82 190', N, 12) + ell(186, 280, 108, 24, N, N, 8) + turn(rect(176, 168, 150, 106, BROWN, 12, N, 9) + path('M176 202h96', N, 6), -14, 250, 220)
WALLET += path('M74 282q112 44 224 0l20 162H54Z', N, 10, T) + path('M456 206 366 196v76l90 22Z', N, 9, N) + path('M372 178q-30-14-58-2-36 2-34 18 4 14 36 10-40 4-36 20 4 14 40 8-34 8-28 22 6 12 36 6 30 10 52-6Z', N, 8, GREY)
MAN = path('M236 300v140h-18M292 300v140h18', N, 34) + path('M236 300v132M292 300v132', GREY, 18) + path('M202 152v112M326 152v112', N, 30) + circle(202, 280, 13, A, N, 6) + circle(326, 280, 13, A, N, 6)
MAN += path('M206 148q8-22 34-24h48q26 2 34 24v150H206Z', N, 8, N) + path('M246 124l18 46 18-46Z', P, 4, P) + path('M264 178v116', P, 5) + path('M214 170v118M314 170v118', P, 4) + circle(264, 92, 36, A, N, 8)
POOL_PHOTO = turn(rect(170, 210, 230, 200, P, 8, N, 9), -16, 285, 310) + turn(rect(190, 200, 230, 200, P, 8, N, 9), 11, 305, 300) + rect(186, 224, 248, 214, P, 8, N, 9) + rect(204, 242, 212, 150, SKY, 4, N, 6)
POOL_PHOTO += path('M204 336q18-16 35 0t35 0t35 0t36 0t36 0t35 0v56H204Z', N, 6, T) + path('M310 322v-50M280 324q-4-26-24-32M340 324q4-26 24-32', T, 12)
BILL = path('M306 90h146v346l-18-16-18 16-18-16-18 16-19-16-18 16-18-16-19 16Z', N, 9, P) + rect(350, 112, 58, 104, N, 10, N, 4) + rect(358, 124, 42, 70, T, 3, N, 2) + path('M330 252h98M330 288h98M330 324h64', T, 10) + num('€', 406, 396, 62, C)
CREPE = path('M340 402 452 386', N, 24) + ell(226, 404, 140, 36, GREY, N, 10) + ell(226, 398, 108, 20, N, N, 4) + turn(ell(232, 306, 124, 42, ORANGE, N, 9) + ell(232, 296, 124, 40, A, N, 8) + ''.join(ell(a, b, r, r * .5, BROWN, BROWN, 1) for a, b, r in ((170, 296, 11), (222, 280, 9), (244, 310, 14), (300, 292, 10), (196, 318, 7))), -9, 232, 300)
CREPE += path('M76 300q-14 24-4 48M392 250q22 24 12 56', C, 10)
HOME2 = path('M172 160 314 62l142 98Z', N, 10, C) + rect(192, 160, 244, 284, P, 4, N, 10) + rect(192, 302, 244, 142, SKY, 4, N, 10) + rect(284, 190, 62, 66, P, 4, N, 7) + path('M315 190v66M284 223h62', N, 5)
STOVE = rect(232, 298, 218, 148, P, 10, N, 9) + path('M232 338h218', N, 7) + ''.join(circle(262 + k * 52, 318, 8, C, N, 4) for k in range(4)) + rect(266, 358, 150, 68, N, 8, N, 4) + path('M272 246h130v28q0 20-20 20h-90q-20 0-20-20Z', N, 8, A) + path('M402 258h46', N, 13)
WET = path('M58 72h396', N, 16) + path('M240 78h180q4 30-34 30-20 20-52 6-40 18-58-6-38 0-36-30Z', N, 7, T) + put(drop, 268, 142, .9) + put(drop, 332, 168, .9) + put(drop, 386, 136, .9)
WETPHOTO = rect(74, 62, 222, 386, N, 28, N, 8) + rect(92, 92, 186, 300, P, 6, N, 4) + circle(185, 420, 12, P, N, 3) + path('M92 134h186', N, 10) + path('M116 138h138q2 30-28 30-18 20-44 4-32 16-44-6-26-2-22-28Z', N, 6, T) + put(drop, 138, 206, 1.1) + put(drop, 196, 262, 1.1)
RACK = path('M58 186h394M92 186v-30M418 186v-30', N, 12) + bag(98, 62, .92) + path('M262 176V130q0-26 26-26h92q24 0 24 26v46Z', N, 8, T) + path('M290 104q44 44 88 0M262 144h142', N, 7)
JUMP = ''.join(fig((x, y), (x, y + 46), (x, y + 112), [[(x - 34, y + 22), (x - 42, y - 26)], [(x + 34, y + 22), (x + 42, y - 26)]], [[(x - 28, y + 136), (x - 22, y + 172)], [(x + 28, y + 136), (x + 40, y + 168)]], 25, c, 13) for x, y, c in ((132, 190, A), (262, 112, T), (394, 172, C)))

PICTURES = {
    'fr-never-eaten-it-v1': (wrap(dial(140, 150, 48, 10) + arc_arrow(140, 150, 73, 30, 205, N, 11, 28) + circle(204, 196, 40, P, P, 2) + nope(166, 158, 78) + fc(365, 145, 78, 'open', 'flat', 'curious') + steam(256, 228, 1.1) +
        path('M66 350h30M416 350h30', N, 20) + path('M90 332h332q-4 116-100 116H190Q94 448 90 332Z', N, 10, T) + ell(256, 332, 166, 40, BROWN, N, 10) + STEW), 'A clock turned back with a red cross, a curious face and a steaming dish of stew.'),
    'fr-delicious-recipe-v1': (wrap(put(star, 66, 72, 1.1) + fc(158, 292, 100, 'happy', 'lick') + rect(290, 196, 158, 246, P, 14, N, 9) + pot(318, 216, .6) + path('M316 318h106M316 354h106M316 390h66', T, 10) + ask(368, 176, 140)),
        'A delighted face licking its lips, with a star, and a recipe card with a question mark.'),
    'fr-just-a-little-v1': (wrap(spoon(54, 176, 1.1) + plate_top(186, 274, 78) + path('M162 288q-6-26 18-28 10-16 26-2 22 4 10 30Z', N, 6, BROWN) + BELLY), 'A spoon, a plate with one tiny spoonful of food, and a person holding a very full stomach.'),
    'fr-cheese-too-v1': (wrap(fc(150, 160, 92, 'wide', 'o', 'raised') + num('?!', 350, 215, 170, C) + plus(96, 372, 30, 17) + CHEESE), 'An amazed face, a question mark and an exclamation mark, then a plus sign and a plate with two cheeses.'),
    'fr-wallet-stolen-v1': (wrap(WALLET + bang(402, 156, 130)), 'A gloved hand taking a brown wallet out of an open bag, and an exclamation mark.'),
    'fr-metro-hour-ago-v1': (wrap(put(metro, 62, 62, 1.36) + dial(346, 346, 76) + circle(346, 346, 45, P, P, 1) + num('1 h', 346, 366, 56, N) + arc_arrow(346, 346, 110, 20, 200, C, 15, 36)), 'A metro train, and a clock marked 1 h with an arrow going back around it.'),
    'fr-saw-nothing-v1': (wrap(nope(60, 60, 110) + group(path('M0 110Q160-60 320 110 160 280 0 110Z', N, 13, P) + circle(160, 110, 56, T, N, 11) + circle(160, 110, 20, N, N, 2), 96, 190) + path('M130 420 390 180', P, 34) + path('M130 420 390 180', C, 20)),
        'A red cross, and an eye crossed out.'),
    'fr-tall-man-black-jacket-v1': (wrap(ok(60, 60, 100) + MAN + arr(404, 250, 404, 66, C, 15, 36) + arr(404, 250, 404, 446, C, 15, 36)), 'A green check, and a tall man in a black jacket beside a height arrow.'),
    'fr-card-fifty-euros-v1': (wrap(put(card, 58, 62, 1.25) + plus(256, 264, 22, 15) + rect(188, 308, 264, 140, ORANGE, 12, N, 9) + rect(206, 326, 228, 104, 'none', 6, P, 5) + num('50 €', 320, 404, 76, P)), 'A bank card, a plus sign and a banknote marked 50 €.'),
    'fr-card-blocked-v1': (wrap(ok(60, 60, 100) + put(card, 62, 180, 1.6) + lock(302, 250, 1.15)), 'A green check, and a bank card with a closed padlock.'),
    'fr-copy-question-v1': (wrap(ok(60, 60, 110) + sheet(60, 226, 148, 214) + arr(226, 334, 284, 334, N, 14, 28) + sheet(304, 226, 148, 214) + ask(378, 198, 160)), 'A green check, a form, an arrow to a second identical form, and a question mark.'),
    'fr-cv23-ten-days-v1': (wrap(put(hourglass, 84, 70, 1.2) + cal(238, 62, 212, 190, num('10', 344, 222, 118)) + parcel(140, 294, 232, 150, True)), 'An hourglass, a calendar marked 10 and the dashed outline of a parcel: ten days of waiting.'),
    'fr-cv23-number-4207-v1': (wrap(ok(60, 60, 100) + parcel(176, 80, 220, 190) + num('42 07', 256, 424, 138, N)), 'A green check beside a parcel with the number 42 07.'),
    'fr-cv23-told-last-week-v1': (wrap(bubble(112, 104, 138, 92) + path('M138 138h86M138 166h56', T, 10) + arc_arrow(180, 160, 104, 60, -215, N, 13, 34) + cal(196, 286, 256, 162, ''.join(rect(212 + k * 33, 354, 24, 28, A, 4, N, 5) for k in range(7)) + arr(426, 416, 224, 416, C, 13, 26))),
        'A speech bubble with a repeat arrow, and a calendar pointing back one week.'),
    'fr-cv23-delivery-cost-v1': (wrap(van(64, 256, 1.15) + euro(176, 206, 180) + ask(336, 206, 180)), 'A delivery van with a parcel, a euro sign and a question mark.'),
    'fr-cv24-who-boat-v1': (wrap(ok(60, 60, 90) + ferry(58, 180, .98) + pers(360, 300, 1.1, A) + ask(402, 270, 170)), 'A green check, a ferry, and a person with a question mark.'),
    'fr-cv24-packing-list-v1': (wrap(put(checklist, 62, 68, 1.5) + put(mic_pencil, 290, 74, 1.25) + put(suitcase, 264, 262, 1.45)), 'A checklist with a pencil beside a travel suitcase.'),
    'fr-cv24-funny-which-day-v1': (wrap(fc(160, 166, 104, 'happy', 'laugh') + cal(240, 242, 210, 204, ask(345, 424, 140))), 'A laughing face, then a calendar with a question mark.'),
    'fr-cv25-wrong-dish-v1': (wrap(put(hand, 62, 62, .9) + plate_top(264, 318, 130) + path('M184 324q-8-58 62-64 88-12 102 42 6 50-54 70-100 22-110-48Z', N, 9, BROWN) + path('M222 304l46 44m-14-62 50 46m-8-58 34 30', DARK, 9) + nope(348, 62, 104)),
        'A raised hand, a plate with a steak and a red cross: not what was ordered.'),
    'fr-cv25-two-fish-chicken-v1': (wrap(plate_top(152, 156, 93) + fish(82, 115, .93) + plate_top(360, 156, 93) + fish(290, 115, .93) + put(chickenleg, 130, 268, 1.25)), 'Two plates with fish and one plate with chicken.'),
    'fr-cv25-forty-minutes-v1': (wrap(dial(158, 158, 98, 0, 40, 240) + num('40', 364, 208, 150, N) + plate_top(256, 366, 78) + cutlery(146, 370, 300)), 'A clock with forty minutes coloured in, the number 40 and an empty plate.'),
    'fr-cv25-kitchen-quick-v1': (wrap(hat(64, 68, 1.05) + ask(366, 206, 180) + steam(216, 236, .9) + pot(142, 296, 1.2) + path('M60 330h54M76 366h40M60 402h54', N, 12) + arr(380, 366, 446, 366, C, 16, 34)), 'A chef’s hat, a question mark, and a steaming pot rushing along.'),
    'fr-cv25-no-alcohol-v1': (wrap(heart(120, 112, .85) + wine(240, 100, 1.6) + crossed(226, 146, 220, 230, 18, 8)), 'A heart, and a glass of wine crossed out.'),
    'fr-cv25-courage-v1': (wrap(fc(140, 146, 84) + flex(212, 222, 1.18) + put(sparkle, 300, 90, 1.3) + put(sparkle, 392, 140, 1.3)), 'A smiling face and a flexed arm: with pleasure, and stay strong.'),
    'fr-cv26-fell-in-pool-v1': (wrap(water(334, 112) + path('M380 400V270q0-24 24-24M434 400V270M380 310h54M380 352h54', N, 11) + fig((214, 284), (218, 228), (240, 150), [[(162, 232), (136, 276)], [(270, 250), (296, 292)]], [[(202, 112), (212, 62)], [(286, 118), (322, 84)]], 30, T, 15) +
        put(drop, 92, 206, .8) + put(drop, 312, 190, .8) + put(drop, 70, 270, .7) + bang(414, 190, 150)), 'A person falling headfirst into a swimming pool, and an exclamation mark.'),
    'fr-cv26-danced-slipped-v1': (wrap(put(music_notes, 60, 68, .85) + fig((130, 206), (128, 252), (128, 316), [[(88, 230), (78, 188)], [(172, 244), (190, 206)]], [[(110, 354), (120, 394)], [(166, 346), (148, 382)]], 25, T, 12) + arr(230, 150, 288, 150, C, 14, 28) +
        fig((412, 222), (386, 254), (330, 310), [[(348, 220), (330, 184)], [(424, 284), (450, 258)]], [[(284, 312), (246, 290)], [(318, 352), (278, 386)]], 27, T, 12) + path('M196 366h34M206 386h32', C, 8) + path('M58 446V404h232v42Z', N, 9, P) + path('M308 412q18-18 36 0t36 0t36 0t36 0M308 440q18-18 36 0t36 0t36 0t36 0', T, 10)),
        'A person dancing with a music note, then slipping at the edge of the pool.'),
    'fr-cv26-all-jumped-v1': (wrap(ok(58, 58, 76) + water(376, 74) + JUMP + put(drop, 190, 304, .8) + put(drop, 318, 300, .8)), 'A green check, and three people jumping into the pool together.'),
    'fr-cv26-worried-face-v1': (wrap(fc(206, 276, 142, 'wide', 'wavy', 'worried') + put(drop, 328, 92, 1.5) + bang(414, 400, 220)), 'A worried face with a drop of sweat and an exclamation mark.'),
    'fr-cv26-shouted-came-v1': (wrap(num('1', 84, 186, 104, N) + fc(206, 152, 78, 'open', 'shout', 'angry') + bubble(310, 78, 140, 112) + bang(380, 170, 100) + num('2', 84, 416, 104, N) + pers(134, 298, 1.1, A) + pers(224, 298, 1.1, C) + arr(330, 374, 366, 374, N, 13, 24) + put(music_notes, 380, 318, .72)),
        '1: an angry face shouting. 2: two people walking towards the music.'),
    'fr-cv26-loved-photos-v1': (wrap(heart(128, 126, 1.1) + POOL_PHOTO), 'A heart and a small pile of photos, the top one of a pool with a splash.'),
    'fr-cv26-lips-sealed-v1': (wrap(fc(212, 300, 148, 'open', 'zip') + nope(348, 62, 108)), 'A red cross and a face with a zipped mouth: the secret is kept.'),
    'fr-cv27-passport-phone-bill-v1': (wrap(put(passport, 60, 146, 1.4) + plus(264, 258, 22, 15) + BILL), 'A passport, a plus sign and a bill with a phone and a euro sign on it.'),
    'fr-cv27-two-thousand-v1': (wrap(put(money, 62, 84, 1.25) + cal(322, 76, 128, 138, ''.join(rect(340 + i * 34, 136 + j * 34, 22, 20, A, 3, N, 4) for i in range(3) for j in range(2))) + num('2 000 €', 256, 384, 112, N)), 'Banknotes, a calendar month and the amount 2 000 €.'),
    'fr-cv27-no-overdraft-v1': (wrap(overdraft(64, 112, 1.0, N) + crossed(60, 212, 196, 158, 14, 7) + shield(284, 152, 1.12)), 'Coins sinking below a zero line, crossed out, beside a shield with a check.'),
    'fr-cv27-overdraft-cost-v1': (wrap(overdraft(64, 110, 1.1) + euro(368, 222, 180) + ask(368, 436, 200)), 'Coins sinking below a zero line, with a euro sign and a question mark.'),
    'fr-cv28-stairs-breathless-v1': (wrap(path('M58 448V404h79v-46h79v-46h79v-46h79v-46h79V448Z', N, 10, A) + fig((300, 138), (256, 160), (206, 214), [[(262, 214), (272, 250)]], [[(250, 246), (228, 300), (248, 300)], [(272, 252), (262, 300), (284, 300)]], 33, T, 15) +
        path('M352 138h34M348 164l30 16M348 112l30-16', T, 11) + put(drop, 238, 66, .75) + put(drop, 180, 92, .75)), 'A person bent over and out of breath, halfway up a staircase.'),
    'fr-cv28-no-time-run-v1': (wrap(put(runner, 60, 70, 1.75) + dial(354, 342, 94) + crossed(276, 264, 156, 156, 18)), 'A running figure, and a clock crossed out: no time to train.'),
    'fr-cv28-knee-hurts-v1': (wrap(put(knee, 92, 88, 2.2) + ask(390, 436, 180)), 'A knee with red pain marks and a question mark.'),
    'fr-cv28-pancake-v1': (wrap(fc(158, 146, 88, 'happy', 'lick') + heart(346, 128, .9) + CREPE), 'A face licking its lips, a heart, and a pancake tossed over a frying pan.'),
    'fr-cv28-start-gently-v1': (wrap(ok(60, 60, 110) + num('1', 226, 158, 130, N) + put(runner, 282, 178, 1.45) + put(snail, 60, 320, .95) + path('M58 436h396', N, 9)), 'A green check, the number 1, and a runner with a snail behind.'),
    'fr-cv28-six-evening-v1': (wrap(dial(170, 180, 108, 6) + put(moon, 338, 66, .95) + put(sparkle, 304, 66, .7) + put(sparkle, 312, 148, .7) + path('M184 410a88 88 0 0 1 176 0Z', N, 9, A) + path('M58 412h396', N, 11) + arr(410, 268, 410, 372, C, 15, 34)), 'A clock at six, the moon and stars, and the sun going down.'),
    'fr-cv29-downstairs-neighbour-v1': (wrap(put(moon, 62, 62, .8) + HOME2 + put(wave, 252, 324, 1.0) + arr(62, 376, 160, 376, C, 18, 40)), 'The moon, and a building where an arrow points to a person waving on the lower floor.'),
    'fr-cv29-leak-v1': (wrap(ok(60, 60, 96) + pipe(72, 160, 1.25) + put(drop, 210, 290, 1.0) + put(drop, 150, 330, .9) + put(drop, 210, 384, .9) + bang(414, 300, 220)), 'A green check, a dripping pipe and an exclamation mark.'),
    'fr-cv29-water-kitchen-v1': (wrap(WET + STOVE + put(eye, 58, 236, .95) + arr(72, 372, 190, 372, C, 17, 38)), 'Water dripping from the ceiling onto a kitchen stove, an eye and an arrow: come and see.'),
    'fr-cv29-photo-phone-v1': (wrap(WETPHOTO + camera(320, 184, .92)), 'A phone showing a photo of a wet, dripping ceiling, and a camera.'),
    'fr-cv29-sing-softly-v1': (wrap(heart(112, 104, .72) + fc(158, 320, 100, 'happy', 'sing') + put(music_notes, 196, 70, .95) + speaker1(322, 130, .95) + path('M418 166q16 26 0 52', C, 11) + arr(384, 296, 384, 436, C, 18, 42)), 'A heart, a singing face with a music note, and a speaker with the volume turned down.'),
    'fr-cv30-job-offer-v1': (wrap(bubble(60, 64, 236, 190) + bag(96, 92, 1.05) + put(star, 318, 76, 1.2) + arr(84, 376, 226, 376, N, 16, 36) + put(town, 270, 318, .98) + pin(318, 198, .86)), 'A briefcase in a speech bubble with a star, and an arrow to another town with a map pin.'),
    'fr-cv30-what-would-you-do-v1': (wrap(path('M130 260v-70', N, 15) + arr(130, 190, 76, 120, N, 15, 34) + arr(130, 190, 184, 120, N, 15, 34) + put(shrug, 58, 278, 1.15) + bubble(242, 82, 180, 140) + ask(332, 200, 130) + pers(340, 292, 1.28, C)), 'A person shrugging where two ways part, and a question to a friend.'),
    'fr-cv30-better-work-there-v1': (wrap(pin(62, 274, 1.0) + arr(166, 346, 212, 346, N, 14, 28) + bag(236, 262, 1.5) + put(star, 238, 92, 1.5) + arr(412, 230, 412, 72, T, 22, 50)), 'A map pin, and a briefcase with a star and an upward arrow.'),
    'fr-cv30-idea-afraid-mistake-v1': (wrap(put(bulb, 62, 74, .98) + cloud_box(208, 62, .95) + arr(252, 150, 330, 150, N, 13, 28) + path('M366 126l46 46m0-46-46 46', C, 15) + circle(328, 226, 10, P, N, 6) + fc(236, 352, 94, 'wide', 'wavy', 'worried')), 'A light bulb for a good idea, and a worried face thinking of a wrong turning.'),
    'fr-cv31-laptop-stolen-train-v1': (wrap(ok(60, 60, 96) + lap(58, 232, 1.08) + crossed(86, 238, 172, 148, 14, 7) + trainfront(308, 150, .9)), 'A green check, a laptop crossed out and a train.'),
    'fr-cv31-woke-before-stop-v1': (wrap(fc(132, 158, 74, 'asleep', 'flat') + zed(190, 62, .9) + zed(232, 56, .6) + arr(230, 160, 276, 160, N, 13, 24) + fc(376, 158, 74, 'wide', 'o', 'raised') + put(train, 60, 289, .82) + pin(344, 260, 1.0) + path('M60 420h392', N, 11) + circle(389, 420, 15, C, N, 7)),
        'A sleeping face, then a wide-awake face, and a train just before the next stop.'),
    'fr-cv31-bag-above-v1': (wrap(RACK + seat(98, 224, 20, .82) + arr(366, 380, 366, 226, C, 18, 42)), 'A person in a train seat, and an arrow up to the rack with a bag and a folded jacket.'),
    'fr-cv31-bag-under-v1': (wrap(seat(90, 62, 120, 1.02) + bag(114, 330, .78) + arr(398, 170, 398, 330, C, 18, 42) + path('M58 440h396', N, 10)), 'A person in a train seat, with a bag under the seat and an arrow down.'),
    'fr-cv31-only-laptop-v1': (wrap(nope(60, 60, 110) + lap(64, 214, 1.4) + num('1', 408, 190, 160, N)), 'A red cross, then one laptop and the number 1.'),
    'fr-cv31-grey-cat-sticker-v1': (wrap(rect(62, 108, 388, 268, GREY, 26, N, 12) + path('M54 392h404l-18 26H72Z', N, 9, GREY) + circle(256, 242, 98, P, N, 8) + put(cat, 182, 180, 1.2)), 'A grey laptop with a cat sticker on its lid.'),
    'fr-cv31-hope-find-v1': (wrap(lap(62, 232, 1.3) + circle(226, 250, 74, SKY, N, 14) + path('M280 304l76 80', N, 28) + path('M284 308l70 74', A, 12) + put(clover, 326, 64, 1.05)), 'A laptop with a magnifying glass, and a four-leaf clover for hope.'),
    'fr-cv32-everyone-forgot-v1': (wrap(nope(60, 60, 100) + fc(150, 344, 94, 'open', 'sad', 'worried') + cloud_box(194, 66, 1.02) + choc(262, 84, .72, A, P) + crossed(252, 104, 144, 96, 11, 6) + circle(268, 246, 13, P, N, 7) + circle(244, 274, 8, P, N, 6)), 'A red cross, a sad face, and a birthday cake crossed out in a thought bubble.'),
    'fr-cv32-order-choc-cake-v1': (wrap(put(nextday_cal, 62, 68, 1.25) + ask(372, 210, 190) + choc(236, 232, 1.2)), 'A calendar pointing to the next day, a chocolate cake and a question mark.'),
    'fr-cv32-twenty-furniture-v1': (wrap(num('20', 132, 200, 140, N) + pers(220, 118, .68, A) + pers(284, 118, .68, C) + pers(348, 118, .68, T) + bang(438, 200, 130) + put(sofa, 122, 300, .76) + put(table, 294, 322, .58) + arr(100, 350, 60, 350, C, 14, 24) + arr(424, 350, 458, 350, C, 14, 24)), 'The number 20 with a group of people and an exclamation mark, and a sofa and a table being pushed apart.'),
}
