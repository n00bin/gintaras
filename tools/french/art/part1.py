"""Pictures for the French conversations, part 1 (60): first steps, cafe, station, Paris, shop, flat hunt, kettle, job, doctor, dinner."""
import math
from art_kit import *

B, W, G, L, BR, GOLD, GR, PALE = '#3b6fd8', '#ffffff', '#9aa3b2', '#a9e4ea', '#8a5a34', '#f0a132', '#2e8b57', '#d5dbe4'


# ---------- small tools ----------
def rot(body, deg, cx=0, cy=0): return f'<g transform="rotate({deg} {cx} {cy})">{body}</g>'
def flip(body, w): return f'<g transform="translate({w} 0) scale(-1 1)">{body}</g>'
def ell(x, y, rx, ry, fill=P, stroke=N, sw=8): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def ol(d, fill=T, w=16): return path(d, N, w + 13) + path(d, fill, w)          # an outlined limb
def right(x, y, n=60, c=N, w=10, h=18): return path(f'M{x} {y}h{n}m{-h} {-h} {h} {h}-{h} {h}', c, w)
def left(x, y, n=60, c=N, w=10, h=18): return path(f'M{x + n} {y}h{-n}m{h} {-h}-{h} {h} {h} {h}', c, w)
def xx(x, y, w, h, sw=14): d = f'M{x} {y}l{w} {h}M{x + w} {y}l{-w} {h}'; return path(d, P, sw + 7) + path(d, C, sw)
def words(t, x, y, size, fill=N): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial" font-size="{size}" font-weight="700" fill="{fill}">{t}</text>'
def bang(x, y, size=110): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial" font-size="{size}" font-weight="700" fill="{C}" stroke="{N}" stroke-width="4">!</text>'
def say(t, x, y, w, h, size=80): return bubble(x, y, w, h) + words(t, x + w / 2, y + h / 2 + size * .36, size)
def pal(x, y, s=1, c=T): return group(person(c), x, y, s)


# ---------- people ----------
def hair_short(): return path('M28 28q0-20 20-20t20 20q-7-11-20-11t-20 11Z', N, 5, N)
def pony(c=C, tall=0):
    """A woman with a ponytail; tall stretches the body."""
    return path('M62 14q30 2 22 48', N, 12) + circle(48, 28, 20, A) + hair_short() + path(f'M9 {120 + tall}V86q0-35 39-35t39 35v{34 + tall}Z', N, 8, c)
def mother(c=C): return path('M25 64V28a23 23 0 0 1 46 0v36Z', N, 8, N) + circle(48, 28, 18, A) + path('M31 24q10-2 17-11 7 9 17 11', N, 6) + path('M9 120V90q0-35 39-35t39 35v30Z', N, 8, c)
def father(c=T): return person(c) + hair_short()
def face0(): return circle(80, 80, 72, A)
def laugh(x, y, s=1): return group(face0() + path('M36 66l14-14 14 14M96 66l14-14 14 14', N, 8) + path('M42 88h76q-4 40-38 40T42 88Z', N, 7, C) + path('M50 92h60', W, 8) + drop(4, 72, .75, L) + drop(128, 72, .75, L), x, y, s)
def wink(x, y, s=1): return group(face0() + circle(54, 64, 8, N, N, 1) + path('M92 68q14-14 28 0M90 46q14-10 28-4', N, 8) + path('M44 94q36 44 74-6', N, 9), x, y, s)
def calm(x, y, s=1): return group(face0() + path('M38 68q14 12 28 0M94 68q14 12 28 0', N, 8) + path('M56 104q24 18 48 0', N, 8), x, y, s)
def wince(x, y, s=1): return group(face0() + path('M40 54l24 14-24 14M120 54 96 68l24 14', N, 8) + path('M48 116l11-12 11 12 11-12 11 12 11-12 11 12', N, 8), x, y, s)


# ---------- things ----------
def meter(x, y, s=1):
    return group(''.join(rect(k * 42, 80 - k * 18, 32, 40 + k * 18, C if k == 0 else P, 6) for k in range(5)), x, y, s)
def cube(x, y, s=1): return group(path('M0 24 50 0l50 24v56l-50 26L0 80Z', N, 9, W) + path('M50 50 100 24v56l-50 26Z', N, 7, G) + path('M0 24l50 26v56L0 80Z', N, 7, PALE) + path('M0 24 50 0l50 24-50 26Z', N, 7, W), x, y, s)
def coffee(x, y, s=1): return group(path('M112 46h20q18 0 18 19t-18 19h-20', N, 9) + path('M12 28h104v46q0 36-36 36H48q-36 0-36-36Z', N, 8, A) + path('M0 122h130', N, 9) + path('M36 12q-12-14 0-28M64 12q-12-14 0-28M92 12q-12-14 0-28', N, 7), x, y, s)
def croissant(x, y, s=1):
    """A crescent in seven rolls, the middle one on top, tips pointing down."""
    O = [(-196, 84), (-184, -14), (-124, -88), (-50, -122), (50, -122), (124, -88), (184, -14), (196, 84)]
    I = [(-196, 84), (-112, 26), (-74, -2), (-40, -12), (40, -12), (74, -2), (112, 26), (196, 84)]
    out = ''
    for k in (0, 6, 1, 5, 2, 4, 3):
        (ax, ay), (bx, by), (cx, cy), (dx, dy) = O[k], O[k + 1], I[k + 1], I[k]
        mx, my = (ax + bx) / 2, (ay + by) / 2; px, py = mx * 1.22, my * 1.22 - 14
        out += path(f'M{ax} {ay}Q{px:.0f} {py:.0f} {bx} {by}L{cx} {cy}Q{(cx + dx) / 2:.0f} {(cy + dy) / 2 + 10:.0f} {dx} {dy}Z', N, 10, GOLD)
        gx, gy = (mx + px) / 2, (my + py) / 2
        out += path(f'M{gx * .95:.0f} {gy * .9 + 4:.0f}L{(gx + (cx + dx) / 2) / 2:.0f} {(gy + (cy + dy) / 2) / 2:.0f}', '#ffd98f', 9)
    return group(out, x, y, s)
def trainfront(x, y, s=1): return group(path('M30 150 8 184M90 150l22 34M4 172h112', N, 8) + path('M8 150V44Q8 0 60 0t52 44v106Z', N, 8, T) + rect(24, 28, 72, 50, P, 10, N, 7) + path('M60 28v50', N, 6) + circle(32, 112, 10, A, N, 6) + circle(88, 112, 10, A, N, 6), x, y, s)
def eiffel(x, y, s=1):
    b = path('M80 34V4', N, 9) + path('M72 34Q70 170 4 300H44Q48 238 80 238T116 300H156Q90 170 88 34Z', N, 6, N)
    b += rect(62, 30, 36, 12, N, 3, N, 4) + rect(50, 112, 60, 14, N, 3, N, 4) + rect(30, 194, 100, 16, N, 3, N, 4)
    b += path('M80 60 75 106H85Z', P, 2, P) + path('M80 134 66 186H94Z', P, 3, P)
    return group(b, x, y, s)
def ffl(x, y, w, h, sw=8):
    """The French flag without a pole."""
    k = w / 3
    return rect(x, y, k, h, '#2b4fb0', 0, 'none', 0) + rect(x + k, y, k, h, W, 0, 'none', 0) + rect(x + 2 * k, y, k, h, '#ee4b43', 0, 'none', 0) + rect(x, y, w, h, 'none', 4, N, sw)
def jug(x, y, s=1):
    shape = 'M8 0 28 34 14 190q0 34 34 34h84q34 0 34-34L146 34V0Z'
    b = path('M150 62h30q34 0 34 46t-34 46h-18', N, 12) + path(shape, N, 10, W)
    b += path('M25 78 17 190q0 28 30 28h84q28 0 28-28L149 78Z', L, 4, L) + path(shape, N, 10) + path('M26 78h123', N, 6) + path('M46 110v62', W, 9)
    return group(b, x, y, s)
def water(x, y, s=1): return group(path('M0 0h104L92 150H12Z', N, 9, W) + path('M8 46h88l-8 97H16Z', L, 4, L) + path('M0 0h104L92 150H12Z', N, 9) + path('M5 44h94', N, 6) + path('M28 68l4 50', W, 8), x, y, s)
def steam(x, y, s=1, c=T): return group(path('M0 0q-18-20 0-40t0-40M44 0q-18-20 0-40t0-40M88 0q-18-20 0-40t0-40', c, 9), x, y, s)
def drumstick(x, y, s=1): return group(path('M108 92l44 34', N, 26) + circle(158, 122, 13, W, N, 6) + circle(146, 138, 13, W, N, 6) + path('M108 92l42 32', W, 13) + path('M18 70Q10 10 70 10t66 56q0 40-40 46-70 6-78-42Z', N, 8, GOLD) + path('M42 48q8-18 28-18', '#ffd27a', 9), x, y, s)
def broccoli(x, y, s=1): return group(path('M42 50v46h26V50', N, 7, '#8fd08a') + circle(30, 40, 24, GR, N, 7) + circle(80, 40, 24, GR, N, 7) + circle(55, 26, 28, GR, N, 7) + path('M30 46h50', GR, 18), x, y, s)
def fish(x, y, s=1): return group(path('M150 60 206 14v92Z', N, 9, T) + path('M0 60Q60-10 160 60 60 130 0 60Z', N, 9, T) + path('M62 24q22 36 0 72', N, 7) + circle(36, 52, 7, N, N, 1) + path('M92 44q10 16 0 32m26-26q8 10 0 20', N, 6), x, y, s)
def steak(x, y, s=1): return group(path('M10 80Q0 10 80 8t92 60q6 50-50 50-30 0-50 16T10 80Z', N, 10, W) + path('M26 78Q20 26 82 24t74 46q2 32-36 32-34 0-52 16T26 78Z', C, 4, '#e2544a') + circle(66, 62, 16, W, N, 7) + path('M106 50q22 2 26 18', W, 8), x, y, s)
def sunpage(x, y, s=1): return group(rect(0, 14, 130, 130, W, 12) + path('M0 18q0-4 8-4h114q8 0 8 4v26H0Z', N, 8, C) + path('M36 2v26M94 2v26', N, 9) + circle(65, 96, 17, A, N, 6) + path('M65 66v-6M65 126v6M35 96h-6M95 96h6M44 75l-5-5M86 75l5-5M44 117l-5 5M86 117l5 5', A, 7), x, y, s)
def railticket(x, y, s=1):
    b = path('M0 0h330v58a24 24 0 0 0 0 48v58H0v-58a24 24 0 0 0 0-48Z', N, 10, A)
    b += path('M96 144h138M110 132h110', N, 6) + trainfront(120, 16, .74)
    return group(b, x, y, s)
def rise(x, y, s=1): return group(path('M30 100a60 60 0 0 1 120 0Z', N, 9, A) + path('M0 100h180', N, 10) + path('M90 22V2M36 44 22 30M144 44l14-14M14 76-4 70M166 76l18-6', A, 10) + path('M30 126h120M60 148h60', T, 9), x, y, s)
def zz(x, y, s=1): return group(path('M0 34h28L0 70h28', T, 9) + path('M48 0h36L48 46h36', T, 10), x, y, s)
def sleeper(x, y, s=1, smile_=False):
    b = path('M0 10V190M340 80v110', N, 13) + rect(0, 124, 340, 38, W, 8, N, 9) + rect(14, 88, 104, 40, W, 16, N, 8)
    b += circle(74, 68, 38, A, N, 9) + path('M50 66q8 8 16 0M80 66q8 8 16 0', N, 7) + (path('M58 82q16 15 32 0', N, 7) if smile_ else path('M66 86h14', N, 7))
    b += path('M104 126q-6-64 60-64h110q66 0 66 64Z', N, 9, T) + path('M124 94q10-12 40-12', P, 8)
    return group(b, x, y, s)
def signpost(x, y, s=1): return group(path('M50 100V270', N, 13) + rect(0, 0, 100, 106, B, 12, N, 9) + words('?', 50, 84, 88, W), x, y, s)
def pile(x, y, s=1):
    b, fills = '', (A, T, W, C, A, W)
    for k, f in enumerate(fills):
        dx = (0, 10, -8, 6, -4, 12)[k]; yy = 180 - k * 32
        b += rect(dx + 4, yy, 170, 28, W, 3, N, 7) + path(f'M{dx + 16} {yy + 14}h146', G, 5) if f == W else path(f'M{dx} {yy + 28}V{yy + 6}h60l10-10h30l10 10h70v22Z', N, 8, f)
    return group(b, x, y, s)
def pin(x, y, s=1): return group(path('M50 140Q0 80 0 48a50 50 0 0 1 100 0q0 32-50 92Z', N, 9, C) + circle(50, 48, 18, W, N, 7), x, y, s)
def blank_clock(x, y, s=1): return group(circle(80, 80, 70, W, N, 11) + ''.join(circle(round(80 + 52 * math.sin(k * math.pi / 6), 1), round(80 - 52 * math.cos(k * math.pi / 6), 1), 4, N, N, 1) for k in range(12)), x, y, s)
def cheese(x, y, s=1): return group(path('M0 90 130 8q80 10 90 82Z', N, 9, '#ffd45a') + rect(0, 90, 220, 84, A, 4, N, 9) + circle(56, 134, 17, '#d98d00', N, 6) + circle(122, 122, 12, '#d98d00', N, 6) + circle(170, 146, 18, '#d98d00', N, 6) + ell(136, 56, 20, 11, '#d98d00', N, 6), x, y, s)
def wallet(x, y, s=1): return group(rect(14, -10, 92, 40, T, 4, N, 6) + rect(0, 8, 130, 88, BR, 12, N, 8) + path('M12 30h104', '#c98b54', 5) + rect(84, 38, 54, 34, '#c98b54', 10, N, 7) + circle(102, 55, 6, A, N, 4), x, y, s)
def cottage(x, y, s=1, w=240, h=200): return group(path(f'M6 86 {w / 2} 8l{w / 2 - 6} 78v{h - 10}H6Z', N, 9, W) + path(f'M-24 96 {w / 2} 0l{w / 2 + 24} 96', N, 14), x, y, s)
def bent_tree(x, y, s=1):
    """A leafy tree blown to the right, two leaves flying off."""
    blobs = ((88, 92, 42), (128, 58, 44), (180, 62, 42), (214, 92, 32), (166, 104, 42), (122, 112, 34))
    b = path('M0 232h150', N, 11) + path('M56 228q4-80 66-120', N, 34) + path('M56 226q4-80 66-120', BR, 18)
    b += ''.join(circle(*c, T, N, 20) for c in blobs) + ''.join(circle(*c, T, T, 1) for c in blobs) + path('M112 76q20-16 44-8M150 108q22 4 40-8', P, 8)
    return group(b + rot(ell(226, 152, 17, 9, T, N, 6), 24, 226, 152) + rot(ell(184, 186, 17, 9, T, N, 6), -14, 184, 186), x, y, s)
def wind(x, y, s=1): return group(path('M0 40h120q34 0 34-28t-28-24q-22 2-20 22M0 78h190M20 116h100q30 0 30 24t-26 22q-16-2-16-16', T, 11), x, y, s)
def lift(x, y, s=1):
    b = rect(0, 0, 220, 320, G, 10, N, 10) + rect(62, 14, 96, 52, N, 10, N, 4) + path('M88 52V28m-12 12 12-12 12 12', A, 8) + path('M132 28v24m-12-12 12 12 12-12', A, 8)
    b += rect(26, 82, 84, 238, PALE, 0, N, 8) + rect(110, 82, 84, 238, PALE, 0, N, 8) + path('M92 180v40M128 180v40', N, 7)
    return group(b, x, y, s)
def stairs(x, y, s=1, n=5, w=44, h=40):
    return group(path(f'M0 {n * h}V0' + ''.join(f'h{w}v{h}' for _ in range(n)) + 'Z', N, 10, A), x, y, s)
def month(x, y, s=1, head_=C, cell=W, edge=N, page=W, cols=5, rows=4, full=(), fullc=A, w=200, h=200, line=N):
    cw = (w - 24) / cols; ch = (h - 72) / rows
    b = rect(0, 14, w, h - 8, page, 14, edge, 10) + path(f'M4 52V28q0-10 10-10h{w - 28}q10 0 10 10v24Z', edge, 5, head_) + path(f'M{w * .28:.0f} 0v30M{w * .72:.0f} 0v30', line, 10)
    b += ''.join(rect(round(12 + c * cw + 3, 1), round(64 + r * ch + 2, 1), round(cw - 6, 1), round(ch - 6, 1), fullc if r in full else cell, 3, line, 4) for r in range(rows) for c in range(cols))
    return group(b, x, y, s)
def bigpage(t, x, y, s=1, head_=C, fill=N, size=96):
    """A month page with one large mark on it."""
    return group(rect(0, 14, 170, 170, W, 14, N, 10) + path('M4 60V28q0-10 10-10h142q10 0 10 10v32Z', N, 5, head_) + path('M48 0v32M122 0v32', N, 10) + words(t, 85, 122 + size * .36, size, fill), x, y, s)
def blocks(x, y, s=1):
    """A block of flats, wide windows, door."""
    return group(rect(0, 0, 170, 270, W, 6, N, 10) + path('M-10 0h190', N, 13) + ''.join(rect(22 + (k % 3) * 46, 24 + (k // 3) * 54, 32, 34, T, 3, N, 6) for k in range(9)) + rect(60, 196, 50, 74, A, 4, N, 8), x, y, s)
def flame(x, y, s=1): return group(path('M60 0q50 50 50 96a50 50 0 0 1-100 0q0-24 18-42 6 18 18 20 0-40 14-74Z', N, 9, '#ff8a3c') + path('M60 84q24 24 20 42-4 16-20 16t-20-16q-2-16 20-42Z', A, 3, A), x, y, s)
def bigdrop(x, y, s=1): return group(path('M54 0Q0 68 0 98a54 54 0 0 0 108 0Q108 68 54 0Z', N, 9, B) + path('M24 100q2 24 24 30', W, 9), x, y, s)
def goldkey(x, y, s=1): return group(path('M80 46h130v40M170 46v30', N, 30) + path('M80 46h130v40M170 46v30', A, 14) + circle(48, 46, 44, A, N, 9) + circle(48, 46, 17, P, N, 8), x, y, s)
def kettle(x, y, s=1, fill=C, light=None, shine=P):
    """An electric kettle (230 x 270) standing on its base."""
    dark = fill == W or fill == C
    b = path('M156 56q70-14 66 56-2 60-46 84', N, 30) + path('M156 56q70-14 66 56-2 60-46 84', G if fill == W else fill, 13)
    b += path('M44 62 6 40 34 120Z', N, 10, fill) + path('M46 44h120l24 182H26Z', N, 10, fill) + path('M58 44q0-26 48-26t48 26Z', N, 9, fill) + circle(106, 12, 11, N, N, 3)
    b += rect(12, 232, 196, 28, N if dark else G, 8, N, 8) + path('M62 86 54 190', shine, 10)
    if light: b += circle(142, 190, 32, '#ffe58a', 'none', 0) + circle(142, 190, 16, A, N, 6) + path('M142 146v-14M110 168l-11-9M174 168l11-9', A, 8)
    else: b += rect(126, 186, 34, 18, N if dark else G, 5, N, 4)
    return group(b, x, y, s)
def coldtherm(x, y, s=1): return group(path('M26 30a24 24 0 0 1 48 0v130a44 44 0 1 1-48 0Z', N, 10, W) + circle(50, 196, 28, B, B, 1) + path('M50 196v-44', B, 18) + path('M92 40h22M92 72h22M92 104h22', N, 7), x, y, s)
def shield(x, y, s=1): return group(path('M80 0q36 26 78 24 8 106-78 160Q-6 130 2 24 44 26 80 0Z', N, 10, T) + path('M44 88l26 28 46-54', W, 18), x, y, s)
def flagbook(x, y, s=1): return group(path('M150 30Q80-10 0 12v170q80-22 150 18 70-40 150-18V12Q220-10 150 30Z', N, 10, W) + path('M150 30v170', N, 8) + path('M28 52q50-10 94 10M28 88q50-10 94 10M28 124q50-10 94 10', N, 8) + ffl(178, 46, 96, 78, 7), x, y, s)
def ankle(x, y, s=1):
    """A lower leg and a bare foot, toes to the right; the ankle bone is near (64,170)."""
    b = path('M22 0Q16 80 26 128 2 170 8 208q4 32 40 32h172q34 0 34-28t-40-38q-64-14-92-44-14-50-12-130Z', N, 11, A)
    return group(b + path('M214 212q4-10 0-20M236 210q2-6 0-12', N, 6), x, y, s)
def finger(x, y, s=1):
    """A hand with one finger pointing left; the fingertip is at (0,18)."""
    b = rect(168, -10, 56, 130, T, 8, N, 9) + rect(84, 0, 90, 112, A, 26, N, 9) + ''.join(rect(62 + k * 6, 28 + k * 27, 62, 30, A, 15, N, 8) for k in (2, 1, 0)) + rect(0, 0, 132, 36, A, 18, N, 9)
    b += path('M118 5h30v84h-30Z', A, 8, A) + path('M152 34q-40-6-46 26', N, 8)
    return group(b, x, y, s)
def coin(x, y, r=38): return circle(x, y, r, A, N, 9) + words('€', x, y + r * .42, r * 1.2)
def waver(x, y, s=1):
    b = path('M20 190V110q0-46 50-46t50 46v80Z', N, 10, T) + circle(70, 36, 32, A, N, 9)
    return group(b + ol('M106 112 152 90 164 34', T, 16) + circle(166, 20, 19, A, N, 8) + path('M198 4q10 18 4 38M220-8q16 28 8 60', C, 9), x, y, s)
def pot(x, y, s=1): return group(path('M-26 62h26M200 62h26', N, 16) + rect(0, 34, 200, 116, C, 22, N, 10) + path('M22 28q78-40 156 0', N, 9, C) + path('M-6 34h212', N, 14) + circle(100, 2, 11, N, N, 3) + path('M24 70v42', P, 9), x, y, s)
def bowed(x, y, s=1):
    """An apology: head down, hands together."""
    b = path('M20 170V104q0-44 46-44t46 44v66Z', N, 9, T) + circle(88, 40, 30, A, N, 9) + path('M74 40q6 6 12 0M98 40q6 6 12 0M86 58q8-7 16 0', N, 5) + ol('M44 112l40 18 34-40', T, 12)
    return group(b, x, y, s)
def puff(x, y, s=1): return group(path('M16 44Q-4 42 0 24T24 12Q34-6 54 4q18-2 20 18 10 22-14 24Z', N, 6, W), x, y, s)
def cloudy(x, y, w=200, h=120): return path(f'M{x + w * .2:.0f} {y + h}Q{x - w * .06:.0f} {y + h} {x} {y + h * .68:.0f}T{x + w * .16:.0f} {y + h * .3:.0f}Q{x + w * .26:.0f} {y - h * .12:.0f} {x + w * .52:.0f} {y + h * .08:.0f}Q{x + w * .86:.0f} {y - h * .1:.0f} {x + w * .9:.0f} {y + h * .34:.0f}Q{x + w * 1.08:.0f} {y + h * .5:.0f} {x + w:.0f} {y + h * .8:.0f}Q{x + w * .94:.0f} {y + h} {x + w * .8:.0f} {y + h}Z', N, 9, W)


# ---------- figures with arms and legs ----------
def man(headxy, torso, arms=(), legs=(), c=T, r=26, back=()):
    b = ''.join(ol(d, c, 14) for d in back) + ''.join(path(d, N, 20) for d in legs) + path(torso, N, 56) + path(torso, c, 38)
    return b + circle(*headxy, r, A, N, 9) + ''.join(ol(d, c, 14) for d in arms)


def scenes():
    S = {}
    def add(name, body, alt): S[name] = (wrap(body), alt)

    add('fr-little-french-v1', say('FR', 52, 62, 250, 150, 92) + meter(70, 290, 1.15) + pal(330, 225, 1.5),
        'A French speech bubble, a level meter with only the first bar filled, and a person.')
    add('fr-say-in-french-v1', tree(46, 100, 1.55) + right(218, 180, 44) + say('FR', 280, 74, 182, 130, 78) + q(372, 420, 170),
        'A tree, an arrow to a French speech bubble, and a question mark.')
    add('fr-no-sugar-v1', coffee(48, 178, 1.42) + cube(286, 140, .98) + cube(352, 238, .98) + xx(290, 138, 160, 206, 17),
        'A steaming cup of coffee beside two sugar cubes crossed out.')
    add('fr-croissant-v1', ell(256, 350, 204, 74, W, N, 10) + ell(256, 344, 146, 42, P, G, 6) + croissant(256, 258, .92), 'A croissant on a plate.')
    add('fr-where-station-v1', rect(52, 250, 110, 180, A, 4, N, 10) + rect(350, 250, 110, 180, A, 4, N, 10) + ''.join(rect(x, 290, 38, 60, W, 4, N, 7) for x in (74, 400)) + path('M126 430V226Q126 96 256 96T386 226V430Z', N, 11, W) + path('M172 430V290q0-74 84-74t84 74v140Z', N, 9, PALE) + circle(256, 160, 34, A, N, 9) + circle(256, 160, 5, N, N, 1) + trainfront(191, 244, 1.06) + path('M44 434h424', N, 11) + q(416, 178, 140),
        'A train station building with a train in front and a question mark.')
    add('fr-at-eleven-v1', clock_at(62, 62, 2.42, 11), "A clock showing eleven o'clock.")
    add('fr-live-paris-v1', yes(38, 42, .8) + eiffel(92, 80, 1.2) + house(290, 248, 1.0), 'A green check, the Eiffel Tower and a house.')
    add('fr-like-france-v1', heart(256, 134, 1.35) + path('M128 226v236', N, 14) + ffl(134, 234, 258, 160, 9), 'A red heart above the French flag.')
    add('fr-water-jug-v1', jug(52, 120, 1.25) + water(340, 220, 1.12), 'A glass jug of water and a glass of water.')
    add('fr-dish-of-day-v1', yes(34, 36, .8) + sunpage(318, 50, 1.05) + steam(176, 226, .9) + ell(250, 350, 200, 90, W, N, 10) + ell(250, 346, 150, 60, P, G, 6) + drumstick(128, 258, 1.05) + broccoli(292, 268, .9) + broccoli(330, 306, .7),
        'A green check, a steaming plate of food and a calendar page with a sun.')
    add('fr-no-meat-fish-v1', steak(60, 66, 1.12) + xx(62, 58, 184, 170, 18) + ell(330, 380, 130, 50, W, N, 10) + fish(214, 290, 1.14) + q(372, 236, 190), 'Meat crossed out, and a fish on a plate with a question mark.')
    add('fr-return-ticket-v1', right(80, 110, 352, C, 18, 30) + left(80, 186, 352, T, 18, 30) + railticket(66, 246, 1.15), 'A train ticket with one arrow going there and one arrow coming back.')
    add('fr-one-way-ticket-v1', right(80, 148, 352, C, 18, 30) + railticket(66, 246, 1.15), 'A train ticket with a single arrow going there.')
    add('fr-tomorrow-morning-v1', nextday_cal(44, 36, 1.4) + rise(208, 258, 1.36), 'A calendar with an arrow to the next day, and a rising sun.')
    add('fr-ten-get-up-late-v1', clock_at(44, 44, 1.2, 10) + sun(336, 64, 1.1) + sleeper(62, 254, 1.06) + zz(206, 200, .9), 'A clock showing ten, and a person still asleep in bed under a high sun.')
    add('fr-which-platform-v1', banknote(50, 58, 1.1) + right(232, 102, 70) + trainfront(96, 194, 1.36) + signpost(330, 148, 1.12) + path('M290 452h172', N, 12), 'Money being handed over, then a train beside a platform sign with a question mark.')
    add('fr-too-small-bigger-v1', right(48, 130, 50, C, 13, 18) + left(228, 130, 50, C, 13, 18) + jacket(114, 72, .72, B) + path('M162 206v70q0 60 50 60h30m-22-22 22 22-22 22', N, 11) + jacket(254, 222, 1.55, B) + q(388, 196, 130),
        'A small blue jacket squeezed by two arrows, then a bigger blue jacket with a question mark.')
    add('fr-busy-and-you-v1', smile(44, 44, .86) + pile(60, 240, .98) + right(264, 340, 50) + pal(332, 266, 1.4, C) + q(400, 236, 140), 'A smile, a tall pile of work, and a question to the other person.')
    add('fr-start-work-nine-v1', clock_at(44, 44, 1.75, 9) + path('M338 190q44 10 44 70m-20-18 20 20 20-20', N, 11) + group(briefcase(), 250, 266, 1.32), 'A clock showing nine and a briefcase.')
    add('fr-parents-sister-v1', yes(34, 36, .8) + group(father(), 42, 206, 1.62) + group(mother(), 180, 206, 1.62) + group(pony(B), 336, 246, 1.32), 'A green check, two parents and a young woman.')
    add('fr-tall-funny-v1', group(pony(C, 130), 108, 58, 1.48) + path('M78 70V430M54 96l24-28 24 28M54 404l24 28 24-28', C, 13) + laugh(272, 176, 1.2), 'A tall young woman beside a height arrow, and a laughing face.')
    add('fr-young-kind-v1', group(pony(C), 42, 176, 1.66) + sprout(196, 258, 1.32) + smile(312, 238, .94) + heart(388, 150, .98), 'A young woman with a green sprout, and a smiling face with a heart.')
    add('fr-good-idea-where-meet-v1', bulb(66, 80, .95) + pal(52, 262, 1.45) + pal(336, 262, 1.45, C) + pin(204, 272, 1.06) + q(256, 250, 130), 'A light bulb, two people with a map pin between them, and a question mark.')
    run = man((96, 30), 'M84 78 70 128', ('M86 78l40 26 30-20',), ('M70 140l40 24-6 52', 'M66 140l-18 42-46 4'), T, back=('M80 78 40 96 26 130',))
    add('fr-never-late-v1', wink(44, 52, .96) + group(run, 172, 232, 1.02) + blank_clock(346, 84, .8) + xx(196, 92, 262, 350, 16), 'A winking face, and a person running after a clock, crossed out.')
    add('fr-bought-cheese-v1', yes(34, 36, .8) + coin(84, 330) + coin(150, 330) + coin(117, 272) + right(200, 302, 42) + cheese(258, 190, .92), 'A green check, coins and an arrow to a piece of cheese.')
    oops = path('M20 190V110q0-46 50-46t50 46v80Z', N, 10, T) + circle(70, 40, 32, A, N, 9) + circle(60, 40, 4, N, N, 2) + circle(82, 40, 4, N, N, 2) + ell(72, 55, 5, 6, N, N, 1) + ol('M108 120 138 76 104 30', T, 14)
    add('fr-forgot-wallet-v1', no(34, 36, .8) + group(oops, 44, 206, 1.15) + cottage(250, 146, .86) + wallet(296, 284, .86), 'A red cross, a person with a hand to the head, and a wallet left inside a house.')
    add('fr-windy-tired-v1', sun(50, 50, 1.2) + xx(62, 62, 96, 96, 13) + wind(214, 70, .96) + bent_tree(54, 206, 1.04) + tired(316, 296, .94), 'The sun crossed out, a tree bending in the wind, and a tired face.')
    add('fr-last-night-slept-well-v1', calendar_back(44, 40, 1.15) + moon(364, 66, 1.05) + sleeper(62, 250, 1.06, True) + zz(214, 208, .8), 'A calendar with an arrow back one day, a moon, and a person sleeping with a smile.')
    add('fr-lift-question-v1', lift(66, 76, 1.12) + q(388, 320, 210), 'A lift with up and down arrows and a question mark.')
    add('fr-thanks-good-night-v1', heart(116, 126, .95) + waver(110, 192, 1.36) + moon(360, 60, 1.05) + sparkle(296, 60, 1.0) + sparkle(322, 152, .8), 'A red heart, a person waving and a moon.')
    throat = path('M96 462v-30q0-64 84-70h152q84 6 84 70v30Z', N, 11, T) + path('M206 250v116q50 40 100 0V250Z', N, 10, A) + circle(256, 164, 108, A, N, 11) + path('M190 140l38-18M322 140l-38-18', N, 10) + circle(220, 162, 8, N, N, 2) + circle(292, 162, 8, N, N, 2) + path('M218 220q38-30 76 0', N, 10)
    add('fr-sore-throat-v1', throat + pain(194, 270, 1.55), 'A pained face with a red pain mark at the throat.')
    hack = path('M70 440V330q0-80 92-80t92 80v110Z', N, 11, T) + circle(178, 186, 74, A, N, 11) + path('M150 158l30 12-30 12M222 158l-26 12 26 12', N, 9) + ol('M110 350q40 60 90-20l30-72', T, 24) + circle(238, 228, 27, A, N, 9)
    add('fr-no-coughing-v1', no(30, 30, .78) + group(hack, 48, 44, .93) + puff(324, 190, .85) + puff(392, 236, .95) + puff(330, 288, .8) + path('M316 172l34-34M396 200l42-24M404 312l40 22M312 344l26 32', C, 11), 'A red cross, and a person coughing hard.')
    add('fr-yes-no-love-paris-v1', yes(34, 130, .95) + no(34, 266, .95) + eiffel(176, 74, 1.22) + heart(394, 158, 1.05), 'A green check and a red cross, then a heart beside the top of the Eiffel Tower.')
    add('fr-next-year-summer-v1', yes(34, 36, .8) + bigpage('+1', 46, 200, 1.0, C, N, 82) + right(232, 300, 50) + sun(310, 78, 1.3) + group(suitcase(0, 0), 298, 286, 1.12), 'A green check, a calendar page marked +1, and an arrow to a big sun above a suitcase.')
    add('fr-maybe-you-travel-v1', shrug(40, 246, 1.28) + pal(348, 300, 1.22, C) + cloudy(230, 60, 226, 160) + circle(384, 246, 11, W) + circle(394, 274, 7, W) + globe(258, 98, .66) + plane(354, 112, .48) + q(292, 440, 150), 'A person shrugging, then another person thinking of a globe and a plane, with a question mark.')
    hands = path('M60 300q-34 4-30 40 6 60 60 78l40 14v40h96v-60q0-40-40-56l-74-26Q80 300 60 300Z', N, 11, A)
    add('fr-never-take-care-v1', cloudy(64, 62, 160, 92) + circle(86, 176, 9, W) + xx(64, 54, 150, 120, 16) + group(flip(hands, 512) + hands, 26, -4, .9) + heart(256, 290, 1.38), 'A thought cloud crossed out, and two hands holding a heart.')
    add('fr-next-month-v1', month(46, 46, .98, '#e3e6ea', P, G, P, line=G) + path('M276 136q96 0 96 84m-26-24 26 26 26-26', N, 13) + month(262, 256, .98, T, A, GR), 'Two month calendars with an arrow from the first to the second.')
    room = rect(0, 0, 210, 220, '#ffe9b8', 8, N, 10) + rect(40, 26, 130, 100, L, 4, N, 8) + path('M105 26v100M40 76h130', N, 7) + sofa(36, 138, .68)
    add('fr-pretty-quiet-v1', star(92, 50, 1.45) + group(room, 46, 190, 1.0) + house(276, 330, .52) + house(372, 330, .52) + speaker(278, 196, .74) + xx(272, 186, 102, 100, 13) + q(424, 286, 130), 'A bright room with a star, and a street with the noise crossed out and a question mark.')
    add('fr-bills-included-v1', blocks(58, 116, 1.14) + path('M284 300h50M309 275v50', N, 14) + bigdrop(356, 144, .9) + flame(350, 310, .92) + q(312, 196, 150), 'A block of flats with a plus, a water drop and a flame, and a question mark.')
    add('fr-work-two-weeks-v1', yes(34, 36, .8) + group(briefcase(), 42, 232, 1.15) + month(242, 130, 1.0, C, W, N, W, 7, 5, (1, 2), A, 222, 250), 'A green check, a briefcase, and a calendar with two full weeks marked.')
    add('fr-like-take-flat-v1', heart(116, 140, 1.08) + blocks(212, 54, 1.08) + goldkey(60, 366, 1.16) + yes(340, 352, .86), 'A heart, a block of flats, a key and a green check.')
    add('fr-kettle-broken-v1', calendar_back(42, 36, 1.1) + kettle(206, 170, 1.06) + no(40, 262, 1.0), 'A calendar with an arrow back one day, and an electric kettle with a red cross.')
    add('fr-kettle-cold-water-v1', kettle(46, 120, 1.15, C, True) + coldtherm(336, 70, .92) + snowflake(336, 320, .95), 'A kettle with its light on, but a low blue thermometer and a snowflake.')
    add('fr-no-receipt-paid-card-v1', receipt(70, 142, 1.35) + xx(58, 150, 172, 210, 18) + card(262, 180, .98) + yes(320, 300, 1.0), 'A receipt crossed out, and a bank card with a green check.')
    add('fr-exchange-kettle-v1', kettle(46, 210, .78) + kettle(286, 210, .78, W, None, G) + no(50, 96, .62) + star(368, 96, 1.0) + path('M190 110q62-60 132 0m-6-28 6 28-28 4', N, 11) + path('M322 440q-62 46-132 0m6 26-6-26 28-4', N, 11), 'Two kettles with arrows going both ways between them.')
    add('fr-black-guaranteed-v1', kettle(44, 142, 1.08, '#25345d', None, G) + shield(322, 244, .88) + q(390, 208, 160), 'A black kettle, and a guarantee shield with a question mark.')
    add('fr-paris-month-learning-v1', eiffel(78, 48, .74) + bigpage('1', 284, 50, 1.0, T, C, 110) + flagbook(116, 280, .93), 'The Eiffel Tower, a calendar marked 1, and a book with the French flag colours.')
    waiter = path('M20 220V106q0-46 50-46t50 46v114Z', N, 10, T) + path('M46 220v-70h48v70', N, 8, W) + circle(70, 34, 30, A, N, 9) + ol('M112 116q50 20 56-34', T, 16) + path('M104 76h136', N, 12) + path('M126 70q0-50 46-50t46 50Z', N, 9, PALE) + circle(172, 14, 7, N, N, 3)
    add('fr-worked-restaurant-v1', no(32, 34, .78) + past_arrow(282, 62, 1.0) + group(waiter, 58, 196, 1.1) + ell(394, 330, 68, 20, A, N, 9) + path('M394 350v76M358 434h72', N, 12), 'A red cross, an arrow back in time, and a person carrying a covered dish in a restaurant.')
    add('fr-calm-english-v1', calm(44, 206, 1.2) + say('EN', 232, 72, 230, 160, 96) + star(318, 290, 1.45), 'A calm face, and a large English speech bubble with a star.')
    wk = rect(52, 92, 408, 340, W, 18, N, 11) + path('M56 152V108q0-12 12-12h376q12 0 12 12v44Z', N, 5, T) + path('M148 66v50M364 66v50', N, 13)
    wk += ''.join(rect(72 + k * 54, 172, 42, 54, P, 5, N, 6) for k in range(7)) + ''.join(rect(72 + k * 54, 298, 42, 62, A if k == 0 else P, 5, N, 8 if k == 0 else 6) for k in range(7))
    wk += path('M255 200q-24 60-142 78m24-24-24 24 30 14', C, 13)
    add('fr-from-next-monday-v1', wk + right(78, 396, 354, GR, 16, 20), 'A calendar with an arrow to the first day of the next week, and an arrow onwards.')
    fall = man((20, 40), 'M66 70 110 100', ('M60 74 70 18', 'M72 92 30 116'), ('M122 104l44-30 34-34', 'M122 108l60 4 36-26'), T)
    add('fr-fell-stairs-v1', stairs(48, 190, 1.0, 6, 68, 42) + group(fall, 168, 112, 1.08) + path('M118 130q12-34 44-48M86 114q14-38 48-58', C, 10) + bang(434, 180, 150), 'A person falling down a staircase.')
    add('fr-last-night-ankle-v1', calendar_back(42, 36, 1.1) + moon(330, 56, 1.1) + ankle(196, 212, 1.02) + pain(196, 324, 1.1), 'A calendar with an arrow back one day, a moon, and a foot with a pain mark on the ankle.')
    walk = man((120, 48), 'M116 106 112 180', ('M118 106l44 40 34-6',), ('M110 196l48 56 14 70h26', 'M108 196l-22 64-40 56 18 16'), T, 32, ('M112 106 76 148 60 190',)) + path('M110 42l12-6M130 35l12 6M117 63q10-10 20 0', N, 5)
    add('fr-walk-hurts-v1', yes(34, 36, .85) + group(walk, 150, 74, 1.06) + pain(290, 340, 1.1), 'A green check, and a person walking with a red pain mark on the ankle.')
    hop = man((100, 46), 'M100 104 100 176', ('M100 104 64 130 20 112',), ('M92 190v130h26', 'M108 190l44 34-20 56 26 12'), T, 32, ('M106 106l40 30 6 40',)) + path('M83 42l14-7M105 35l14 7M90 63q11-10 22 0', N, 5)
    add('fr-hardly-walk-v1', no(34, 32, .8) + rect(56, 168, 42, 272, G, 4, N, 9) + group(hop, 88, 92, 1.04) + pain(216, 336, .8) + path('M44 440h424', N, 11) + ell(334, 414, 27, 12, N, N, 2) + path('M390 414h1M424 414h1M458 414h1', G, 13), 'A red cross, and a person standing on one leg and holding on to a wall, with only one footprint ahead.')
    add('fr-ouch-right-there-v1', ankle(44, 170, 1.12) + pain(60, 296, 1.15) + rot(finger(138, 318, 1.02), -22, 138, 336) + wince(316, 48, .92) + bang(256, 176, 150), 'A finger pressing on an ankle with a pain mark, an exclamation mark and a wincing face.')
    todo = rect(0, 0, 170, 230, W, 12, N, 10) + rect(50, -16, 70, 30, A, 8, N, 8) + ''.join(rect(22, 40 + k * 60, 34, 34, P, 5, N, 7) + path(f'M76 {57 + k * 60}h70', N, 8) for k in range(3))
    relief = face0() + path('M38 66q14-14 28 0M94 66q14-14 28 0', N, 8) + path('M48 92q32 36 64 0', N, 9)
    add('fr-relieved-what-to-do-v1', group(relief, 40, 170, 1.24) + group(todo, 272, 206, 1.06) + q(364, 178, 150), 'A relieved, smiling face, and a to-do list with a question mark.')
    add('fr-no-lift-v1', lift(54, 100, .94) + xx(50, 100, 214, 300, 20) + stairs(284, 190, 1.0, 5, 35, 42), 'A lift crossed out, and a staircase.')
    add('fr-missed-bus-v1', bowed(46, 222, 1.2) + blank_clock(64, 56, .82) + bus_side(262, 270, 1.08) + path('M224 300h24M214 330h34M224 360h24', T, 10) + no(290, 100, 1.0), 'A person apologising, and a bus driving away.')
    sniff = face0() + path('M38 66q14 12 28 0M94 66q14 12 28 0', N, 8) + path('M80 78q12 14-2 18', N, 7) + path('M52 108q28 24 56 0', N, 8)
    add('fr-smells-good-what-v1', group(sniff, 42, 96, 1.1) + pot(232, 300, .95) + path('M300 280q30-46-14-60t-60-18M350 280q30-70-30-100t-92-28M400 282q10-60-20-80', T, 10) + q(410, 190, 150), 'A steaming cooking pot, a happy face smelling it, and a question mark.')
    add('fr-can-i-help-v1', star(50, 48, 1.3) + q(204, 206, 150) + pal(60, 222, 1.6) + ol('M176 330 238 318', T, 18) + circle(252, 314, 18, A, N, 8) + pal(322, 222, 1.5, C) + pot(302, 360, .62), 'A star, and a person offering a hand at the cooking pot, with a question mark.')
    return S


PICTURES = scenes()
