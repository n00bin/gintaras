"""French conversation pictures, part 4 (cv45 to cv56)."""
import math
from art_kit import *
from art_kit import N, T, A, C, P

BLACK, GREY, BROWN = '#2b2b33', '#8d93a3', '#a86b3c'

# ---------- placing and small signs ----------
BOX = dict(tired=(8, 8, 152, 152), smile=(8, 8, 152, 152), angry_face=(8, 8, 152, 152), pain=(-6, 0, 86, 92), moon=(-2, 0, 110, 120), sun=(-14, -14, 114, 114),
           trophy=(8, 10, 152, 154), music_notes=(-8, 2, 102, 116), heart=(-69, -44, 69, 60), star=(0, 0, 80, 78), sparkle=(0, 0, 40, 40), knee=(4, 12, 150, 162),
           contract=(0, 0, 140, 180), pen_sign=(0, 0, 158, 180), microphone=(10, 0, 110, 160), scales=(0, 20, 190, 170), hand=(-30, 0, 96, 128),
           handshake=(4, 4, 156, 104), tomato=(4, 7, 76, 82), snail=(0, 8, 188, 110), scissors=(-20, 0, 100, 98), tear=(0, 0, 60, 90),
           rain=(4, -2, 122, 98), eye=(0, 15, 140, 85), eye_crossed=(8, 0, 172, 120))


def at(name, x, y, w=None, h=None):
    """An icon of the kit with the top left corner of what it draws at x, y, and the width or height given."""
    x0, y0, x1, y1 = BOX[name]; s = w / (x1 - x0) if w else h / (y1 - y0)
    return globals()[name](round(x - x0 * s, 1), round(y - y0 * s, 1), round(s, 3))


def turn(body, deg, cx, cy): return f'<g transform="rotate({deg} {cx} {cy})">{body}</g>'


def text(t, x, y, size=100, fill=C, sw=4):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial" font-size="{size}" font-weight="700" fill="{fill}" stroke="{N}" stroke-width="{sw}" stroke-linejoin="round">{t}</text>'


def ask(x, y, size=170): return text('?', x, y, size, A, 6)


def fig(x, y, h, c=T):
    """The plain figure; it is 0.7 as wide as it is high."""
    w, r, sw = .7 * h, .18 * h, max(5, min(9, h * .055)); cx = x + w / 2; b = y + h
    body = path(f'M{x:.1f} {b:.1f}V{y + .7 * h:.1f}Q{x:.1f} {y + .39 * h:.1f} {cx:.1f} {y + .39 * h:.1f}T{x + w:.1f} {y + .7 * h:.1f}V{b:.1f}Z', N, sw, c)
    return body + circle(cx, y + r, r, A, N, sw)


def official(x, y, h):
    cx = x + .35 * h; k = h / 200
    return fig(x, y, h, N) + path(f'M{cx - 24 * k} {y + 84 * k}L{cx} {y + 124 * k}L{cx + 24 * k} {y + 84 * k}Z', P, 3, P) + path(f'M{cx} {y + 90 * k}l{-12 * k} {20 * k}l{12 * k} {66 * k}l{12 * k} {-66 * k}Z', N, 4, C)


def ok(x, y, d):
    return circle(x + d / 2, y + d / 2, d / 2 - 5, P, T, max(8, d * .09)) + path(f'M{x + d * .28} {y + d * .53}l{d * .16} {d * .17}l{d * .29} {-d * .36}', T, max(9, d * .12))


def bad(x, y, d):
    a = d * .32
    return circle(x + d / 2, y + d / 2, d / 2 - 5, P, C, max(8, d * .09)) + path(f'M{x + a} {y + a}L{x + d - a} {y + d - a}M{x + d - a} {y + a}L{x + a} {y + d - a}', C, max(9, d * .12))


def xx(x0, y0, x1, y1, sw=16): return path(f'M{x0} {y0}L{x1} {y1}M{x1} {y0}L{x0} {y1}', C, sw)


def go(x0, x1, y, c=N, sw=12, k=22):
    d = 1 if x1 > x0 else -1
    return path(f'M{x0} {y}H{x1}M{x1 - d * k} {y - k}L{x1} {y}L{x1 - d * k} {y + k}', c, sw)


def block(x0, x1, y, c=T, t=26):
    """A broad arrow from x0 to its point at x1."""
    d = 1 if x1 > x0 else -1; m = x1 - d * t * 1.9
    return path(f'M{x0} {y - t}H{m}V{y - t * 2.1}L{x1} {y}L{m} {y + t * 2.1}V{y + t}H{x0}Z', N, 9, c)


def bub(x, y, w, h, px, py, fill=P, sw=9, r=24):
    """A speech bubble with its point at px, py, below it."""
    b = y + h; tx = min(max(px, x + r + 20), x + w - r - 20)
    return path(f'M{x + r} {y}H{x + w - r}Q{x + w} {y} {x + w} {y + r}V{b - r}Q{x + w} {b} {x + w - r} {b}H{tx + 17}L{px} {py}L{tx - 17} {b}H{x + r}Q{x} {b} {x} {b - r}V{y + r}Q{x} {y} {x + r} {y}Z', N, sw, fill)


def think(x, y, w, h, dots):
    k, m = w / 200, h / 130
    p = [(40, 120), (2, 120), (4, 86), (-2, 54), (32, 48), (36, 8), (78, 16), (104, -12), (136, 14), (176, 10), (172, 48), (204, 58), (196, 90), (192, 122), (156, 120)]
    p = [f'{x + a * k:.1f} {y + b * m:.1f}' for a, b in p]
    return path(f'M{p[0]}' + ''.join(f'Q{p[i]} {p[i + 1]}' for i in range(1, 15, 2)) + 'Z', N, 9, P) + ''.join(circle(a, b, r, P, N, 7) for a, b, r in dots)


def warn(x, y, w):
    h = w * .9
    return path(f'M{x + w / 2} {y}L{x + w} {y + h}H{x}Z', N, 10, A) + path(f'M{x + w / 2} {y + h * .36}V{y + h * .62}', N, w * .1) + circle(x + w / 2, y + h * .83, w * .055, N, N, 0)


def coin(x, y, r): return circle(x, y, r, A, N, max(6, r * .16)) + f'<text x="{x}" y="{y + r * .45:.1f}" text-anchor="middle" font-family="Arial" font-size="{r * 1.25:.0f}" font-weight="700" fill="{N}">€</text>'


def stack(x, y, n, w=90):
    """A pile of n coins standing on y."""
    e = w * .17; t = y - n * 26
    b = ''.join(path(f'M{x} {y - k * 26 - 26}v26a{w / 2} {e} 0 0 0 {w} 0v-26', N, 7, A) for k in range(n))
    return b + f'<ellipse cx="{x + w / 2}" cy="{t}" rx="{w / 2}" ry="{e}" fill="{A}" stroke="{N}" stroke-width="7"/>'


def page(x, y, w, t='', size=None):
    """A calendar page with a number."""
    h = w * 1.05; s = size or w * .62; H = h * .24
    b = rect(x, y, w, h, P, 14, N, 9) + path(f'M{x} {y + H}V{y + 14}Q{x} {y} {x + 14} {y}H{x + w - 14}Q{x + w} {y} {x + w} {y + 14}V{y + H}Z', N, 9, C) + path(f'M{x + w * .28} {y - 12}v28M{x + w * .72} {y - 12}v28', N, 9)
    return b + (text(t, x + w / 2, y + H + (h - H) / 2 + s * .36, s, N, 0) if t else '')


def month_end(x, y, w):
    """A month as squares, only the last one coloured."""
    g, H = w * .18, w * .25; b = page(x, y, w)
    for r in range(3):
        for k in range(4):
            last = r == 2 and k == 3
            b += rect(round(x + w * .09 + k * w * .213, 1), round(y + H + w * .1 + r * w * .225, 1), round(g, 1), round(g, 1), C if last else P, 3, N, 6 if last else 4)
    return b


def dial(cx, cy, r, hand=None, cut=None, c=T):
    """A clock face: hand = (hour, minute), cut = (from, to) hours coloured."""
    p = lambda h, k: (round(cx + r * k * math.sin(h * math.pi / 6), 1), round(cy - r * k * math.cos(h * math.pi / 6), 1))
    b = circle(cx, cy, r, P, N, 11)
    if cut: (a, e), (f, g) = p(cut[0], .93), p(cut[1], .93); b += path(f'M{cx} {cy}L{a} {e}A{r * .93} {r * .93} 0 0 1 {f} {g}Z', N, 6, c)
    for h in range(12): (a, e), (f, g) = p(h, .9), p(h, .76 if h % 3 == 0 else .82); b += path(f'M{a} {e}L{f} {g}', N, 8 if h % 3 == 0 else 5)
    if hand: (a, e), (f, g) = p(hand[0], .5), p(hand[1] / 5, .72); b += path(f'M{cx} {cy}L{f} {g}', N, 9) + path(f'M{cx} {cy}L{a} {e}', N, 15)
    return b + circle(cx, cy, 9, C, N, 5)


def limb(d, c, w): return path(d, N, w + 13) + path(d, c, w)


def foot(x, y, s=1):
    """A lower leg and foot, toes to the right: 240 wide and 240 high."""
    b = path('M30 0L38 130Q10 160 8 200Q8 238 42 238H226Q250 236 248 212Q246 190 218 182L160 164Q124 150 120 126L126 0Z', N, round(9 / s, 1), A)
    return group(b + path('M222 238q-12-14-4-28M200 238q-10-12-4-24', N, round(6 / s, 1)), x, y, s)


def batt(x, y, w, n, c):
    h = w * .48; g = (w - 24) / 3
    return rect(x + w, y + h * .3, 12, h * .4, N, 4, N, 4) + rect(x, y, w, h, P, 12, N, 9) + ''.join(rect(round(x + 13 + k * g, 1), y + 13, round(g - 6, 1), h - 26, c, 5, c, 0) for k in range(n))


def files(x, y, n, w=136):
    b = ''
    for k in range(n):
        dx = (4, 16, 0, 10, 4, 14, 2)[k % 7]; yy = y - (k + 1) * 54
        b += rect(x + dx, yy, w, 48, (T, A, P, C)[k % 4], 6, N, 8) + path(f'M{x + dx + 20} {yy + 24}h44', N, 8)
    return b


def lines(x, y, w, n, gap=24, c=T, sw=8, last=.6): return ''.join(path(f'M{x:.1f} {y + k * gap:.1f}h{w * (last if k == n - 1 else 1):.0f}', c, sw) for k in range(n))


def paper(x, y, w, h, fill=P): return rect(x, y, w, h, fill, 10, N, 9)


def study(x, y, w, bars):
    h = w * 1.34; base = y + h * .88
    b = paper(x, y, w, h) + lines(x + w * .16, y + h * .15, w * .68, 2, h * .1, T, 7)
    for k, v in enumerate(bars): b += rect(round(x + w * .16 + k * w * .25, 1), round(base - v * h * .48, 1), round(w * .2, 1), round(v * h * .48, 1), (T, A, C)[k], 2, N, 5)
    return b


def todo(x, y, w, h, n=3, ticks=0, c=N):
    b = paper(x, y, w, h); g = h / (n + .25); d = min(g * .52, w * .24)
    for k in range(n):
        yy = y + g * (k + .62); b += rect(round(x + w * .14, 1), round(yy - d / 2, 1), round(d, 1), round(d, 1), P, 5, N, 7)
        b += path(f'M{x + w * .14 + d + w * .12:.1f} {yy:.1f}H{x + w * .86:.1f}', c, 9)
        if k < ticks: b += path(f'M{x + w * .14 + d * .2:.1f} {yy:.1f}l{d * .26:.1f} {d * .28:.1f}l{d * .52:.1f} {-d * .7:.1f}', T, 10)
    return b


def pencil(x, y, L=110, deg=0):
    """A pencil with its point at x, y; at 0 degrees it stands straight up, more turns it to the right."""
    b = path(f'M0 0L14 -26V{-L}H-14V-26Z', N, 8, A) + path('M0 0L5 -10H-5Z', N, 4, N) + path(f'M-14 {-L + 18}H14', N, 7)
    return f'<g transform="translate({x} {y}) rotate({deg})">{b}</g>'


# ---------- things ----------
def palm(x, y, h):
    """An open hand held up; 100 wide and 132 high at h = 132."""
    k = h / 132
    b = path('M34 108Q12 92 8 62', N, 32) + path('M34 108Q12 92 8 62', A, 18) + ''.join(rect(22 + i * 20, (12, 2, 0, 16)[i], 20, 78, A, 10, N, round(7 / k, 1)) for i in range(4))
    return group(b + path('M22 50V100Q24 130 54 130H76Q102 130 102 100V50', N, round(7 / k, 1), A) + rect(28, 54, 68, 30, A, 4, A, 0), x, y, round(k, 3))


def note(x, y, s=1, c=N): return group(path('M16 74V14L70 2V62', c, 12) + path('M16 30L70 18', c, 10) + circle(6, 76, 13, c, c, 2) + circle(60, 64, 13, c, c, 2), x, y, s)


def shears(x, y):
    """Open scissors lying down, the handles on the left; 210 wide and 130 high."""
    b = path('M60 88L196 8Q212 30 190 44L74 104Z', N, 8, P) + path('M60 42L196 122Q212 100 190 86L74 26Z', N, 8, P)
    return group(b + ''.join(circle(40, cy, 25, P, N, 8) + circle(40, cy, 25, 'none', T, 12) + circle(40, cy, 33, 'none', N, 6) for cy in (18, 112)) + circle(122, 65, 7, N, N, 1), x, y)


def tub(): return path('M130 414l-14 34M382 414l14 34', N, 13) + path('M70 300H442Q440 408 350 412H162Q72 408 70 300Z', N, 10, T) + rect(50, 268, 412, 34, P, 17, N, 10)


def lens(x, y, r, hx, hy):
    d = math.hypot(hx - x, hy - y); a, b = x + (hx - x) * r / d, y + (hy - y) * r / d
    return path(f'M{a:.1f} {b:.1f}L{hx} {hy}', N, 20) + circle(x, y, r, P, N, 12) + path(f'M{x - r * .5} {y - r * .1}q{r * .1}-{r * .35} {r * .4}-{r * .4}', T, 9)


def dark_cloud(x, y, w):
    s = w / 200
    return group(path('M36 92H162q34 0 34-30t-36-30q-8-32-44-32-30 0-40 26-12-8-26-2-18 8-16 24Q4 48 4 68q0 24 32 24Z', N, 8 / s, N), x, y, s)


def elder(x, y, h, c, bun=True):
    """The figure with white hair: in a bun, or at the sides with a moustache."""
    w = .7 * h; cx = x + w / 2; r = .18 * h; cy = y + r
    if bun:
        b = circle(cx, y - r * .12, r * .42, P, N, 7) + fig(x, y, h, c) + path(f'M{cx - r} {cy}A{r} {r} 0 0 1 {cx + r} {cy}Q{cx + r * .7} {cy - r * .55} {cx} {cy - r * .5}Q{cx - r * .7} {cy - r * .55} {cx - r} {cy}Z', N, 6, P)
    else:
        b = fig(x, y, h, c) + ''.join(path(f'M{cx + d * r} {cy + r * .25}Q{cx + d * r * 1.3} {cy - r * .3} {cx + d * r * .78} {cy - r * .68}Q{cx + d * r * .66} {cy - r * .2} {cx + d * r} {cy + r * .25}Z', N, 5, '#c9cdd6') for d in (-1, 1)) + path(f'M{cx} {cy + r * .3}q{-r * .2} {r * .34} {-r * .5} {r * .14}M{cx} {cy + r * .3}q{r * .2} {r * .34} {r * .5} {r * .14}', '#c9cdd6', r * .24) + path(f'M{cx - r * .2} {cy + r * .72}h{r * .4}', N, 4)
    return b + circle(cx - r * .36, cy - r * .04, 4, N, N, 1) + circle(cx + r * .36, cy - r * .04, 4, N, N, 1)


def horse(x, y, s=1):
    """Head and neck, looking left; the bit is at 124, 232."""
    sw = 10 / s
    b = path('M180 48L212 14L206 62Z', N, sw, A) + path('M150 52Q118 70 104 108L46 196Q30 222 44 242Q62 262 92 246L108 236Q140 236 166 214Q186 262 168 330H330Q326 190 262 104Q232 66 196 50L178 0L154 38Z', N, sw, A) + path('M92 246Q84 226 64 232', N, sw * .7)
    b += path('M196 50Q236 60 268 104Q330 186 334 330H300Q300 220 252 146Q226 104 196 92Z', N, sw * .7, N)
    b += circle(140, 112, 8, N, N, 2) + circle(60, 216, 5, N, N, 1) + path('M78 150Q112 168 124 232M124 232Q176 170 186 66', C, 13)
    return group(b, x, y, s)


def grip(x, y, c=T):
    """A fist from the side, its sleeve to the right."""
    return rect(x + 62, y + 6, 62, 72, c, 8, N, 9) + rect(x, y, 76, 84, A, 24, N, 9) + path(f'M{x + 4} {y + 28}h34M{x + 2} {y + 48}h36M{x + 8} {y + 66}h28', N, 6)


def otter(x, y):
    """Standing up, with a long tail, small ears, whiskers and a pale chest; 215 by 380."""
    tail = path('M120 330Q190 372 214 300Q220 270 204 262Q186 262 182 290Q172 322 130 290Z', N, 8, BROWN)
    body = path('M44 132Q24 220 30 300Q32 372 94 372T158 300Q164 220 144 132Z', N, 9, BROWN) + path('M66 160Q52 240 58 300Q62 344 94 344T130 300Q136 240 122 160Z', P, 1, P)
    feet = path('M30 378Q34 350 66 352Q88 356 84 378Z', N, 8, BROWN) + path('M104 378Q100 356 122 352Q154 350 158 378Z', N, 8, BROWN)
    arms = limb('M46 178Q40 226 82 232', BROWN, 17) + limb('M142 178Q148 226 106 232', BROWN, 17)
    hd = circle(34, 46, 17, BROWN, N, 8) + circle(154, 46, 17, BROWN, N, 8) + f'<ellipse cx="94" cy="84" rx="78" ry="66" fill="{BROWN}" stroke="{N}" stroke-width="9"/>'
    muz = f'<ellipse cx="94" cy="112" rx="46" ry="30" fill="{P}" stroke="{N}" stroke-width="6"/><ellipse cx="94" cy="96" rx="17" ry="12" fill="{N}"/>' + path('M94 106v12M78 122q8 8 16-2 8 10 16 2', N, 5)
    wh = path('M56 108L6 98M56 120L8 128M132 108L182 98M132 120L180 128', N, 5)
    return group(tail + body + feet + arms + hd + muz + wh + circle(54, 70, 9, N, N, 1) + circle(134, 70, 9, N, N, 1) + circle(57, 67, 3, P, P, 0) + circle(137, 67, 3, P, P, 0), x, y)


def siren(x, y):
    """A flashing red light, 150 wide, with rays above."""
    b = path(f'M{x + 20} {y + 130}V{y + 66}Q{x + 22} {y} {x + 75} {y}T{x + 130} {y + 66}V{y + 130}Z', N, 10, C) + rect(x, y + 128, 150, 40, N, 8, N, 8)
    b += path(f'M{x + 75} {y + 34}v46', P, 15) + circle(x + 75, y + 106, 9, P, P, 0)
    return b + path(f'M{x + 75} {y - 28}v-40M{x + 18} {y - 6}l-26-30M{x + 132} {y - 6}l26-30', A, 14)


def falling():
    """Slipping over backwards: legs in the air on the left, head on the right."""
    b = path('M240 448H462', N, 11) + limb('M336 352L276 336L258 276', N, 14) + limb('M338 356L286 388L244 366', N, 14)
    return b + limb('M392 276L350 222L316 226', T, 18) + limb('M396 270L336 350', T, 46) + limb('M400 290L446 338L438 388', T, 18) + circle(414, 212, 34, A, N, 9)


def seated():
    """Sitting on the floor, one leg out, pulling a stretch band round the foot."""
    b = path('M48 428H312', N, 11) + path('M180 306Q240 300 290 338', C, 14)
    return b + limb('M112 394H262', N, 30) + limb('M270 392V350', A, 22) + limb('M110 262V376', T, 48) + limb('M112 274L176 306', T, 20) + circle(110, 188, 38, A, N, 9)


def cello(x, y):
    """160 wide and 400 high, with its bow across."""
    b = path('M80 372V404', N, 9) + path('M80 150Q36 150 34 190Q32 214 46 232Q26 258 22 296Q20 372 80 372T138 296Q134 258 114 232Q128 214 126 190Q124 150 80 150Z', N, 10, C)
    b += path('M62 34h-16M62 54h-16M98 34h16M98 54h16', N, 9) + rect(69, 40, 22, 190, N, 4, N, 4) + circle(80, 20, 15, C, N, 9) + path('M70 310L74 334H86L90 310Z', N, 4, N) + rect(64, 282, 32, 11, A, 2, N, 5)
    b += path('M80 228V284', P, 5) + path('M50 252q10 14 0 30M110 252q-10 14 0 30', N, 7)
    return group(b + path('M0 344L172 214', N, 15) + path('M4 341L168 217', A, 5), x, y)


def note_ticket(x, y, w, deg):
    s = w / 150
    b = path('M0 0h150v30a14 14 0 0 0 0 28v30H0V58a14 14 0 0 0 0-28Z', N, 9 / s, A) + group(path('M0 64V12L48 0V52', N, 11) + circle(-8, 66, 11, N, N, 2) + circle(39, 54, 11, N, N, 2), 56, 8, .85)
    return turn(group(b, x, y, s), deg, x + w / 2, y + w * .3)


def face(x, y, d, kind):
    s = d / 144; e = lambda a, b: circle(a, b, 8, N, N, 1); b = circle(72, 72, 68, A, N, 9 / s)
    if kind == 'awkward': b += e(48, 56) + e(96, 56) + path('M36 38l18-8M108 38l-18-8', N, 7) + circle(28, 82, 11, C, C, 0) + circle(116, 82, 11, C, C, 0) + path('M42 92H102Q100 118 72 118T42 92Z', N, 7, P) + path('M60 94v20M84 94v20', N, 4)
    if kind == 'doubt': b += e(48, 66) + e(98, 62) + path('M34 48l28 2M82 36q16-14 32-2', N, 9) + path('M48 106q24-14 50-6', N, 9)
    if kind == 'deadpan': b += e(46, 62) + e(98, 62) + path('M32 44h28M84 44h28M44 100h56', N, 9)
    if kind == 'sigh': b += path('M30 64q14 10 28 0M86 64q14 10 28 0M30 46l24-8M114 46l-24-8', N, 9) + f'<ellipse cx="72" cy="102" rx="12" ry="9" fill="{N}"/>'
    return group(b, x, y, s)


def hotel(x, y, w, h, rows=3, full=False, sign='star'):
    """A hotel with three windows a row, an open door and a sign on the roof."""
    top = y + h * .04; door = h * .25; rh = (h * .96 - door) / rows; cx = x + w / 2; b = rect(x + w * .25, y - 58, w * .5, 60, P, 8, N, 8) + rect(x, y, w, h, A, 8, N, 10)
    for r in range(rows):
        for k in range(3):
            wx, wy, ww, wh = x + w * .09 + k * w * .295, top + r * rh + rh * .1, w * .23, rh * .76
            b += rect(round(wx, 1), round(wy, 1), round(ww, 1), round(wh, 1), P, 4, N, 6)
            if full: b += path(f'M{wx + ww * .16:.1f} {wy + wh - 2:.1f}q0-{wh * .42:.1f} {ww * .34:.1f}-{wh * .42:.1f}t{ww * .34:.1f} {wh * .42:.1f}Z', N, 5, (T, C, T, N)[(r + k) % 4]) + circle(round(wx + ww / 2, 1), round(wy + wh * .36, 1), round(wh * .2, 1), A, N, 5)
    dw = w * .26; dx, dy = cx - dw / 2, y + h - door
    b += rect(dx, dy, dw, door, N, 2, N, 8) + path(f'M{dx} {dy}L{dx - w * .13} {dy + 12}V{y + h + 12}L{dx} {y + h}Z', N, 7, T)
    if sign == 'bell': return b + path(f'M{cx - 26} {y - 18}q0-26 26-26t26 26ZM{cx - 33} {y - 16}h66', N, 6, A)
    return b + at('star', cx - 21, y - 52, w=42)


def lock(x, y, w, opened=False):
    h = w * .8; r = w * .3; cx = x + w / 2
    sh = path(f'M{cx - r} {y}V{y - w * .46}a{r} {r} 0 0 1 {2 * r} 0v{w * .14}' if opened else f'M{cx - r} {y}V{y - w * .22}a{r} {r} 0 0 1 {2 * r} 0V{y}', N, w * .16)
    return sh + rect(x, y, w, h, T if opened else A, 12, N, 9) + circle(cx, y + h * .42, w * .09, N, N, 1) + path(f'M{cx} {y + h * .45}v{h * .25}', N, w * .09)


def bed_top(x, y, w, h, c=T):
    """A bed seen from above."""
    b = rect(x - 4, y - 4, w + 8, 26, N, 8, N, 6) + rect(x, y + 10, w, h - 10, P, 10, N, 9) + rect(x + w * .17, y + 30, w * .66, h * .18, P, 10, N, 7)
    return b + path(f'M{x} {y + h * .46}H{x + w}V{y + h - 12}Q{x + w} {y + h} {x + w - 12} {y + h}H{x + 12}Q{x} {y + h} {x} {y + h - 12}Z', N, 9, c) + path(f'M{x} {y + h * .6}H{x + w}', N, 7)


def bed_flat(x, y, w):
    """A small bed from the side."""
    h = w * .6
    return path(f'M{x} {y}V{y + h}M{x} {y + h * .72}H{x + w}V{y + h}', N, 8) + rect(x + 7, y + h * .34, w * .24, h * .3, C, 5, N, 5) + path(f'M{x + w * .36} {y + h * .72}V{y + h * .3}H{x + w - 12}Q{x + w} {y + h * .3} {x + w} {y + h * .5}V{y + h * .72}Z', N, 6, T)


def van(x, y, w, load='', c=T):
    """A delivery van, 0.62 as high as wide; load is drawn on its side, in a 148 by 108 space."""
    s = w / 240
    b = path('M166 36H206Q214 36 218 44L238 82V126H166Z', N, 9 / s, c) + path('M182 52H202L216 82H182Z', N, 6 / s, P) + rect(4, 4, 164, 122, P, 8, N, 9 / s)
    return group(b + group(load, 12, 11) + ''.join(circle(a, 128, 20, N, N, 4) + circle(a, 128, 7, P, P, 0) for a in (54, 196)), x, y, s)


def wide_book(x, y, w, h):
    m, r = x + w / 2, x + w
    return path(f'M{x} {y + h * .08}Q{x + w * .26} {y - h * .06} {m} {y + h * .12}Q{r - w * .26} {y - h * .06} {r} {y + h * .08}V{y + h * .94}Q{r - w * .26} {y + h * .84} {m} {y + h}Q{x + w * .26} {y + h * .84} {x} {y + h * .94}Z', N, 11, P) + path(f'M{m} {y + h * .12}V{y + h}', N, 9)


def mask(x, y, s, happy, c):
    b = path('M0 8Q60 28 120 8Q130 130 60 150Q-10 130 0 8Z', N, 9 / s, c)
    if happy: b += path('M24 56q14-16 28 0M68 56q14-16 28 0', N, 9) + path('M30 86Q60 98 90 86Q86 126 60 126T30 86Z', N, 6, P)
    else: b += path('M22 54q16 4 26-14M98 54q-16 4-26-14M26 66q12 8 24 0M70 66q12 8 24 0', N, 8) + path('M32 120Q34 88 60 88T88 120Q60 106 32 120Z', N, 6, P)
    return group(b, x, y, s)


def calculator(x, y, w):
    b = rect(x, y, w, w * 1.35, T, 14, N, 10) + rect(x + w * .13, y + w * .13, w * .74, w * .27, P, 6, N, 7)
    for r in range(3):
        for k in range(3): b += rect(round(x + w * .13 + k * w * .28, 1), round(y + w * .52 + r * w * .265, 1), round(w * .18, 1), round(w * .18, 1), A, 4, N, 5)
    return b


def gem(x, y, w):
    h = w * .86; g = y + h * .34
    return path(f'M{x + w * .24} {y}H{x + w * .76}L{x + w} {g}L{x + w / 2} {y + h}L{x} {g}Z', N, 10, T) + path(f'M{x} {g}H{x + w}M{x + w * .24} {y}L{x + w * .33} {g}L{x + w / 2} {y + h}L{x + w * .67} {g}L{x + w * .76} {y}M{x + w * .33} {g}L{x + w / 2} {y}L{x + w * .67} {g}', N, 6)


def pot(x, y, w):
    h = w * .56
    b = path(f'M{x - 2} {y + 42}h-20v26h20M{x + w + 2} {y + 42}h20v26h-20', N, 10) + path(f'M{x} {y}V{y + h - 34}Q{x} {y + h} {x + 34} {y + h}H{x + w - 34}Q{x + w} {y + h} {x + w} {y + h - 34}V{y}Z', N, 10, A)
    return b + rect(x - 10, y - 16, w + 20, 28, P, 14, N, 9)


def steam(x, y, n=3, c=T, sw=10, gap=34): return ''.join(path(f'M{x + k * gap} {y}q-14-14 0-28t0-28', c, sw) for k in range(n))


def hall(x, y, w, h):
    """A covered market: an arched glass roof over a row of arches."""
    r = y + h * .46; b = path(f'M{x} {r}Q{x + w * .08} {y} {x + w / 2} {y}T{x + w} {r}Z', N, 10, T) + path(f'M{x + w * .27} {r - 4}Q{x + w * .3} {y + 30} {x + w / 2} {y + 6}M{x + w * .73} {r - 4}Q{x + w * .7} {y + 30} {x + w / 2} {y + 6}M{x + w / 2} {y}V{r}', N, 6)
    b += rect(x + w * .04, r, w * .92, h * .54, P, 3, N, 10); g = w * .92 / 3; ww = g * .64
    return b + ''.join(path(f'M{x + w * .04 + k * g + g * .18:.1f} {y + h}V{r + h * .3:.1f}a{ww / 2:.1f} {ww / 2:.1f} 0 0 1 {ww:.1f} 0V{y + h}Z', N, 7, A) for k in range(3))


def stall(x, y, w, h, people=0, goods=True):
    """A market stall with a striped awning; people stand behind the counter."""
    aw = h * .3; ct = y + h * .68; g = w / 6; b = path(f'M{x + w * .07} {y + aw}V{y + h}M{x + w * .93} {y + aw}V{y + h}', N, 11)
    if people:
        ph = h * .52; pw = .7 * ph; gap = (w * .8 - people * pw) / max(1, people - 1)
        b += ''.join(fig(round(x + w * .1 + k * (pw + gap), 1), round(ct - ph * .78, 1), round(ph, 1), (T, C, A, N)[k % 4]) for k in range(people))
    if goods: r = w * .062; b += ''.join(circle(round(x + w * .17 + k * w * .132, 1), round(ct - r * .7, 1), round(r, 1), C, N, 6) for k in range(6))
    b += rect(x + w * .03, ct, w * .94, h * .32, A, 5, N, 9) + path(f'M{x + w * .03} {ct + h * .12}H{x + w * .97}', N, 6)
    return b + ''.join(path(f'M{x + k * g:.1f} {y}h{g:.1f}v{aw * .72:.1f}a{g / 2:.1f} {g / 2:.1f} 0 0 1 {-g:.1f} 0Z', N, 7, P if k % 2 else C) for k in range(6))


def pin(cx, y, w):
    h = w * 1.35; r = w / 2
    return path(f'M{cx} {y + h}Q{cx - r} {y + h * .64} {cx - r} {y + r}A{r} {r} 0 0 1 {cx + r} {y + r}Q{cx + r} {y + h * .64} {cx} {y + h}Z', N, 11, C) + circle(cx, y + r, r * .7, P, N, 8)


def cottage(x, y, w, c=A):
    h = w * 1.05
    return rect(x + w * .1, y + h * .42, w * .8, h * .58, c, 3, N, 7) + path(f'M{x} {y + h * .46}L{x + w / 2} {y}L{x + w} {y + h * .46}Z', N, 8, C) + rect(x + w * .37, y + h * .65, w * .26, h * .35, P, 2, N, 6)


def roast(x, y, w, smoke=True):
    """A joint burnt black, on a serving plate; 240 by 160 and the smoke above."""
    s = w / 240
    b = path('M0 124H240Q226 160 180 160H60Q14 160 0 124Z', N, 9 / s, P) + path('M190 92l30-20', N, 22) + path('M190 92l30-20', P, 9) + circle(224, 60, 9, P, N, 6) + circle(234, 76, 9, P, N, 6)
    b += path('M34 124Q24 48 100 42Q176 34 196 84Q204 106 196 124Z', N, 9, BLACK) + path('M74 62q-6 22 6 44M108 54q-6 26 6 52M142 56q-4 24 8 48', GREY, 8)
    return group(b + (steam(78, 26, 3, GREY, 10, 40) if smoke else ''), x, y, s)


def cat_sitting(x, y, s=1):
    """A cat sitting, from the front; 190 by 250."""
    b = path('M136 236Q196 246 190 190Q186 160 168 170Q160 178 166 196Q168 214 136 204Z', N, 8, A) + path('M46 110Q16 190 26 250H142Q152 190 122 110Z', N, 9, A) + path('M66 250V206M102 250V206', N, 8)
    b += path('M22 60L14 0L60 24H108L154 0L146 60Q150 130 84 132T22 60Z', N, 9, A) + circle(56, 66, 8, N, N, 1) + circle(112, 66, 8, N, N, 1) + path('M76 84H92L84 94ZM84 94v8M70 106q8 6 14-4 6 10 14 4', N, 5) + path('M46 88L4 82M46 98L6 106M122 88L164 82M122 98L162 106', N, 5)
    return group(b, x, y, s)


def quotes(x, y, s=1, close=False): return group(path('M0 0L22 26L0 52M-30 0L-8 26L-30 52' if close else 'M0 0L-22 26L0 52M30 0L8 26L30 52', C, 14), x, y, s)


def seat(x, y, left=True):
    """A chair from the side, its back on the left or on the right."""
    b = 'M0 0V150M0 84H60V150' if left else 'M60 0V150M60 84H0V150'
    return group(path(b, N, 13) + rect(-2, 74, 64, 18, A, 5, N, 7), x, y)


def glass_water(x, y, w):
    h = w * 1.5
    return path(f'M{x} {y}L{x + w * .14} {y + h}H{x + w * .86}L{x + w} {y}Z', N, 10, P) + path(f'M{x + w * .09} {y + h * .34}Q{x + w * .3} {y + h * .26} {x + w / 2} {y + h * .34}T{x + w * .91} {y + h * .34}L{x + w * .82} {y + h - 8}H{x + w * .18}Z', T, 4, T)


# ---------- the pictures ----------
def bath():
    return fig(75, 85, 250, T) + tub() + limb('M200 226L262 246', T, 20) + lens(330, 160, 58, 270, 244) + circle(267, 247, 17, A, N, 8) + ok(394, 48, 72) + at('sparkle', 140, 324, w=62) + at('sparkle', 318, 324, w=62)


def burnout(): return at('tired', 50, 96, w=176) + batt(56, 334, 150, 1, C) + go(234, 280, 250, N, 12, 18) + at('smile', 288, 96, w=176) + batt(294, 334, 150, 3, T)


def limits(): return files(50, 448, 7, 118) + path('M212 62V450', C, 20) + limb('M352 366L294 330', T, 24) + fig(322, 252, 198, T) + palm(230, 172, 148)


def signs():
    return ''.join(fig(x, 176, 108, c) for x, c in ((92, C), (218, T), (344, A))) + dark_cloud(136, 46, 240) + at('eye', 50, 324, w=220) + warn(308, 308, 148)


def difficult():
    trio = lambda x: fig(x, 330, 106, T) + fig(x + 88, 330, 106, A) + fig(x + 44, 344, 106, C)
    b = bub(50, 190, 76, 80, 88, 314, A, 9, 14) + text('!', 88, 254, 70, N, 0) + bub(136, 110, 80, 120, 170, 304, C, 9, 14) + text('!', 176, 202, 92, N, 0) + trio(48)
    return b + path('M234 246L282 278L234 310', N, 18) + at('heart', 228, 130, w=62) + bub(312, 140, 140, 104, 384, 310) + xx(330, 124, 434, 260) + trio(300)


def neighbour():
    b = rect(96, 66, 160, 386, P, 4, N, 12) + path('M96 66L50 88V464L96 452Z', N, 9, T) + circle(66, 280, 7, A, N, 4) + elder(106, 246, 200, C) + path('M256 452H300', N, 12)
    return b + bub(290, 62, 164, 124, 262, 240) + at('star', 330, 78, w=86) + text('84', 372, 404, 160, A, 7)


def vacant():
    b = rect(128, 84, 160, 170, C, 30, N, 11) + path('M208 254V300', N, 22) + path('M102 206V286M314 206V286M92 206h34M290 206h34', N, 15)
    return b + rect(50, 292, 412, 36, A, 8, N, 10) + rect(80, 328, 352, 122, T, 4, N, 10) + rect(176, 356, 160, 50, P, 6, N, 8) + ask(404, 244, 210)


def studies():
    return study(50, 82, 158, (.4, .7, 1)) + ok(80, 324, 98) + path('M228 190q18-24 36 0t36 0M228 228q18-24 36 0t36 0', N, 14) + study(324, 56, 136, (.75, .7, .8)) + study(324, 266, 136, (1, .5, .35))


def reins(): return horse(36, 120, .88) + path('M150 326Q250 400 360 342', C, 14) + circle(146, 324, 13, P, N, 8) + grip(340, 302, T) + ask(398, 250, 200)


def rules():
    b = fig(50, 220, 228, T) + todo(222, 60, 150, 310, 3, 2) + pencil(322, 306, 118, 222) + limb('M176 372L236 384', T, 24) + circle(250, 384, 20, A, N, 8)
    return b + rect(388, 246, 74, 200, N, 14, N, 8) + rect(394, 270, 62, 144, P, 4, P, 0) + circle(425, 340, 25, P, N, 8) + path('M425 340V324M425 340l10 6', N, 6) + circle(425, 430, 6, P, P, 0)


def otter_alarm(): return otter(52, 62) + siren(290, 240)


def fell(): return page(100, 66, 124) + page(56, 100, 144, '2') + go(206, 66, 312, T, 17, 26) + falling() + at('pain', 330, 372, w=76)


def sprain():
    strip = lambda x, y, w, h, deg: turn(rect(x, y, w, h, P, 8, N, 8), deg, x + w / 2, y + h / 2)
    b = foot(50, 92, 1.45) + strip(96, 176, 166, 40, -8) + strip(88, 226, 184, 42, 12) + strip(84, 276, 196, 42, -16)
    return b + limb('M262 262Q336 262 338 316T400 366Q440 366 426 318', P, 24) + at('pain', 246, 84, w=108) + bad(376, 60, 86)


def damp():
    b = at('rain', 60, 46, w=180) + foot(50, 206, 1.02) + at('pain', 96, 292, w=92)
    return b + at('pain', 346, 62, w=116) + path('M405 206V322M382 229L405 206L428 229M382 299L405 322L428 299', N, 13) + f'<g opacity=".4">{at("pain", 374, 354, w=62)}</g>'


def wakes():
    b = at('moon', 62, 54, h=136) + path('M54 236V446M54 408H458V446M458 408V330', N, 13) + rect(68, 318, 112, 56, P, 18, N, 9) + circle(142, 290, 50, A, N, 9)
    b += ''.join(circle(x, 284, 14, P, N, 6) + circle(x, 284, 5, N, N, 1) for x in (122, 162)) + path('M130 318q13-8 26 0', N, 7) + path('M180 404V350Q184 314 226 314H410Q450 316 452 356V404Z', N, 10, T)
    return b + at('pain', 346, 180, w=124)


def father(): return elder(56, 50, 224, N, False) + path('M134 274V300', N, 10) + at('knee', 58, 310, w=136) + todo(262, 62, 190, 340, 4, 0, T) + bad(330, 322, 136)


def physio(): return seated() + at('pain', 290, 356, w=64) + go(318, 366, 290, N, 11, 17) + ask(422, 350, 180)


def hours():
    b = at('sun', 66, 48, w=140) + fig(76, 208, 170, T) + ok(96, 388, 76) + at('moon', 324, 54, h=128) + fig(318, 208, 170, C) + ok(338, 388, 76)
    return b + path('M222 280H292M222 316H292', N, 15)


def competition(): return cello(50, 52) + go(230, 286, 330) + at('trophy', 302, 246, w=160) + ask(382, 210, 170)


def fixed(): return dial(210, 294, 154, None, (3, 6), T) + note(232, 320, .95, N) + ask(410, 196, 190)


def four(): return dial(178, 300, 128, (4, 0)) + go(320, 366, 300, N, 12, 18) + at('music_notes', 374, 246, w=88) + ask(398, 196, 160)


def ahead(): return fig(162, 170, 262, T) + go(146, 54, 330, N, 13, 22) + xx(66, 290, 136, 370, 16) + block(356, 464, 330, T, 28) + ok(354, 106, 116)


def tickets(): return note_ticket(56, 78, 220, -10) + note_ticket(92, 164, 220, 6) + xx(58, 62, 308, 284, 20) + face(294, 290, 168, 'awkward')


def locked(): return hotel(56, 128, 176, 310) + page(278, 72, 180, '2', 126) + lock(320, 304, 96) + go(290, 446, 424, N, 12, 18) + xx(340, 398, 394, 450, 14)


def beds(): return ''.join(bed_top(x, 220, 112, 224, c) for x, c in ((56, T), (200, T), (344, P))) + ok(62, 88, 100) + ok(206, 88, 100) + ask(400, 190, 170)


def deliver():
    bed = bed_flat(26, 54, 96)
    b = van(50, 70, 240, text('38', 74, 50, 60, C, 3) + bed) + go(304, 338, 148, N, 11, 17) + page(352, 78, 110, '28')
    return b + van(50, 290, 240, path('M74 4v38M55 23h38', N, 11) + bed) + go(304, 338, 368, N, 11, 17) + month_end(352, 298, 110)


def transport(): return van(48, 254, 244) + limb('M356 366L310 262', C, 20) + fig(326, 256, 194, C) + circle(310, 260, 18, A, N, 8) + coin(306, 190, 42) + coin(226, 128, 42) + path('M170 124Q118 138 116 224M92 202L116 228L140 204', N, 13)


def noon(): return at('pen_sign', 50, 120, w=220) + dial(366, 324, 92, (0, 0), (11, 12), C) + text('!', 366, 196, 140, C, 5)


def page_twelve():
    b = fig(96, 56, 190, T) + wide_book(50, 206, 412, 240) + lines(82, 262, 140, 5, 32, T, 9) + text('12', 358, 304, 88, C, 4)
    return b + rect(286, 322, 144, 78, A, 8, N, 8) + lines(306, 346, 104, 2, 30, N, 9) + ok(300, 64, 112)


def strong():
    b = bub(50, 60, 250, 160, 110, 262) + path('M90 140H190', N, 44) + text('!', 250, 182, 130, C, 5) + at('microphone', 320, 222, h=226)
    return b + path('M384 200Q384 138 324 136M346 112L322 136L346 160', N, 13) + bub(50, 300, 120, 76, 130, 420, T) + path('M78 338h64', P, 11) + bub(184, 318, 116, 76, 312, 418, A) + path('M210 356h64', P, 11)


def theatre(): return mask(54, 60, 1.16, True, A) + mask(130, 176, 1.16, False, T) + ok(54, 356, 100) + calculator(312, 128, 142) + xx(308, 120, 458, 328, 15)


def lonely():
    b = bub(50, 50, 150, 106, 120, 194) + at('star', 88, 66, w=76) + at('angry_face', 50, 208, w=152) + path('M216 232Q282 222 290 262M266 246L291 270L310 242', N, 12)
    return b + path('M366 366V448M340 448h52', N, 12) + fig(222, 288, 162, C) + rect(328, 348, 74, 18, P, 6, N, 8) + path('M462 266V448M406 448V368H462', N, 13) + rect(402, 356, 60, 20, A, 5, N, 7)


def from_back():
    b = path('M240 150L374 116V404L240 440Z', N, 10, P) + ''.join(path(f'M{262 + k * 22} {428 - k * 6}V{152 - k * 5}', T, 6) for k in range(5)) + path('M374 112V408', N, 16)
    b += rect(50, 150, 190, 290, T, 8, N, 11) + f'<g stroke-dasharray="11 9">{group(path("M55 4 70 38 107 42 79 67 87 104 55 85 23 104 31 67 3 42 40 38Z", N, 7, P), 90, 238, 1)}</g>' + path('M86 392h118', P, 12)
    return b + at('star', 356, 226, w=106) + path('M410 206Q400 60 270 62Q166 66 146 208M116 180L145 212L176 186', C, 15)


def declined():
    b = think(50, 50, 220, 160, ((130, 234, 13), (122, 262, 8))) + at('scales', 100, 84, w=118) + fig(56, 284, 166, T) + go(196, 252, 370)
    return b + palm(282, 222, 226) + bad(284, 92, 96) + at('heart', 396, 106, w=66)


def generous(): return bad(50, 54, 96) + at('contract', 56, 186, w=200) + stack(284, 430, 5, 84) + stack(374, 430, 9, 84) + at('star', 272, 96, w=116)


def worth():
    return bub(64, 58, 144, 124, 122, 218) + text('!', 136, 156, 112, C, 5) + fig(52, 228, 220, A) + path('M226 306H284M226 342H284', N, 16) + gem(306, 250, 156) + path('M384 222V178M318 234L294 200M450 234L460 200', A, 14)


def sunday():
    b = rect(50, 76, 412, 110, P, 12, N, 9) + ''.join(rect(63 + k * 56, 98, 48, 66, C if k == 6 else P, 6, N, 9 if k == 6 else 5) for k in range(7)) + path('M120 60v30M392 60v30', N, 10)
    b += fig(54, 250, 200, T) + fig(318, 250, 200, C) + turn(rect(150, 250, 30, 84, N, 10, N, 4) + path('M162 262h6', P, 5), 10, 166, 290) + limb('M178 406L166 350', T, 18) + circle(163, 330, 15, A, N, 7)
    return b + go(214, 298, 374) + at('heart', 222, 270, w=70)


def unready(): return bad(50, 60, 104) + todo(168, 66, 180, 380, 4) + at('heart', 368, 110, w=94) + at('tear', 378, 250, w=76)


def memory():
    b = think(126, 46, 260, 196, ((126, 246, 14), (110, 274, 8))) + rect(188, 80, 136, 106, A, 6, N, 9) + rect(206, 98, 100, 70, P, 2, N, 6) + at('heart', 228, 106, w=58)
    return b + fig(48, 296, 154, C) + fig(356, 296, 154, T) + paper(186, 284, 140, 166) + lines(208, 320, 88, 3, 32) + pencil(266, 392, 112, 46)


def begin():
    return paper(206, 56, 250, 396) + at('star', 226, 82, w=70) + path('M316 120H426', C, 24) + lines(236, 206, 190, 4, 54, '#d9d4ca', 9, 1) + block(48, 190, 120, T, 25)


def recipe(): return fig(228, 60, 220, T) + fig(318, 60, 220, C) + pot(246, 300, 186) + paper(50, 150, 156, 264) + at('heart', 92, 174, w=72) + lines(76, 272, 104, 4, 34)


def demolition():
    b = hall(50, 250, 220, 196) + path('M50 56H150L172 170', N, 10) + path('M228 246l-20 22 24 14-14 24', P, 9) + circle(178, 206, 44, N, N, 6) + path('M236 190l26-18M240 218l32 2', C, 11)
    return b + ''.join(cottage(290 + k * 58, 80 + (k == 1) * -14, 58, (T, A, P)[k]) for k in range(3)) + coin(330, 238, 42) + coin(426, 238, 42) + ask(380, 446, 210)


def thirty(): return text('30', 256, 184, 160, C, 7) + stall(50, 208, 412, 242, 5, False)


def nothing(): return face(50, 150, 196, 'doubt') + paper(282, 70, 172, 246) + bad(370, 250, 96) + pencil(250, 432, 190, 82)


def rehoused(): return stall(50, 130, 194, 290, 1, False) + go(258, 306, 290) + pin(388, 120, 148) + text('?', 388, 232, 108, A, 5)


def half():
    b = at('handshake', 50, 62, w=206) + circle(360, 136, 76, P, N, 10) + path('M360 60A76 76 0 0 1 360 212Z', N, 9, A) + text('€', 360, 172, 100, N, 0)
    return b + hall(50, 270, 230, 178) + path('M352 232V324Q352 366 310 366M330 346L308 366L330 386', N, 13) + text('½', 416, 424, 112, C, 5)


def yours(): return bub(116, 56, 280, 140, 256, 236) + ok(146, 80, 94) + bad(272, 80, 94) + official(180, 250, 200) + block(50, 166, 370, T, 23)


def accounts():
    b = wide_book(50, 210, 412, 240) + rect(86, 262, 138, 128, P, 4, N, 7) + path('M86 294h138M86 326h138M86 358h138M166 262v128', N, 6) + path('M104 278h44M184 278h22M104 310h44M184 310h22M104 342h44M184 342h22M104 374h44M184 374h22', T, 8)
    return b + text('€', 358, 384, 150, A, 6) + lock(110, 130, 80, True) + at('eye_crossed', 262, 58, w=190)


def motives():
    b = think(220, 46, 240, 180, ((386, 248, 14), (392, 274, 8))) + coin(300, 144, 36) + coin(376, 144, 36) + xx(268, 92, 408, 196, 17)
    return b + fig(60, 290, 160, C) + fig(334, 290, 160, T) + path('M122 268Q126 160 200 144M172 126L204 143L186 176', N, 13)


def full_hotel(): return hotel(58, 116, 232, 330, 3, True, 'bell') + page(346, 196, 112) + page(316, 226, 136, '2') + ok(336, 62, 100)


def own_words():
    return official(56, 232, 216) + bub(150, 60, 190, 142, 160, 236) + text('!', 244, 170, 124, C, 5) + path('M362 130Q456 150 450 262Q440 380 252 380M284 348L250 380L284 412', T, 19)


def tomatoes():
    b = stall(50, 62, 270, 300) + fig(190, 214, 234, T) + path('M374 326q0-40 30-40t30 40', N, 10) + ''.join(at('tomato', x, y, w=50) for x, y in ((384, 284), (358, 300), (408, 300)))
    return b + path('M344 338H462L450 448H356Z', N, 10, P) + at('tomato', 372, 360, w=62) + ok(362, 70, 96)


def whole(): return bub(50, 60, 412, 156, 110, 258) + quotes(108, 112) + quotes(404, 112, 1, True) + path('M160 138H334', N, 17) + circle(358, 140, 11, N, N, 1) + shears(150, 296) + xx(188, 276, 334, 448, 18)


def bold(): return roast(50, 220, 262) + at('star', 336, 70, w=120) + face(322, 290, 140, 'deadpan')


def inn():
    b = path('M74 190H260V448H74Z', N, 10, P) + path('M50 196L167 62L284 196Z', N, 11, C) + rect(92, 214, 80, 88, P, 4, N, 8) + circle(132, 244, 18, A, N, 7) + path('M105 298q0-31 27-31t27 31Z', N, 7, T)
    b += path('M188 446V352q0-28 28-28t28 28V446Z', N, 9, A) + path('M264 206H448M316 206v22M428 206v22', N, 10) + rect(304, 228, 136, 84, A, 8, N, 9) + bed_flat(318, 248, 66) + rect(394, 258, 24, 34, P, 4, N, 6) + path('M418 266h8v16h-8', N, 5)
    return b + go(222, 446, 400, N, 13, 22) + xx(312, 360, 392, 440, 17) + face(326, 56, 126, 'sigh')


def accent():
    b = group(bub(50, 226, 392, 160, 120, 440, N, 9, 34), 14, 14) + bub(50, 226, 392, 160, 120, 440, A, 10, 34) + path('M84 306q16-34 32 0t32 0 32 0', N, 13) + path('M316 306q16-34 32 0t32 0 32 0', N, 13)
    return b + path('M248 364V386', N, 10) + path('M214 178H274V300Q270 340 248 366Q214 330 214 300Z', N, 10, P) + path('M232 196V306', T, 7) + rect(222, 52, 44, 128, C, 14, N, 10) + circle(244, 84, 5, N, N, 1) + circle(244, 140, 5, N, N, 1)


def cat_slow(): return cat_sitting(48, 196, 1) + bub(208, 56, 250, 170, 196, 252) + at('snail', 242, 84, w=184) + at('heart', 300, 320, w=120)


def beware(): return ok(80, 62, 96) + glass_water(64, 198, 130) + warn(286, 58, 134) + roast(226, 254, 238, False)


PICTURES = {k: (wrap(f()), alt) for k, (f, alt) in {
    'fr-bath-inspected-v1': (bath, 'A person holding a magnifying glass over a clean bath, and a check mark.'),
    'fr-burnout-recovered-v1': (burnout, 'An exhausted face with an almost empty battery, then a smiling face with a full one.'),
    'fr-set-limits-v1': (limits, 'A high pile of files, a red line, and a person holding up a hand to stop it.'),
    'fr-know-the-signs-v1': (signs, 'Three people under one dark cloud, and below them an eye looking at a warning sign.'),
    'fr-difficult-over-silent-v1': (difficult, 'A team that argues, with a heart, is better than a team that says nothing.'),
    'fr-neighbour-eighty-four-v1': (neighbour, 'An elderly neighbour with a white bun at her door, speaking well, and the number 84.'),
    'fr-post-vacant-why-v1': (vacant, 'An empty chair behind a desk, and a question mark.'),
    'fr-studies-disagree-v1': (studies, 'One study with a check mark, and two others that show something only roughly like it.'),
    'fr-who-holds-reins-v1': (reins, "A horse's head, its reins in a hand, and a question mark above the hand."),
    'fr-own-rules-v1': (rules, 'A person writing their own list of three rules, next to a phone with a clock on it.'),
    'fr-otter-emergency-v1': (otter_alarm, 'An otter beside a flashing red emergency light with an exclamation mark.'),
    'fr-fall-two-years-ago-v1': (fell, 'Calendars with the number 2 and an arrow going back, and a person falling over.'),
    'fr-sprain-badly-treated-v1': (sprain, 'A painful ankle with a loose, badly wound bandage, and a no mark.'),
    'fr-pain-comes-goes-damp-v1': (damp, 'A sore foot under a rain cloud, and pain that goes from strong to faint and back.'),
    'fr-pain-wakes-night-v1': (wakes, 'The moon, a person wide awake in bed, and a pain mark over the foot of the bed.'),
    'fr-father-joint-pain-v1': (father, 'An older man with a painful joint, and an empty list with a no mark.'),
    'fr-physio-not-enough-v1': (physio, 'A person exercising a sore ankle with a stretch band, then a question mark.'),
    'fr-different-hours-v1': (hours, 'One person under the sun and one under the moon, equal, with a check mark for each.'),
    'fr-cello-competition-v1': (competition, 'A cello, an arrow to a trophy, and a question mark.'),
    'fr-fixed-hours-v1': (fixed, 'A clock with a few hours marked for music, and a question mark.'),
    'fr-play-from-four-v1': (four, "A clock at four, music from then on, and a question mark."),
    'fr-look-ahead-v1': (ahead, 'A person with a big arrow ahead and a check mark; the arrow back is crossed out.'),
    'fr-forget-tickets-v1': (tickets, 'Two concert tickets crossed out, and an embarrassed smile.'),
    'fr-second-cannot-move-v1': (locked, 'A hotel with its door open, the 2nd on a calendar locked with a padlock, and a crossed-out arrow.'),
    'fr-how-many-beds-v1': (beds, 'Three beds: two with a check mark, and a question mark over the third.'),
    'fr-deliver-thirty-eight-v1': (deliver, 'A van with 38 beds for the 28th, and a van with more beds for the last day of a month.'),
    'fr-transport-yours-v1': (transport, 'The other person paying for a delivery van with euro coins.'),
    'fr-written-before-noon-v1': (noon, 'A signed agreement, and a clock at twelve with the hour before it marked.'),
    'fr-limits-page-twelve-v1': (page_twelve, 'A person behind an open book with a marked passage on page 12, and a check mark.'),
    'fr-strong-word-interviews-v1': (strong, 'Speech bubbles recorded by a microphone, and the very strong word that comes out of them.'),
    'fr-theatre-not-accounts-v1': (theatre, 'Two theatre masks with a check mark, and a calculator crossed out.'),
    'fr-harsh-and-lonely-v1': (lonely, 'An angry face giving one star, then a person sitting alone opposite an empty chair.'),
    'fr-star-from-the-back-v1': (from_back, 'A star at the back of a thick report, and an arrow to its place on the front cover.'),
    'fr-thought-then-no-v1': (declined, 'A person weighing something up, then a raised hand with a no mark and a heart.'),
    'fr-generous-offer-v1': (generous, 'A no mark, a written offer, tall piles of coins and a star.'),
    'fr-frankness-value-v1': (worth, 'A person who speaks frankly equals a shining diamond.'),
    'fr-i-will-call-sunday-v1': (sunday, 'The last day of the week marked, and you phoning your friend, with a heart.'),
    'fr-never-ready-v1': (unready, 'A no mark, a list with nothing ticked, a heart and a tear.'),
    'fr-memory-write-together-v1': (memory, 'A framed photo with a heart in a thought, and two people writing on one sheet of paper.'),
    'fr-begin-here-v1': (begin, 'An arrow pointing to the first line of a sheet of paper, marked with a star.'),
    'fr-cook-her-recipe-v1': (recipe, 'A recipe with a heart, and two people side by side behind a cooking pot.'),
    'fr-demolition-cost-v1': (demolition, 'A wrecking ball hitting a market hall, houses, euro coins and a question mark.'),
    'fr-thirty-traders-v1': (thirty, 'A market stall with a row of traders, and the number 30.'),
    'fr-nothing-in-writing-v1': (nothing, 'A doubtful face, a completely blank sheet of paper with a no mark, and a pencil.'),
    'fr-rehoused-where-v1': (rehoused, 'A market stall, an arrow, and a map pin with a question mark in it.'),
    'fr-foundation-half-v1': (half, 'A handshake, half of a euro coin, and an arrow from it to a market hall.'),
    'fr-up-to-you-v1': (yours, 'An arrow pointing at an official, who has to choose between yes and no.'),
    'fr-accounts-public-v1': (accounts, 'An open account book with an open padlock, and a crossed-out eye.'),
    'fr-motives-not-mine-v1': (motives, 'One person puts a thought about money into another person\'s head, and it is crossed out.'),
    'fr-hotel-full-two-years-v1': (full_hotel, 'A hotel with a guest in every window, a check mark, and calendars with the number 2.'),
    'fr-his-own-words-v1': (own_words, "An official's words, and an arrow from them back to him."),
    'fr-buy-tomatoes-v1': (tomatoes, 'A person at a market stall with a bag full of tomatoes, and a check mark.'),
    'fr-quote-whole-sentence-v1': (whole, 'A whole sentence in quotation marks, and a pair of scissors crossed out.'),
    'fr-bold-roast-v1': (bold, 'A smoking roast burnt black, a star, and a completely straight face.'),
    'fr-still-in-the-inn-v1': (inn, 'A person inside an inn, the way out crossed out, and a sighing face.'),
    'fr-accent-knife-v1': (accent, 'A knife cutting into a thick speech bubble.'),
    'fr-cat-slow-answer-v1': (cat_slow, 'A sitting cat with a snail in its speech bubble, and a heart.'),
    'fr-water-yes-roast-beware-v1': (beware, 'A glass of water with a check mark, and a black roast under a warning sign.'),
}.items()}
