"""French conversation pictures, part 3 (cv32-cv45). Render: python tools/french/build_art.py part3"""
import math
from art_kit import *

G, K = '#9aa3b2', '#3b6fd8'   # grey and ink blue, both used in the earlier pictures
# what each reused icon covers at scale 1: x, y, width, height
BOX = {'bike': (4, 24, 162, 86), 'car': (10, 14, 190, 98), 'heart': (-69, -44, 139, 104), 'old_town': (-6, 0, 190, 170), 'town': (0, 20, 170, 130),
       'farmhouse': (0, 10, 180, 160), 'envelope': (0, 0, 180, 120), 'pill': (0, 0, 120, 52), 'plane': (-4, 10, 184, 102), 'bulb': (-4, -32, 128, 176),
       'moon': (-2, 0, 112, 120), 'sun': (-14, -14, 128, 128), 'star': (0, 0, 80, 78), 'phone': (0, 0, 110, 190), 'hourglass': (0, 0, 96, 150),
       'bee': (30, -8, 90, 98), 'honey': (4, 0, 102, 118), 'microphone': (10, 0, 100, 160), 'gavel': (0, 0, 148, 142), 'rain': (4, -2, 118, 100),
       'eye': (0, 15, 140, 70), 'handshake': (4, 4, 152, 100), 'sunset': (-20, -14, 160, 94), 'drop': (0, 0, 40, 64), 'coins': (2, 18, 106, 100), 'glass': (0, 0, 70, 142)}


def put(name, x, y, w=None, h=None, **k):
    """A reused icon with its visible top left at x, y and the given width or height."""
    bx, by, bw, bh = BOX[name]
    s = w / bw if w else h / bh
    return globals()[name](round(x - bx * s, 1), round(y - by * s, 1), round(s, 3), **k)


def turn(body, a, x, y): return f'<g transform="rotate({a} {x} {y})">{body}</g>'
def oval(x, y, rx, ry, fill=P, stroke=N, sw=8): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def ok(x, y, r): return circle(x, y, r, P, T, 10) + path(f'M{x - r * .48:.1f} {y + r * .04:.1f}l{r * .34:.1f} {r * .36:.1f} {r * .62:.1f}-{r * .72:.1f}', T, 12)
def bad(x, y, r): return circle(x, y, r, P, C, 10) + path(f'M{x - r * .4:.1f} {y - r * .4:.1f}l{r * .8:.1f} {r * .8:.1f}m0-{r * .8:.1f}l-{r * .8:.1f} {r * .8:.1f}', C, 12)
def big(t, x, y, size, c=C, sw=4): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial" font-size="{size}" font-weight="700" fill="{c}" stroke="{N}" stroke-width="{sw}">{t}</text>'
def ask(x, y, size=170): return big('?', x, y, size, A, 5)
def out(x, y, w, h, sw=15): return path(f'M{x} {y}l{w} {h}M{x + w} {y}l{-w} {h}', C, sw)


def fig(x, y, h, c=T):   # the plain person; width = h * .7
    s = h / 112
    return group(person(c), round(x - 9 * s, 1), round(y - 8 * s, 1), round(s, 3))


def go(x1, y1, x2, y2, c=N, sw=11, head=22):
    a = math.atan2(y2 - y1, x2 - x1)
    (p, r), (u, v) = [(x2 - head * math.cos(a + d), y2 - head * math.sin(a + d)) for d in (.7, -.7)]
    return path(f'M{x1} {y1}L{x2} {y2}M{p:.1f} {r:.1f}L{x2} {y2} {u:.1f} {v:.1f}', c, sw)


def say(x, y, w, h, right=False):   # speech bubble, tail lower left or lower right
    tail = f'M{x + w - 72} {y + h}l44 32-12-32' if right else f'M{x + 72} {y + h}l-44 32 12-32'
    a = x + w - 68 if right else x + 46
    return rect(x, y, w, h, P, 28, N, 9) + path(tail, N, 9, P) + path(f'M{a} {y + h}h20', P, 11)


def face(x, y, r, eyes='dot', mouth='smile', fill=A, cheeks=None):
    e = ''
    for k in (-1, 1):
        c = k * 25
        e += {'dot': circle(c, -14, 6, N, N, 3), 'shut': path(f'M{c - 13} -16q13 12 26 0', N, 8), 'laugh': path(f'M{c - 13} -8q13-20 26 0', N, 8),
              'tired': path(f'M{c - 14} -10h28M{c - 13} 0q13 9 26 0M{c - 14 * k} -38l{30 * k} 10', N, 7), 'worry': circle(c, -8, 6, N, N, 3) + path(f'M{c - 12 * k} -38l{28 * k} 11', N, 7),
              'dizzy': path(f'M{c - 9} -23l18 18m0-18-18 18', N, 7), 'sick': path(f'M{c + 10 * k} -24l{-20 * k} 10 {20 * k} 10', N, 7)}[eyes]
        if cheeks: e += circle(k * 46, 14, 11, cheeks, cheeks, 1)
    e += {'smile': path('M-30 16q30 36 60 0', N, 8), 'sad': path('M-24 38q24-26 48 0', N, 8), 'wave': path('M-34 34q11-18 22 0t22 0 22 0', N, 8), 'blow': oval(14, 28, 9, 9, N, N, 2),
          'laugh': path('M-34 12h68q-4 40-34 40t-34-40Z', N, 7, C), 'tipsy': path('M-28 22q14 22 30 8t28-12', N, 8)}[mouth]
    return group(circle(0, 0, 70, fill, N, 8) + e, x, y, round(r / 72, 3))


def rewind(x, y, r):   # a clock with the arrow of time running back round it
    at = lambda d: (x + r * math.cos(math.radians(d)), y + r * math.sin(math.radians(d)))
    (a, b), (c, d) = at(150), at(205)
    body = circle(x, y, r * .7, P, N, 8) + path(f'M{x} {y - r * .42:.1f}V{y}h{r * .3:.1f}', N, 9)
    return body + path(f'M{a:.1f} {b:.1f}A{r} {r} 0 1 0 {c:.1f} {d:.1f}', T, 12) + path(f'M{c - r * .16:.1f} {d - r * .44:.1f}L{c:.1f} {d:.1f} {c + r * .42:.1f} {d - r * .16:.1f}', T, 12)


def sound(x, y, s, n):   # loudspeaker with n waves
    b = path('M0 34h28l42-34v120L28 86H0Z', N, 9, T)
    return group(b + ''.join(path(f'M{92 + k * 24} {36 - k * 16}q{16 + k * 7} {24 + k * 16} 0 {48 + k * 32}', C, 10) for k in range(n)), x, y, s)


def cal(x, y, w, h, body=''):   # an empty calendar page
    return rect(x, y, w, h, P, 14, N, 9) + path(f'M{x} {y + 14}q0-14 14-14h{w - 28}q14 0 14 14v{h * .2 - 14:.0f}H{x}Z', N, 9, T) + path(f'M{x + w * .27:.0f} {y - 14}v28M{x + w * .73:.0f} {y - 14}v28', N, 10) + body


def boiler(x, y, s, fill=P, flame=True, dead=False):
    b = path('M36 164v34M94 164v34', N, 12) + rect(0, 0, 130, 166, fill, 14, N, 9) + circle(65, 34, 15, P, N, 6) + path('M65 34l8-8', N, 5) + rect(32, 66, 66, 78, P, 10, N, 7)
    if flame: b += path('M65 78c16 18 24 26 24 38a24 22 0 0 1-48 0c0-10 6-14 10-20 4 6 6 8 8 8 4-8 2-16 6-26Z', N, 5, G if dead else K)
    return group(b, x, y, s)


def jarful(x, y, s):   # a money jar with coins in it
    b = path('M14 30Q0 40 0 60v94q0 18 18 18h104q18 0 18-18V60q0-20-14-30Z', N, 9, P) + rect(8, 8, 124, 24, T, 8, N, 8)
    return group(b + ''.join(circle(a, c, 17, A, N, 6) for a, c in ((34, 146), (70, 146), (106, 146), (52, 118), (88, 118))), x, y, s)


def thumb(x, y, s):
    b = path('M50 76q32-28 30-62 2-14 16-10 18 6 16 34l-6 28h40q18 2 16 18t-14 16q8 12-4 24 4 14-10 20 0 18-22 18H70L50 152Z', N, 9, A) + path('M132 100h-24M128 124h-20M118 144h-12', N, 6)
    return group(b + rect(4, 66, 46, 92, T, 8, N, 9), x, y, s)


def folders(x, y, w, n, h):   # work folders in a pile
    c = (T, A, C, P)
    return ''.join(rect(x + (k % 2) * 12, y + k * h, w - 12, h, c[k % 4], 8, N, 9) + path(f'M{x + (k % 2) * 12 + 22} {y + k * h + h // 2}h{w * .3:.0f}', N, 7) for k in range(n))


def store(x, y, w, h):   # small shop with a striped awning
    a, u = h * .3, w / 5
    b = rect(x + w * .06, y + a * .5, w * .88, h - a * .5, P, 4, N, 9) + rect(x + w * .16, y + h * .52, w * .36, h * .28, T, 4, N, 7) + rect(x + w * .62, y + h * .52, w * .22, h * .48, A, 4, N, 7)
    return b + ''.join(path(f'M{x + k * u:.1f} {y}h{u:.1f}v{a:.1f}a{u / 2:.1f} {u / 2:.1f} 0 0 1-{u:.1f} 0Z', N, 7, P if k % 2 else C) for k in range(5))


def pin(x, y, s, body=''):   # map pin with its point at x, y
    return group(path('M0 0C-34-40-50-62-50-88a50 50 0 0 1 100 0C50-62 34-40 0 0Z', N, 9, C) + (body or circle(0, -88, 18, P, N, 7)), x, y, s)


def marquee(x, y, w, h, inside=''):   # garden party tent
    t, m, u = y + h * .46, x + w / 2, w / 6
    b = path(f'M{x + w * .06:.0f} {t:.0f}V{y + h}M{x + w * .94:.0f} {t:.0f}V{y + h}', N, 11) + inside
    b += path(f'M{m} {y}Q{x + w * .62:.0f} {y + h * .32:.0f} {x + w} {t:.0f}H{x}Q{x + w * .38:.0f} {y + h * .32:.0f} {m} {y}Z', N, 9, A)
    b += ''.join(path(f'M{x + k * u:.1f} {t:.0f}h{u:.1f}v8a{u / 2:.1f} {u / 2.4:.1f} 0 0 1-{u:.1f} 0Z', N, 7, P if k % 2 else A) for k in range(6))
    return b + path(f'M{m} {y}v-28', N, 8) + path(f'M{m} {y - 28}l34 11-34 11Z', N, 5, C)


def palm(x, y, s, body=''):   # an open hand, palm to us; about 232 x 290; drawn twice so only the outside has an outline
    def shapes(c, w):
        b = turn(rect(24, 136, 46, 130, c, 23, c, w), -34, 54, 256) + path('M44 156h176v70q0 62-66 62h-44q-66 0-66-62Z', c, w, c)
        return b + ''.join(turn(rect(a, d, 38, 160, c, 19, c, w), r, a + 19, 190) for a, d, r in ((46, 40, -9), (91, 12, -2), (136, 20, 5), (180, 60, 13)))
    return group(shapes(N, 20) + shapes(A, 1) + body, x, y, s)


def plateful(x, y, r, food=''): return circle(x, y, r, P, N, 9) + circle(x, y, round(r * .68), P, N, 6) + food
def fork2(x, y, h): return path(f'M{x} {y}v{h}M{x - 16} {y}v{h * .2:.0f}q0 18 16 18t16-18v-{h * .2:.0f}', N, 9)
def knife2(x, y, h): return path(f'M{x} {y + h}v-{h}q-24 {h * .2:.0f}-20 {h * .52:.0f}h20', N, 9, P)
def steam(x, y, n=3, g=34): return ''.join(path(f'M{x + k * g} {y}q-14-15 0-30t0-30', T, 9) for k in range(n))


def meal(x, y, w):   # a plate of food from the side; x, y = left end of the rim
    b = path('M22 0Q28-46 60-40 78-66 100-42 136-50 138 0Z', N, 8, C) + circle(62, -18, 8, T, N, 4) + circle(98, -22, 8, T, N, 4)
    return group(b + path('M0 0h160Q148 32 112 32H48Q12 32 0 0Z', N, 9, P), x, y, round(w / 160, 3))


def island(x, y, w):   # about 0.9 high
    b = path('M14 98q8-30 34-40L78 4l34 46q28 10 34 48Z', N, 9, T) + path('M62 32 78 4l17 24-11 8-8-8Z', N, 6, P) + path('M0 100q26-24 80-22t80 22Z', N, 8, A)
    return group(b + path('M0 118q20-18 40 0t40 0 40 0 40 0M0 138q20-18 40 0t40 0 40 0 40 0', K, 9), x, y, round(w / 160, 3))


def pear(x, y, s):   # cut lengthwise, the halves apart
    half = path('M0 20C-30 20-34 46-38 78-44 112-78 124-78 172c0 46 36 66 78 66Z', N, 10, A) + path('M-9 40c-12 6-12 26-16 46-6 34-36 46-36 80 0 30 22 50 52 54Z', P, 2, P) + path('M-10 138q-24 14-16 42 16-4 16-16Z', N, 5, N)
    left = turn(half + path('M0 20q-2-18 8-34', N, 10), -7, 0, 130)
    right = turn(f'<g transform="scale(-1 1)">{half}</g>' + path('M2 10q10-34 46-24-10 30-46 24Z', N, 7, T), 7, 0, 130)
    return group(group(left, -22, 0) + group(right, 22, 0), x, y, s)


def broken_heart(x, y, s):
    b = path('M0 -70C-40-130-150-108-150-16-150 70-40 130 0 170 40 130 150 70 150-16 150-108 40-130 0-70Z', N, 10, C) + path('M0-70l-22 44 40 34-36 44 30 34-12 84', N, 10)
    band = rect(-96, 0, 192, 62, A, 31, N, 9) + rect(-32, 4, 64, 54, P, 4, N, 5) + ''.join(circle(a, c, 3, N, N, 1) for a in (-68, -50, 50, 68) for c in (22, 40))
    return group(b + turn(band, -16, 0, 30), x, y, s)


def one_hair(x, y):   # the top of a bald head with a single curly hair; x, y = the middle of its base
    b = path(f'M{x - 62} {y}a62 66 0 0 1 124 0Z', N, 9, A) + circle(x - 22, y - 22, 5, N, N, 3) + circle(x + 22, y - 22, 5, N, N, 3)
    return b + path(f'M{x} {y - 66}c-8-30 8-44 26-40s16 30-4 26-16-40 12-46 40 6 46-4', '#8a5a33', 10)


def horse(x, y, s):   # horse head and neck, looking left; about 220 x 258
    b = path('M70 258C76 206 92 184 96 160 78 176 56 176 44 190 30 206 4 196 2 176 0 160 18 148 30 128 44 102 50 72 84 52L88 14 116 42C176 48 214 110 214 258Z', N, 10, '#b9773f')
    b += path('M116 42c14-16 30-16 40-8 40 24 70 100 64 224h-36C194 170 170 90 116 42Z', N, 9, N) + circle(78, 94, 8, N, N, 2) + circle(20, 172, 5, N, N, 2) + path('M34 190q12-4 18-14', N, 7)
    return group(b, x, y, s)


def gi(x, y, w):   # judo jacket with a black belt; 244 x 260 at scale 1
    b = path('M84 0 42 22 0 150l44 18 22-54v146h112V114l22 54 44-18L202 22 160 0Z', N, 10, P) + path('M92 0h60l-30 62Z', N, 7, A) + path('M86 0q-2 70 76 150M158 0q2 70-76 150', N, 10)
    return group(b + rect(62, 146, 120, 28, N, 4, N, 6) + path('M112 168 90 226M132 168l22 58', N, 18) + rect(106, 142, 32, 36, N, 6, P, 4), x, y, round(w / 244, 3))


def sheet(x, y, w, h, lines=0, c=T): return rect(x, y, w, h, P, 10, N, 9) + ''.join(path(f'M{x + w * .18:.0f} {y + h * (.2 + k * .19):.0f}h{w * (.64 if k < lines - 1 else .4):.0f}', c, 9) for k in range(lines))


def van(x, y, s):
    b = path('M0 0h150v112H0ZM150 34h46l38 40v38h-84Z', N, 9, T) + path('M164 48h26l24 28h-50Z', N, 6, P) + circle(48, 114, 22, P, N, 9) + circle(188, 114, 22, P, N, 9)
    return group(b + rect(42, 20, 62, 56, A, 4, N, 7) + path('M73 20v24M42 44h62', N, 5), x, y, s)


def minibus(x, y, s):
    b = path('M0 30Q0 0 30 0h190q30 0 48 36l22 44q8 10 8 26v30H0Z', N, 10, A) + path('M20 24h60v48H20ZM96 24h60v48H96ZM172 24h44q14 0 24 18l16 30h-84Z', N, 8, P)
    b += path('M108 72q0-20 18-20t18 20Z', N, 5, C) + circle(126, 43, 9, A, N, 5)
    return group(b + path('M0 100h296', N, 7) + circle(66, 136, 28, P, N, 10) + circle(226, 136, 28, P, N, 10), x, y, s)


def lens(x, y, r, deg=45, body=''):   # magnifying glass, handle towards deg
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return path(f'M{x + c * r:.0f} {y + s * r:.0f}L{x + c * r * 1.85:.0f} {y + s * r * 1.85:.0f}', N, 26) + path(f'M{x + c * r * 1.3:.0f} {y + s * r * 1.3:.0f}L{x + c * r * 1.83:.0f} {y + s * r * 1.83:.0f}', A, 10) + circle(x, y, r, P, N, 13) + body


def lying(x, y, w, c):   # a person asleep under a blanket, head left
    return circle(x + 30, y - 26, 27, A, N, 8) + path(f'M{x + 12} {y - 28}q8 8 16 0m6 0q8 8 16 0', N, 5) + path(f'M{x + 64} {y}v-34q0-18 20-18h{w - 110}q26 0 26 26v26Z', N, 9, c)


def cheek_kiss():   # the left one puts its lips on the cheek of the right one
    coat = lambda x, c: path(f'M{x - 74} 450v-36q0-62 74-62t74 62v36Z', N, 10, c)
    b = coat(174, T) + coat(336, C) + circle(170, 260, 78, A, N, 10) + circle(340, 268, 78, A, N, 10) + path('M188 246q15 13 30 0M334 256q14 13 28 0M380 256q11 12 22 0M346 300q22 18 42 0', N, 8) + circle(190, 290, 13, C, C, 1)
    return b + path('M248 270q22-8 24 8-2 8-10 9 12 2 10 12-4 14-24 7Z', N, 7, C) + path('M290 262l18-10M294 284h20M290 306l18 10', C, 8)


TOWERS = (rect(296, 130, 50, 160, P, 4, N, 9) + rect(392, 100, 54, 190, P, 4, N, 9) + rect(340, 62, 56, 228, T, 4, N, 9)
          + ''.join(path(f'M{x} {y}h18', c, 8) for x, c, ys in ((309, T, (160, 190, 220, 250)), (359, P, (94, 126, 158, 190, 222, 254)), (410, T, (134, 166, 198, 230, 260))) for y in ys) + path('M284 290h168', N, 9))
TRIAL = circle(158, 158, 92, P, C, 17) + put('car', 94, 122, w=128) + path('M94 94l128 128', C, 15)
SHIELD = path('M256 58q34 24 66 22 4 74-66 102-70-28-66-102 32 2 66-22Z', N, 9, P) + path('M226 116l22 24 42-46', T, 13)
BEEKEEPER = (path('M66 450v-22q0-62 100-62t100 62v22Z', N, 10, P) + path('M78 190v150q0 34 88 34t88-34V190Z', N, 8, '#d8f1ef') + circle(166, 264, 66, A, N, 8) + circle(142, 250, 7, N, N, 2) + circle(190, 250, 7, N, N, 2)
             + path('M146 308q20-16 40 0', N, 7) + circle(166, 276, 14, C, N, 5) + ''.join(circle(a, b, 7, C, C, 1) for a, b in ((120, 276), (134, 296), (212, 276), (198, 296), (126, 226), (206, 226)))
             + path('M100 200v160M232 200v160M80 240h26M226 240h26M80 290h16M236 290h16M82 338h44M206 338h44', N, 4) + path('M116 178q0-84 50-84t50 84Z', N, 9, A) + oval(166, 184, 106, 22, A, N, 9))
MEDIATOR = (path('M176 274v-34q0-80 80-80t80 80v34Z', N, 10, N) + circle(256, 112, 46, A, N, 10) + path('M256 238v206M212 444h88M190 246h132', N, 21) + path('M256 238v206M212 444h88M190 246h132', A, 8)
            + path('M190 250l-26 94h52ZM322 250l-26 94h52Z', N, 7, P) + path('M162 344h56q-4 24-28 24t-28-24ZM294 344h56q-4 24-28 24t-28-24Z', N, 7, A))
LONG_CLOCK = group(circle(340, 336, 108, P, N, 12) + f'<path d="M340 336V236A100 100 0 1 1 253.4 386Z" fill="{C}"/>' + ''.join(circle(round(340 + 86 * math.sin(k * math.pi / 6)), round(336 - 86 * math.cos(k * math.pi / 6)), 5, N, N, 1) for k in range(12))
              + path('M340 336V252M340 336l-62 36', N, 12) + circle(340, 336, 9, N, N, 2), 6, 6, 1)
CHEST_HAND = (path('M232 450v-96q0-106 108-106t108 106v96Z', N, 11, T) + circle(340, 156, 78, A, N, 11) + circle(314, 148, 8, N, N, 2) + circle(366, 148, 8, N, N, 2) + path('M318 188h44', N, 9)
              + path('M408 350l8 60-92-42', N, 46) + path('M408 350l8 60-92-42', T, 27) + turn(rect(266, 336, 74, 46, A, 22, N, 9) + path('M284 352h18M280 366h18', N, 5), 22, 303, 359))


def biscuit(x, y): return circle(x, y, 50, '#e8a23a', N, 9) + ''.join(circle(x + a, y + b, 7, '#5a3825', '#5a3825', 1) for a, b in ((-20, -14), (12, -22), (22, 10), (-8, 16)))


PICTURES = {
    'fr-cv32-chip-in-island-v1': (wrap(fig(62, 62, 92) + fig(140, 62, 92, C) + fig(218, 62, 92, A) + ''.join(circle(x, 190, 19, A, N, 7) for x in (94, 172, 250)) + path('M112 220l20 22M172 222v18M232 220l-20 22', N, 9) + jarful(96, 262, 1.08)
        + go(260, 370, 294, 370) + island(308, 296, 142) + ask(390, 230, 170)), 'Three people each put a coin into a jar, with an arrow to an island and a question mark.'),
    'fr-cv33-quieter-town-v1': (wrap(put('heart', 78, 66, w=116) + put('town', 62, 190, w=150) + sound(82, 344, .85, 1) + path('M262 356l-40 34 40 34', N, 15) + TOWERS + sound(296, 328, .98, 3)),
        'A heart, and a small town with a little noise beside a big city with a lot of noise.'),
    'fr-cv33-before-question-v1': (wrap(rewind(144, 144, 74) + put('old_town', 62, 240, h=208) + ask(384, 330, 240)), 'A clock turning back in time, old town houses and a question mark.'),
    'fr-cv33-miss-those-days-v1': (wrap(fig(62, 262, 188) + path('M196 226a44 44 0 0 1 4-84 56 56 0 0 1 84-56 62 62 0 0 1 102 12 52 52 0 0 1 24 100 46 46 0 0 1-70 36 66 66 0 0 1-92 2 48 48 0 0 1-52-10Z', N, 9, P) + circle(202, 252, 12, P, N, 7) + circle(178, 272, 7, P, N, 6)
        + rewind(258, 162, 48) + put('heart', 330, 128, w=76) + ask(370, 440, 190)), 'A person thinking of the past with a heart, and a question mark.'),
    'fr-cv33-more-cycle-lanes-v1': (wrap(rect(62, 320, 388, 124, T, 12, N, 9) + path('M86 416h44m34 0h44m34 0h44m34 0h44m34 0h16', P, 11) + put('bike', 72, 188, w=300) + big('+', 396, 180, 180) + go(398, 298, 398, 206, C, 16, 32)), 'A bicycle on a green cycle lane, with a plus sign and an upward arrow.'),
    'fr-cv33-safer-lanes-v1': (wrap(rect(62, 196, 388, 112, G, 8, N, 9) + put('car', 90, 206, w=170) + rect(62, 330, 388, 120, T, 8, N, 9) + ''.join(rect(62 + k * 55.4, 306, 55.4, 26, P if k % 2 else C, 2, N, 6) for k in range(7)) + put('bike', 236, 342, w=176) + SHIELD),
        'A bicycle in its own lane, kept apart from a car, and a shield with a check.'),
    'fr-cv33-homemade-biscuits-v1': (wrap(put('farmhouse', 62, 66, w=168) + turn(rect(228, 130, 104, 36, A, 12, N, 8) + path('M210 148h14M336 148h14', N, 13), -60, 280, 148)
        + oval(212, 404, 148, 38, P, N, 10) + biscuit(146, 366) + biscuit(278, 366) + biscuit(212, 324) + ask(404, 260, 210)), 'A plate of biscuits, a house with a rolling pin, and a question mark.'),
    'fr-cv34-boiler-three-v1': (wrap(boiler(68, 84, 1.68, dead=True) + out(114, 196, 126, 140, 17) + big('!', 374, 222, 200) + big('×3', 376, 430, 136, A)), 'A boiler with its flame crossed out, an exclamation mark and ×3.'),
    'fr-cv34-always-on-time-v1': (wrap(put('coins', 70, 80, w=130) + go(222, 146, 278, 146) + put('farmhouse', 302, 66, w=148) + cal(116, 254, 280, 196, ''.join(path(f'M{146 + c * 62} {340 + r * 60}l12 13 22-26', T, 12) for r in range(2) for c in range(4)))), 'Coins going to a house, and a calendar with a check in every space.'),
    'fr-cv34-halfway-forty-v1': (wrap(pear(256, 62, 1.1) + big('40 €', 256, 444, 126)), 'A pear cut into two equal halves, and 40 €.'),
    'fr-cv34-change-boiler-v1': (wrap(put('handshake', 168, 58, w=180) + boiler(76, 218, 1.12, G, False) + out(66, 222, 166, 190, 16) + go(246, 320, 286, 320) + boiler(300, 238, 1.04) + put('star', 382, 170, w=76)), 'A handshake, then an old boiler crossed out and a new one with a star.'),
    'fr-cv35-ten-percent-v1': (wrap(big('10 %', 306, 176, 130) + go(94, 190, 94, 74, T, 17, 34) + folders(62, 244, 204, 4, 51) + put('coins', 302, 226, w=130) + path('M306 408l28 30 64-66', T, 18)), 'An upward arrow with 10 % and coins, beside a pile of work with a check.'),
    'fr-cv35-rubbed-off-v1': (wrap(palm(96, 76, 1.14, path('M72 196q10-18 22 0t22 0 22 0 22 0 22 0', K, 10) + path('M78 250q26-28 52-8 40-18 58 6 14 26-18 32-26 12-50 2-40 6-42-32Z', K, 2, K) + path('M104 236l78 40M96 268l84-30', A, 6)) + put('drop', 392, 72, w=54) + put('drop', 410, 190, w=38)),
        'An open palm with one line of writing and a smudge where the rest was, and drops of sweat.'),
    'fr-cv36-sorry-email-v1': (wrap(path('M62 450v-76q0-92 90-92t90 92v76Z', N, 10, T) + circle(152, 206, 66, A, N, 10) + path('M112 210q12 12 24 0M168 210q12 12 24 0M136 246q16-14 32 0', N, 8) + path('M82 396l54 16M222 396l-54 16', N, 11) + path('M152 350q24 26 20 70h-40q-4-44 20-70ZM152 354v64', N, 8, A)
        + put('envelope', 282, 300, w=168) + big('!', 366, 256, 220)), 'A person apologising with joined hands, beside an email with an exclamation mark.'),
    'fr-cv36-mend-heart-v1': (wrap(broken_heart(216, 230, 1) + ask(404, 448, 190)), 'A cracked heart held together by a plaster, and a question mark.'),
    'fr-cv36-excellent-work-v1': (wrap(rect(66, 100, 264, 186, P, 8, N, 10) + path('M54 98h288M136 290l-42 152M258 290l42 152', N, 11) + rect(100, 208, 42, 58, T, 2, N, 7) + rect(160, 172, 42, 94, A, 2, N, 7) + rect(220, 136, 42, 130, C, 2, N, 7) + put('star', 350, 62, w=104) + thumb(258, 262, 1.14)),
        'A presentation with a chart, a star and a thumbs-up.'),
    'fr-cv37-sales-up-v1': (wrap(put('town', 62, 158, w=176) + pin(150, 160, .72) + store(66, 322, 170, 128) + path('M272 74v376h182', N, 11) + rect(294, 350, 40, 94, T, 2, N, 8) + rect(348, 290, 40, 154, A, 2, N, 8) + rect(402, 220, 40, 224, C, 2, N, 8) + go(302, 270, 420, 110, T, 16, 34)),
        'A town marked with a map pin, a shop, and a chart going up.'),
    'fr-cv37-worried-shops-v1': (wrap(put('heart', 68, 70, w=130) + store(62, 232, 226, 216) + face(364, 160, 84, 'worry', 'wave')), 'A heart, a small shop and a worried face.'),
    'fr-cv37-six-month-trial-v1': (wrap(TRIAL + path('M158 274v80h36m-20-20 22 20-22 20', N, 12) + cal(224, 270, 196, 180, big('6', 322, 434, 136)) + ask(374, 212, 190)), 'A no-cars sign, an arrow to a calendar marked 6, and a question mark.'),
    'fr-cv37-early-deliveries-v1': (wrap(put('sunset', 66, 96, w=216) + store(296, 226, 154, 204) + van(60, 304, .94) + path('M58 438h396', N, 10)), 'The sun coming up, and a delivery van with a parcel at a shop.'),
    'fr-cv37-free-shuttle-v1': (wrap(big('0 €', 180, 190, 150) + minibus(82, 242, 1.15) + path('M322 106h114m-26-24 26 24-26 24M438 172H324m26-24-26 24 26 24', T, 13)), 'A small shuttle bus with a passenger, 0 €, and arrows there and back.'),
    'fr-cv38-read-online-serious-v1': (wrap(rect(76, 208, 224, 170, N, 12, N, 9) + rect(92, 222, 192, 142, P, 4, N, 5) + path('M194 254h70M194 288h70M112 334h150', T, 10) + path('M140 242v58M111 271h58', C, 20) + path('M52 392h272l-18 36H70Z', N, 9, P) + face(392, 366, 60, 'worry', 'wave') + big('!', 136, 184, 160) + ask(380, 250, 210)),
        'A laptop showing a medical page, a worried face, an exclamation mark and a question mark.'),
    'fr-cv38-relief-where-from-v1': (wrap(face(150, 152, 86, 'shut', 'blow') + path('M262 180a24 24 0 0 1 22-38 34 34 0 0 1 60-6 28 28 0 0 1 28 48 26 26 0 0 1-40 18 32 32 0 0 1-48 2 22 22 0 0 1-22-24Z', N, 8, P) + path('M398 146h44M402 188h28', T, 10) + ask(136, 446, 210) + go(214, 372, 290, 372, N, 13, 28) + put('drop', 326, 270, w=112, color=C)),
        'A relieved face letting out a breath, and an arrow from a question mark to a drop of blood.'),
    'fr-cv38-skip-lunch-v1': (wrap(folders(62, 120, 164, 6, 55) + put('sun', 290, 58, w=122) + plateful(352, 340, 60) + fork2(268, 272, 136) + knife2(440, 272, 136) + out(258, 248, 190, 190, 17)), 'A tall pile of work, and a plate with a fork and knife crossed out under the midday sun.'),
    'fr-cv38-hardly-meat-v1': (wrap(circle(188, 318, 128, P, N, 11) + circle(188, 318, 90, P, N, 6) + path('M156 316q4-30 36-26 38 2 32 34-10 28-38 20-32-4-30-28Z', N, 8, C) + circle(180, 312, 6, P, N, 4) + cal(304, 78, 146, 138, ''.join(rect(318 + c * 32, 122 + r * 29, 21, 19, T, 2, N, 4) for r in range(3) for c in range(4))) + go(396, 256, 396, 440, C, 20, 42)),
        'A very small piece of meat on a big plate, a downward arrow and a calendar with twelve boxes.'),
    'fr-cv38-side-effects-v1': (wrap(turn(put('pill', 58, 316, w=156), -32, 136, 350) + go(226, 350, 268, 350, N, 13, 26) + face(364, 350, 84, 'sick', 'wave', T) + ask(256, 222, 210)), 'A pill, an arrow to a queasy face, and a question mark.'),
    'fr-cv38-with-meals-v1': (wrap(ok(122, 124, 56) + turn(put('pill', 232, 76, w=176), -10, 320, 114) + fork2(112, 250, 196) + plateful(256, 354, 92, path('M202 366q-6-62 42-52 32-36 60 10 20 48-24 52-58 18-78-10Z', N, 8, C) + circle(236, 346, 10, T, N, 4) + circle(276, 356, 10, T, N, 4)) + knife2(408, 250, 196) + steam(222, 254)),
        'A check, a pill, and a steaming plate with a fork and knife.'),
    'fr-cv38-still-tired-call-v1': (wrap(face(144, 350, 82, 'tired', 'sad') + go(242, 350, 288, 350, N, 13, 26) + put('phone', 322, 258, h=190) + path('M340 234q37-30 74 0M318 206q59-46 118 0', C, 12) + ask(190, 222, 200)), 'A tired face, an arrow to a ringing phone, and a question mark.'),
    'fr-cv39-one-at-a-time-v1': (wrap(palm(180, 62, .66) + fig(74, 330, 120) + fig(354, 330, 120, C) + say(62, 186, 96, 96) + big('1', 110, 262, 80) + say(354, 186, 96, 96, True) + big('2', 402, 262, 80)), 'A raised hand between two people whose speech bubbles are marked 1 and 2.'),
    'fr-cv39-why-said-nothing-v1': (wrap(fig(62, 262, 188) + fig(212, 290, 160, C) + say(82, 78, 180, 116) + path('M116 118h112M116 154h70', T, 10) + out(86, 66, 172, 148, 17) + ask(388, 400, 260)), 'Two people, the first with a speech bubble crossed out, and a question mark.'),
    'fr-cv39-fifty-a-month-v1': (wrap(big('50 €', 212, 182, 146) + ask(408, 184, 150) + cal(62, 262, 176, 180, path('M114 358a40 40 0 0 1 70-14m4-26v28h-28M186 384a40 40 0 0 1-70 14m-4 26v-28h28', C, 11)) + go(258, 406, 318, 406, N, 12, 26) + rect(252, 306, 80, 54, T, 8, N, 8) + circle(292, 333, 12, P, N, 5) + fig(342, 290, 156, C)),
        '50 € and a question mark, a calendar with a repeat arrow, and money going to a person.'),
    'fr-cv39-cheek-kiss-v1': (wrap(cheek_kiss() + put('heart', 196, 66, w=104) + ask(410, 172, 130)), 'One person kissing another on the cheek, with a heart and a question mark.'),
    'fr-request-three-months-v1': (wrap(sheet(66, 62, 176, 218, 4) + put('hourglass', 300, 62, h=218) + cal(154, 324, 204, 128, big('3', 256, 442, 104))), 'A request form, an hourglass, and a calendar marked 3.'),
    'fr-kept-emails-v1': (wrap(ok(112, 112, 48) + path('M82 450V220q0-14 14-14h86l26 34h206q14 0 14 14v196Z', N, 10, A) + turn(put('envelope', 108, 172, w=150), -8, 190, 210) + turn(put('envelope', 252, 172, w=150), 8, 330, 210) + put('envelope', 172, 196, w=168) + path('M82 450 62 308q-2-14 14-14h360q16 0 14 14l-20 142Z', N, 10, A)),
        'A check mark and a folder full of kept emails.'),
    'fr-wrote-fourteen-august-v1': (wrap(cal(66, 80, 262, 200, big('14/08', 197, 228, 92)) + put('sun', 342, 66, w=108) + path('M130 304v78h96m-24-24 26 24-26 24', N, 13) + put('envelope', 254, 318, w=196)), 'A calendar page with the date 14/08, a summer sun, and an arrow to an envelope.'),
    'fr-ombudsman-v1': (wrap(MEDIATOR + fig(62, 336, 114) + fig(372, 336, 114, C) + sheet(68, 198, 72, 96, 3) + go(104, 182, 160, 128, T, 13, 26)), 'A neutral person with balanced scales, standing between two people; one of them sends up a file.'),
    'fr-no-idea-you-come-v1': (wrap(bad(118, 124, 54) + put('bulb', 226, 66, h=170) + turn(put('plane', 58, 312, w=184), -6, 150, 360) + go(258, 372, 298, 372, N, 13, 26) + put('farmhouse', 312, 324, w=140) + put('heart', 344, 228, w=80)), 'A no mark, a light bulb, and a plane on its way to a house with a heart.'),
    'fr-eighty-two-judo-v1': (wrap(big('82', 160, 196, 176) + gi(214, 198, 236)), 'The number 82 and a judo jacket with a black belt.'),
    'fr-age-no-matter-v1': (wrap(rect(76, 172, 190, 92, A, 12, N, 9) + path('M82 212q22 24 44 0t46 0 46 0 42 0', P, 10) + ''.join(rect(84 + k * 27, 116, 13, 54, T if k % 2 else C, 3, N, 5) + path(f'M{90 + k * 27} 82q11 13 0 24-11-11 0-24Z', N, 5, A) for k in range(7)) + out(66, 76, 210, 196, 18) + turn(put('plane', 204, 310, w=246), -8, 330, 370) + ok(122, 378, 56)),
        'A birthday cake full of candles crossed out, and a plane with a check mark.'),
    'fr-bed-for-you-sofa-for-me-v1': (wrap(path('M70 70v180M440 160v90M70 206h370', N, 13) + rect(78, 178, 354, 32, P, 6, N, 8) + rect(82, 132, 74, 44, P, 14, N, 8) + lying(112, 176, 320, C)
        + rect(88, 300, 336, 100, G, 22, N, 9) + lying(112, 396, 290, T) + rect(62, 342, 46, 92, G, 18, N, 9) + rect(404, 342, 46, 92, G, 18, N, 9) + rect(84, 394, 344, 38, G, 8, N, 9) + path('M92 434v16M420 434v16', N, 12)), 'A guest asleep in a bed under a red blanket, and you asleep on a sofa under a blue-green one.'),
    'fr-almost-as-good-v1': (wrap(fork2(112, 76, 132) + knife2(176, 76, 132) + meal(60, 396, 162) + steam(108, 318, 3, 34) + path('M234 336q13-24 26 0t26 0M234 376q13-24 26 0t26 0', C, 15) + meal(292, 396, 160) + steam(340, 318, 3, 34) + put('farmhouse', 300, 66, w=150)), 'Two steaming plates of food, almost equal: one under a fork and knife, the other under a home.'),
    'fr-starts-day-before-v1': (wrap(big('!', 256, 200, 190) + cal(62, 248, 182, 200, put('microphone', 112, 300, h=134)) + cal(268, 248, 182, 200, turn(rect(284, 316, 80, 36, G, 6, N, 8) + rect(316, 352, 17, 82, A, 4, N, 7), 24, 326, 370) + ask(414, 424, 110))),
        'Two calendar days side by side: a microphone on the first, a hammer and a question mark on the second, and an exclamation mark.'),
    'fr-rain-plan-c-v1': (wrap(put('rain', 70, 62, w=186) + marquee(60, 284, 208, 164) + ask(322, 160, 124) + path('M336 396v36h60v-36M344 450h44', N, 10) + circle(366, 318, 80, A, N, 10) + big('C', 366, 356, 106, P) + path('M366 218v-24M436 248l14-14M296 248l-12-12', T, 10)), 'Rain falling on a marquee, a question mark, and a light bulb marked C.'),
    'fr-tent-two-hundred-v1': (wrap(thumb(66, 62, .78) + big('200', 288, 166, 104) + ask(418, 168, 120) + marquee(70, 234, 372, 214, ''.join(fig(112 + k * 62, 366 - (k % 2) * 14, 82 + (k % 2) * 14, (T, C, P, T, C)[k]) for k in range(5)))), 'A thumbs-up, a marquee with people under it, and 200 with a question mark.'),
    'fr-live-bee-no-v1': (wrap(f'<path d="M66 290C110 320 190 310 196 260" fill="none" stroke="{N}" stroke-width="9" stroke-linecap="round" stroke-dasharray="2 19"/>' + turn(put('bee', 92, 66, w=160), -10, 172, 150) + ask(352, 214, 200) + bad(190, 380, 70) + big('!', 340, 450, 200)), 'A bee in flight with a question mark, and a big no with an exclamation mark.'),
    'fr-beekeeper-allergic-v1': (wrap(BEEKEEPER + put('honey', 306, 282, h=168) + big('?!', 366, 220, 180)), 'A beekeeper in a veil with a red nose and spots, a jar of honey and ?!.'),
    'fr-write-in-bold-v1': (wrap(ok(118, 118, 52) + big('!', 118, 444, 200) + sheet(206, 62, 216, 388) + path('M238 110h152M238 152h152M238 326h152M238 368h152M238 410h96', G, 9) + path('M244 244h106', N, 36) + group(path('M0 0l14-46L92-124l34 34L48-14Z', N, 9, A) + path('M0 0l14-46 34 32Z', N, 7, P), 342, 246, .9)),
        'A check mark, a sheet of paper with one line written extra thick by a pencil, and an exclamation mark.'),
    'fr-article-to-the-end-v1': (wrap(rect(62, 62, 208, 388, P, 8, N, 10) + path('M90 100h152', N, 24) + rect(88, 134, 72, 60, T, 2, N, 6) + path('M180 142h62M180 166h62M180 190h62' + ''.join(f'M90 {222 + k * 28}h152' for k in range(7)) + 'M90 418h90', G, 9) + go(310, 72, 310, 440, C, 17, 36) + ask(398, 290, 220) + put('eye', 346, 376, w=106)),
        'A long article, an arrow going down to its last line, an eye and a question mark.'),
    'fr-only-a-proposal-v1': (wrap(f'<rect x="66" y="66" width="164" height="236" rx="12" fill="{P}" stroke="{N}" stroke-width="10" stroke-dasharray="26 18"/>' + put('bulb', 98, 102, h=138) + path('M98 274h100', T, 10)
        + path('M262 438h120', N, 20) + turn(path('M346 330v134', N, 26) + path('M346 350v112', A, 10) + rect(286, 240, 120, 72, A, 8, N, 10) + rect(270, 232, 26, 88, A, 8, N, 9) + rect(396, 232, 26, 88, A, 8, N, 9), -42, 346, 290) + out(256, 208, 190, 190, 16)), 'A sheet in dashed outline with a light bulb on it, and a judge\'s hammer crossed out.'),
    'fr-rumour-denied-v1': (wrap(fig(66, 62, 128) + fig(358, 62, 128, A) + say(170, 62, 120, 96) + ask(230, 142, 88) + go(304, 108, 348, 108, N, 11, 22) + path('M70 450v-54q0-74 74-74t74 74v54Z', N, 10, N) + circle(144, 280, 44, A, N, 10) + path('M120 332l24 26 24-26', P, 9) + path('M144 360l-13 14 13 64 13-64Z', P, 3, C) + say(250, 268, 200, 136) + bad(350, 336, 48)),
        'A rumour passing from one person to another, and an official in a tie saying no.'),
    'fr-no-reliable-source-v1': (wrap(''.join(sheet(64 + k * 133, 66, 118, 160) + ask(123 + k * 133, 190, 120) for k in range(3)) + lens(160, 330, 66, 40) + bad(378, 354, 72)), 'Three pages each marked with a question mark, a magnifying glass and a red no mark.'),
    'fr-phones-away-tonight-v1': (wrap(put('moon', 66, 62, h=104) + ask(414, 160, 130) + fig(104, 178, 110, C) + fig(212, 158, 130) + fig(332, 178, 110, A) + rect(70, 268, 372, 30, A, 8, N, 9) + ''.join(oval(x, 258, 36, 9, P, N, 7) for x in (142, 256, 370)) + path('M96 300v146M416 300v146', N, 12) + put('phone', 218, 318, h=130) + out(188, 320, 136, 126, 17)),
        'A moon, three people at a dinner table, a phone crossed out, and a question mark.'),
    'fr-long-meal-v1': (wrap(fork2(80, 68, 156) + plateful(168, 146, 60) + knife2(262, 68, 156) + big('!', 120, 446, 200) + LONG_CLOCK), 'A plate with a fork and knife, a clock with several hours shaded, and an exclamation mark.'),
    'fr-memorable-mistakes-v1': (wrap(say(62, 66, 254, 178) + path('M94 108h190M94 156h190M94 204h120', N, 11) + path('M84 124l206-32M84 172l206-32', C, 13) + face(350, 354, 92, 'laugh', 'laugh', A, C) + put('star', 350, 92, w=98)), 'A speech bubble with two lines crossed out, a laughing face with red cheeks, and a star.'),
    'fr-full-or-drunk-v1': (wrap(say(62, 64, 274, 146) + face(138, 137, 56, 'dizzy', 'tipsy', A, C) + put('glass', 232, 82, h=110) + bad(402, 138, 44) + say(62, 268, 274, 146) + face(138, 341, 54, 'laugh', 'smile') + plateful(264, 341, 52) + ok(402, 341, 44)), 'A tipsy face with a glass, marked wrong, above a happy face with an empty plate, marked right.'),
    'fr-hair-for-horse-v1': (wrap(say(62, 62, 232, 168) + one_hair(172, 226) + bad(384, 122, 54) + horse(232, 222, .88) + ok(124, 364, 56)), 'A bald head with one curly hair in a speech bubble, marked wrong, and a horse, marked right.'),
    'fr-dare-to-speak-v1': (wrap(path('M62 450v-54q0-70 70-70t70 70v54Z', N, 10, T) + path('M180 376l46-74', N, 36) + path('M180 376l44-70', T, 18) + circle(236, 288, 18, A, N, 8) + circle(132, 266, 50, A, N, 10) + say(180, 62, 270, 150) + path('M214 108h58M358 108h58M214 168h202', T, 12) + path('M294 86l42 44m0-44-42 44', C, 14) + path('M290 366l44 48 98-108', T, 26)),
        'A person speaking up with a raised arm, one mistake in the speech bubble, and a big check mark.'),
    'fr-here-less-accent-v1': (wrap(put('town', 66, 130, w=170) + pin(336, 260, 1.36, put('heart', -27, -108, w=54, color=P)) + say(62, 314, 158, 104) + path('M88 366q13-62 26 0t26 0 26 0 26 0', C, 12) + go(236, 366, 276, 366, N, 12, 24) + say(292, 314, 158, 104) + path('M318 366q13-22 26 0t26 0 26 0 26 0', C, 12)),
        'A pin with a heart beside a town, then a speech bubble with a wavy line and one with a flatter line.'),
    'fr-investigate-tonight-v1': (wrap(put('moon', 64, 62, h=108) + lens(262, 244, 94, 132, ask(262, 302, 160)) + put('bulb', 354, 300, h=150)), 'The moon, a magnifying glass over a question mark, and a light bulb.'),
    'fr-take-responsibility-v1': (wrap(big('!', 104, 350, 270) + go(154, 258, 210, 258, N, 14, 28) + CHEST_HAND), 'An exclamation mark with an arrow to a person with a hand on their chest.'),
}
