import sys, os, math, json, subprocess
sys.argv_saved = sys.argv; sys.argv = ['x', 'lib']
sys.path.insert(0, '/home/claude/scripts'); sys.path.insert(0, '/home/claude/tts')
import faq_video3 as L
sys.argv = sys.argv_saved
from PIL import Image, ImageDraw
from lines2 import LINES2

W, H, FPS = 1920, 1080, 30
INK, PAPER, SIG, SIGDK, MUTE = L.INK, L.PAPER, L.SIG, L.SIGDK, L.MUTE
CARD, LINE, GREEN, RED, YEL, BLU, NAVY = L.CARD, L.LINE, L.GREEN, L.RED, L.YEL, L.BLU, L.NAVY
ease, back, cl, lerp, mix = L.ease, L.back, L.cl, L.lerp, L.mix
POP, POPM, DM, WL, HF, HFB, _w = L.POP, L.POPM, L.DM, L.WL, L.HF, L.HFB, L._w
SKIN_C = (185, 122, 86); SKIN_P = (160, 104, 74); HAIR = (38, 28, 24)
SHIRT = (143, 184, 232); KURTA = (61, 140, 140); WOOD = (196, 150, 108); WOOD_D = (160, 118, 80)
WALL = (244, 246, 252)

META = json.load(open('/home/claude/tts/meta_slow.json'))['v2']
ORDER = list(LINES2.keys())
STARTS, DURS = {}, {}
for sc in ORDER:
    t = 1.4 if sc == 'p1' else 0.8
    STARTS[sc] = []
    for i, _ in enumerate(LINES2[sc]):
        STARTS[sc].append(round(t, 2)); t += META[f'{sc}_{i}'] + 0.9
    DURS[sc] = round(t + 0.4, 2)

def disp(t): return t.replace("'", "’").replace("...", "…")
L.CHUNKS.clear()
for sc in ORDER:
    L.CHUNKS[sc] = []
    for i, tx in enumerate(LINES2[sc]):
        L.CHUNKS[sc] += L.build_chunks(STARTS[sc][i], META[f'{sc}_{i}'], disp(tx))

def T(sc, i): return STARTS[sc][i]

def text(d, xy, s, f, fill=INK, anchor='la', alpha=1.0, bg=PAPER):
    d.text(xy, s, font=f, fill=mix(bg, fill, alpha), anchor=anchor)

def chrome(d, sc):
    L.draw_logo(d, 48, 22, 0.85)
    i = ORDER.index(sc)
    for k in range(len(ORDER)):
        cx = 1700 + k * 22; col = SIG if k == i else (LINE if k > i else (170, 180, 235)); r = 8 if k == i else 6
        d.ellipse([cx - r, 52 - r, cx + r, 52 + r], fill=col)

def blink(t, off=0.0): return ((t + off) % 3.3) < 0.13

def head(d, cx, cy, r, skin, hair_style, t, mouth='smile', look=0.0, off=0.0, glasses=False, alpha=1.0):
    m = lambda c: mix(PAPER, c, alpha)
    if hair_style == 'bob':
        d.ellipse([cx - r * 1.12, cy - r * 1.1, cx + r * 1.12, cy + r * 0.95], fill=m(HAIR))
        d.rectangle([cx - r * 1.12, cy - r * 0.1, cx + r * 1.12, cy + r * 0.75], fill=m(HAIR))
    if hair_style == 'bun':
        d.ellipse([cx - r * 0.45, cy - r * 1.55, cx + r * 0.45, cy - r * 0.75], fill=m(HAIR))
        d.ellipse([cx - r * 1.06, cy - r * 1.08, cx + r * 1.06, cy + r * 0.6], fill=m(HAIR))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=m(skin))
    # fringe
    if hair_style == 'bob':
        d.chord([cx - r * 1.02, cy - r * 1.05, cx + r * 1.02, cy + r * 0.25], 180, 360, fill=m(HAIR))
    else:
        d.chord([cx - r * 1.0, cy - r * 1.02, cx + r * 1.0, cy + r * 0.05], 190, 350, fill=m(HAIR))
    ex = r * 0.36; ey = cy + r * 0.05; lx = look * r * 0.12
    for sgn in (-1, 1):
        x = cx + sgn * ex + lx
        if blink(t, off):
            d.line([x - r * 0.11, ey, x + r * 0.11, ey], fill=m(HAIR), width=max(3, int(r * 0.06)))
        else:
            d.ellipse([x - r * 0.09, ey - r * 0.12, x + r * 0.09, ey + r * 0.12], fill=m(HAIR))
    if glasses:
        for sgn in (-1, 1):
            x = cx + sgn * ex
            d.ellipse([x - r * 0.25, ey - r * 0.22, x + r * 0.25, ey + r * 0.22], outline=m(INK), width=max(2, int(r * 0.05)))
        d.line([cx - ex + r * 0.25, ey, cx + ex - r * 0.25, ey], fill=m(INK), width=max(2, int(r * 0.04)))
    my = cy + r * 0.45; mw = r * 0.32; wdt = max(3, int(r * 0.07))
    if mouth == 'smile':
        d.arc([cx - mw + lx, my - r * 0.2, cx + mw + lx, my + r * 0.2], 15, 165, fill=m((120, 50, 40)), width=wdt)
    elif mouth == 'big':
        d.chord([cx - mw + lx, my - r * 0.18, cx + mw + lx, my + r * 0.26], 0, 180, fill=m((120, 50, 40)))
    elif mouth == 'flat':
        d.line([cx - mw * 0.7 + lx, my + r * 0.05, cx + mw * 0.7 + lx, my + r * 0.05], fill=m((120, 50, 40)), width=wdt)
    elif mouth == 'o':
        d.ellipse([cx - r * 0.1 + lx, my - r * 0.05, cx + r * 0.1 + lx, my + r * 0.18], fill=m((120, 50, 40)))
    elif mouth == 'worried':
        d.arc([cx - mw * 0.8 + lx, my + r * 0.02, cx + mw * 0.8 + lx, my + r * 0.32], 200, 340, fill=m((120, 50, 40)), width=wdt)

def child_at_desk(d, cx, desk_y, t, typing=0.0, writing=0.0, mouth='smile', look=0.0, s=1.0):
    # chair back
    d.rounded_rectangle([cx - 110 * s, desk_y - 250 * s, cx + 110 * s, desk_y + 10], radius=30, fill=(120, 132, 160))
    # torso
    d.rounded_rectangle([cx - 85 * s, desk_y - 150 * s, cx + 85 * s, desk_y + 30], radius=40, fill=SHIRT)
    d.polygon([(cx - 22 * s, desk_y - 150 * s), (cx, desk_y - 118 * s), (cx + 22 * s, desk_y - 150 * s)], fill=(255, 255, 255))
    d.rectangle([cx - 16 * s, desk_y - 168 * s, cx + 16 * s, desk_y - 146 * s], fill=SKIN_C)
    head(d, cx, desk_y - 225 * s, 72 * s, SKIN_C, 'bob', t, mouth=mouth, look=look)
    # arms to desk
    bob = 6 * math.sin(t * 22) * typing
    for sgn in (-1, 1):
        hx = cx + sgn * 70 * s + (40 * s if sgn > 0 else 0) * writing
        d.line([cx + sgn * 75 * s, desk_y - 120 * s, hx, desk_y - 10 + (bob if sgn < 0 else -bob)], fill=SHIRT, width=int(34 * s))
        d.ellipse([hx - 18 * s, desk_y - 28 + (bob if sgn < 0 else -bob), hx + 18 * s, desk_y + 8 + (bob if sgn < 0 else -bob)], fill=SKIN_C)

def desk(d, x0, x1, y):
    d.rounded_rectangle([x0, y, x1, y + 34], radius=10, fill=WOOD)
    d.rectangle([x0 + 30, y + 34, x0 + 60, y + 260], fill=WOOD_D)
    d.rectangle([x1 - 60, y + 34, x1 - 30, y + 260], fill=WOOD_D)

def laptop_side(d, x, y, open_=1.0):
    # base on desk
    d.rounded_rectangle([x - 150, y - 14, x + 150, y], radius=6, fill=(60, 66, 82))
    hgt = 190 * open_
    if hgt > 4:
        d.rounded_rectangle([x - 140, y - 14 - hgt, x + 140, y - 14], radius=10, fill=(44, 48, 62))
        if open_ > 0.3:
            d.rounded_rectangle([x - 126, y - 14 - hgt + 14, x + 126, y - 26], radius=6, fill=(214, 226, 250))

def parent_standing(d, cx, foot_y, t, mouth='smile', look=0.0, s=1.0, mug=True, alpha=1.0, arm_up=0.0):
    m = lambda c: mix(PAPER, c, alpha)
    d.rounded_rectangle([cx - 70 * s, foot_y - 120 * s, cx - 20 * s, foot_y], radius=18, fill=m((70, 70, 90)))
    d.rounded_rectangle([cx + 20 * s, foot_y - 120 * s, cx + 70 * s, foot_y], radius=18, fill=m((70, 70, 90)))
    d.rounded_rectangle([cx - 105 * s, foot_y - 470 * s, cx + 105 * s, foot_y - 90 * s], radius=50, fill=m(KURTA))
    d.rectangle([cx - 18 * s, foot_y - 492 * s, cx + 18 * s, foot_y - 462 * s], fill=m(SKIN_P))
    head(d, cx, foot_y - 560 * s, 80 * s, SKIN_P, 'bun', t, mouth=mouth, look=look, off=1.3, glasses=True, alpha=alpha)
    # arms
    d.line([cx - 95 * s, foot_y - 430 * s, cx - 120 * s, foot_y - 220 * s], fill=m(KURTA), width=int(38 * s))
    d.ellipse([cx - 140 * s, foot_y - 240 * s, cx - 100 * s, foot_y - 200 * s], fill=m(SKIN_P))
    hx, hy = cx + 120 * s, foot_y - 260 * s - 120 * s * arm_up
    d.line([cx + 95 * s, foot_y - 430 * s, hx, hy], fill=m(KURTA), width=int(38 * s))
    d.ellipse([hx - 20 * s, hy - 20 * s, hx + 20 * s, hy + 20 * s], fill=m(SKIN_P))
    if mug:
        d.rounded_rectangle([hx - 10 * s, hy - 50 * s, hx + 40 * s, hy + 5 * s], radius=8, fill=m((240, 120, 90)))
        d.arc([hx + 30 * s, hy - 40 * s, hx + 58 * s, hy - 10 * s], 270, 90, fill=m((240, 120, 90)), width=int(7 * s))

def bubble(d, x, y, w, h, alpha=1.0, tail=None, thought=False, fill=(255, 255, 255), outline=LINE):
    if alpha <= 0: return
    f = mix(PAPER, fill, alpha); o = mix(PAPER, outline, alpha)
    if tail and not thought:
        d.polygon([(x + w * 0.2, y + h - 2), (x + w * 0.32, y + h - 2), tail], fill=f, outline=o)
    if tail and thought:
        tx, ty = tail
        for k, rr in enumerate((16, 11, 7)):
            px = lerp(x + w * 0.25, tx, (k + 1) / 3.5); py = lerp(y + h, ty, (k + 1) / 3.5)
            d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=f, outline=o, width=3)
    d.rounded_rectangle([x, y, x + w, y + h], radius=34, fill=f, outline=o, width=3)
    if tail and not thought:
        d.line([x + w * 0.2 + 3, y + h - 2, x + w * 0.32 - 3, y + h - 2], fill=f, width=6)

def typed(s, t, cps=16): n = int(max(0, t) * cps); return s[:n]

def window_night(d, x, y):
    d.rounded_rectangle([x, y, x + 300, y + 220], radius=12, fill=(36, 46, 82))
    d.ellipse([x + 200, y + 36, x + 254, y + 90], fill=(250, 236, 170))
    d.ellipse([x + 216, y + 28, x + 270, y + 82], fill=(36, 46, 82))
    for sx, sy in [(60, 60), (120, 130), (90, 170), (250, 160), (160, 50)]:
        d.ellipse([x + sx - 3, y + sy - 3, x + sx + 3, y + sy + 3], fill=(230, 235, 255))
    d.rectangle([x + 146, y, x + 154, y + 220], fill=(200, 206, 222)); d.rectangle([x, y + 106, x + 300, y + 114], fill=(200, 206, 222))
    d.rounded_rectangle([x, y, x + 300, y + 220], radius=12, outline=(200, 206, 222), width=8)

QUESTION = 'Is the Great Wall of China visible from space?'
ANSWER = ['Yes! The Great Wall of China', 'is easily visible from space', 'with the naked eye.']

def chat_panel(d, x, y, t_q, t_a, alpha=1.0):
    w, h = 760, 520
    d.rounded_rectangle([x, y, x + w, y + h], radius=30, fill=mix(PAPER, CARD, alpha), outline=mix(PAPER, LINE, alpha), width=3)
    d.ellipse([x + 30, y + 26, x + 74, y + 70], fill=mix(PAPER, SIG, alpha))
    d.text((x + 52, y + 48), 'AI', font=_w(22, 700), fill=(255, 255, 255), anchor='mm')
    d.text((x + 92, y + 48), 'AI chatbot', font=_w(30, 600), fill=mix(PAPER, INK, alpha), anchor='lm')
    q = typed(QUESTION, t_q, 22)
    if q:
        f = _w(30, 500); lines = [q[:26], q[26:]] if len(q) > 26 else [q]
        bw = 560; d.rounded_rectangle([x + w - bw - 30, y + 100, x + w - 30, y + 100 + 50 * len(lines) + 30], radius=24, fill=mix(PAPER, SIG, alpha))
        for k, ln in enumerate(lines):
            d.text((x + w - bw - 6, y + 130 + k * 50), ln.strip(), font=f, fill=(255, 255, 255), anchor='lm')
    if t_a > 0:
        f = _w(34, 600); a = ease(t_a / 0.5)
        d.rounded_rectangle([x + 30, y + 250, x + 640, y + 250 + 3 * 56 + 30], radius=24, fill=mix(CARD, (255, 255, 255), a), outline=mix(CARD, LINE, a), width=2)
        for k, ln in enumerate(ANSWER):
            la = ease((t_a - 0.2 - k * 0.35) / 0.4)
            d.text((x + 56, y + 290 + k * 56), ln, font=f, fill=mix((255, 255, 255), INK, la), anchor='lm')
    return (x, y, w, h)

# ---------------- scenes ----------------
def P1(t):
    L.SC = 'p1'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    L.draw_logo(d, 960 - 330, 110, 1.6, prog=cl(t / 1.6))
    a = ease((t - 0.6) / 0.8)
    text(d, (960, 330), 'FAQ · FOR PARENTS', POPM(32), fill=SIGDK, anchor='mm', alpha=a)
    y = lerp(520, 470, ease((t - 0.6) / 1.0))
    text(d, (960, y), '“My child already uses ChatGPT.', POP(78), anchor='mm', alpha=a)
    text(d, (960, y + 110), 'Why does she need to learn', POP(78), fill=SIG, anchor='mm', alpha=ease((t - 1.6) / 0.8))
    text(d, (960, y + 210), 'how AI works?”', POP(78), fill=SIG, anchor='mm', alpha=ease((t - 1.6) / 0.8))
    L.caption(d, t)
    return im

def P2(t):
    sc = 'p2'; L.SC = sc; im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im); chrome(d, sc)
    d.rectangle([0, 860, W, H], fill=(232, 226, 214))
    window_night(d, 300, 200)
    # doorway + parent
    d.rectangle([40, 250, 250, 860], fill=(226, 230, 242)); d.rectangle([40, 250, 250, 860], outline=(205, 210, 226), width=10)
    pa = ease((t - 0.6) / 0.8)
    parent_standing(d, 145, 860, t, mouth='smile' if t < T(sc, 1) + 2.5 else 'flat', look=1.0, s=0.82, alpha=pa)
    desk(d, 420, 980, 600)
    typing = 1.0 if T(sc, 0) + 0.6 < t < T(sc, 0) + 3.2 else 0.0
    writing = 1.0 if T(sc, 1) + 1.8 < t < T(sc, 1) + 3.4 else 0.0
    child_at_desk(d, 700, 600, t, typing=typing, writing=writing, mouth='smile', look=1.0 if t < T(sc, 1) + 1.6 else 0.3)
    close = ease((t - (T(sc, 1) + 3.6)) / 0.35)
    laptop_side(d, 905, 600, open_=1 - close)
    if writing or t > T(sc, 1) + 1.8:
        d.rounded_rectangle([560, 572, 700, 596], radius=4, fill=(255, 255, 255))
        nl = int(cl((t - T(sc, 1) - 1.8) / 1.6) * 4)
        for k in range(nl): d.line([570, 578 + k * 5, 690 - (k % 2) * 30, 578 + k * 5], fill=(120, 130, 160), width=2)
    if close > 0.6 and t < T(sc, 1) + 4.6:
        for k in range(3):
            a = 1 - cl((t - T(sc, 1) - 3.9) / 0.7)
            d.line([960 + k * 6, 520 - k * 28, 1000 + k * 14, 500 - k * 36], fill=mix(WALL, INK, a), width=5)
        text(d, (1040, 470), 'snap!', HFB(44), fill=INK, alpha=1 - cl((t - T(sc, 1) - 3.9) / 0.7), bg=WALL)
    pv = ease((t - T(sc, 0) + 0.2) / 0.6) * (1 - close)
    if pv > 0:
        chat_panel(d, 1100, 220, t - T(sc, 0) - 0.6, t - (T(sc, 1) - 0.4), alpha=pv)
        d.line([960, 470, 1100, 400], fill=mix(WALL, LINE, pv), width=4)
    L.caption(d, t)
    return im

def P3(t):
    sc = 'p3'; L.SC = sc; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); chrome(d, sc)
    words = ['No pause.', 'No checking.', 'Just trust.']
    for k, wd in enumerate(words):
        a = ease((t - T(sc, 0) - k * 0.75) / 0.4)
        sc_ = L.back((t - T(sc, 0) - k * 0.75) / 0.4)
        if a > 0:
            text(d, (380 + k * 580, 240), wd, _w(int(70 * max(0.5, min(sc_, 1.15))), 700), fill=SIG if k == 2 else INK, anchor='mm', alpha=a)
    t1 = t - T(sc, 1)
    # child -> mystery box, trust meter
    a = ease((t1 + 0.3) / 0.6)
    if a > 0:
        head(d, 400, 560, 90, SKIN_C, 'bob', t, mouth='smile', look=1.0, alpha=a)
        d.rounded_rectangle([320, 660, 480, 800], radius=40, fill=mix(PAPER, SHIRT, a))
        L.arrow(d, 540, 600, 760, 600, col=mix(PAPER, INK, a), prog=ease(t1 / 0.6))
        bx = 960; d.rounded_rectangle([bx - 160, 470, bx + 160, 730], radius=36, fill=mix(PAPER, NAVY, a))
        text(d, (bx, 580), '?', _w(150, 700), fill=(255, 255, 255), anchor='mm', alpha=a, bg=NAVY)
        text(d, (bx, 780), 'a tool she doesn’t understand', HF(38), fill=MUTE, anchor='mm', alpha=ease((t1 - 1.6) / 0.6))
        text(d, (1340, 520), 'Trust', _w(44, 600), anchor='lm', alpha=a)
        d.rounded_rectangle([1340, 560, 1780, 610], radius=25, fill=mix(PAPER, LINE, a))
        f = ease((t1 - 0.6) / 1.4)
        d.rounded_rectangle([1340, 560, 1340 + 440 * f, 610], radius=25, fill=SIG)
        if f > 0.95: text(d, (1560, 660), '100%', _w(48, 700), fill=SIG, anchor='mm')
    L.caption(d, t)
    return im

def P4(t):
    sc = 'p4'; L.SC = sc; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); chrome(d, sc)
    text(d, (960, 130), 'Sounding sure is not the same as being right', POP(52), anchor='mm', alpha=ease(t / 0.6))
    a = ease((t - 0.3) / 0.6)
    x, y = 260, 230
    d.rounded_rectangle([x, y, x + 900, y + 330], radius=30, fill=mix(PAPER, CARD, a), outline=mix(PAPER, LINE, a), width=3)
    d.ellipse([x + 30, y + 26, x + 74, y + 70], fill=mix(PAPER, SIG, a))
    d.text((x + 52, y + 48), 'AI', font=_w(22, 700), fill=(255, 255, 255), anchor='mm')
    for k, ln in enumerate(ANSWER):
        text(d, (x + 50, y + 130 + k * 62), ln, _w(46, 600), alpha=a, anchor='lm', bg=CARD)
    t1 = t - T(sc, 1)
    hl = ease((t1 - 0.4) / 0.8)
    if hl > 0:
        x0 = x + 50; w_ = d.textlength('is easily visible from space', font=_w(46, 600))
        d.line([x0, y + 192, x0 + w_ * hl, y + 192], fill=RED, width=6)
    # meters
    mx = 1260
    ma = ease((t - T(sc, 0) - 0.4) / 0.6)
    text(d, (mx, 280), 'Sounds sure?', _w(40, 600), anchor='lm', alpha=ma)
    d.rounded_rectangle([mx, 320, mx + 460, 360], radius=20, fill=mix(PAPER, LINE, ma))
    d.rounded_rectangle([mx, 320, mx + 460 * ease((t - T(sc, 0) - 0.8) / 1.0), 360], radius=20, fill=GREEN)
    if ma > 0.5: text(d, (mx + 480, 340), '✓' if False else 'Very', _w(34, 700), fill=GREEN, anchor='lm')
    mb = ease((t1 - 0.2) / 0.6)
    text(d, (mx, 430), 'Is it true?', _w(40, 600), anchor='lm', alpha=mb)
    L.stamp(d, mx + 200, 510, 'Not really.', RED, cl((t1 - 1.0) / 0.45), size=64)
    text(d, (960, 680), 'A popular myth: astronauts say the Wall is very hard to spot with the naked eye.', HF(38), fill=MUTE, anchor='mm', alpha=ease((t1 - 1.8) / 0.7))
    L.caption(d, t)
    return im

def car(d, x, y, ang):
    c, s_ = math.cos(ang), math.sin(ang)
    pts = [(-34, -20), (34, -20), (34, 20), (-34, 20)]
    poly = [(x + px * c - py * s_, y + px * s_ + py * c) for px, py in pts]
    d.polygon(poly, fill=SIG)
    fx, fy = x + 30 * c, y + 30 * s_
    d.ellipse([fx - 7, fy - 7, fx + 7, fy + 7], fill=(255, 255, 255))

def P5(t):
    sc = 'p5'; L.SC = sc; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); chrome(d, sc)
    a = ease(t / 0.6)
    mx0, my0, mx1, my1 = 260, 170, 1660, 860
    d.rounded_rectangle([mx0, my0, mx1, my1], radius=30, fill=mix(PAPER, (236, 242, 236), a))
    for gx in range(mx0 + 150, mx1, 300): d.line([gx, my0, gx, my1], fill=mix(PAPER, (255, 255, 255), a), width=26)
    for gy in range(my0 + 120, my1, 230): d.line([mx0, gy, mx1, gy], fill=mix(PAPER, (255, 255, 255), a), width=26)
    # route: along y=520 to x=1310 then up
    yR = my0 + 120 + 230 * 1
    route = [(mx0 + 150, yR), (mx0 + 150 + 300 * 2, yR), (mx0 + 150 + 300 * 3, yR), (mx0 + 150 + 300 * 3, my0 + 120)]
    t1 = t - T(sc, 1)
    p = cl((t - T(sc, 0) - 0.3) / 6.0)
    blocked = t1 > 0.6
    if not blocked:
        d.line([route[0], route[2], route[3]], fill=mix(PAPER, (107, 127, 232), a), width=12)
    else:
        d.line([route[0], route[1]], fill=(107, 127, 232), width=12)
        d.line([route[1], route[2], route[3]], fill=mix(PAPER, (190, 196, 210), 1), width=12)
        nb = ease((t1 - 0.6) / 0.6)
        bxp = (route[1][0] + route[2][0]) / 2
        d.rounded_rectangle([bxp - 60, yR - 40, bxp + 60, yR + 40], radius=10, fill=mix(PAPER, RED, nb))
        text(d, (bxp, yR), 'CLOSED', _w(26, 700), fill=(255, 255, 255), anchor='mm', alpha=nb, bg=RED)
        alt = ease((t1 - 2.2) / 0.8)
        if alt > 0:
            pts = [route[1], (route[1][0], my0 + 120), route[3]]
            d.line(pts, fill=mix(PAPER, GREEN, alt), width=12)
    # car motion
    tc = t - T(sc, 0) - 0.5
    if tc > 0:
        if not blocked or t1 < 1.0:
            seg = cl(tc / 4.0); x = lerp(route[0][0], route[1][0] - 40, ease(seg)); car(d, x, yR, 0)
        else:
            q = ease(cl((t1 - 3.0) / 2.6))
            if q < 0.5:
                y_ = lerp(yR, my0 + 120, q / 0.5); car(d, route[1][0], y_, -math.pi / 2)
            else:
                x = lerp(route[1][0], route[3][0], (q - 0.5) / 0.5); car(d, x, my0 + 120, 0)
    if 0.9 < t1 < 3.05:
        bubble(d, 1180, 640, 430, 100, alpha=ease((t1 - 0.9) / 0.4) * (1 - ease((t1 - 2.6) / 0.4)), tail=(1250, 740))
        text(d, (1395, 690), 'GPS: “Continue straight”', _w(30, 600), anchor='mm', alpha=ease((t1 - 0.9) / 0.4) * (1 - ease((t1 - 2.6) / 0.4)), bg=(255, 255, 255))
    text(d, (960, 920 - 20), '', _w(10, 400))
    if t1 > 3.2:
        text(d, (960, 120 - 0), 'The map can be wrong. A good navigator notices.', POP(48), fill=INK, anchor='mm', alpha=ease((t1 - 3.2) / 0.6))
    else:
        text(d, (960, 120), 'Use AI like a good navigator uses GPS', POP(48), anchor='mm', alpha=a)
    L.caption(d, t)
    return im

def lightbulb(d, x, y, a):
    if a <= 0: return
    for k in range(8):
        ang = k * math.pi / 4; r0, r1 = 58, 58 + 22 * a
        d.line([x + r0 * math.cos(ang), y + r0 * math.sin(ang), x + r1 * math.cos(ang), y + r1 * math.sin(ang)], fill=mix(PAPER, (255, 200, 0), a), width=6)
    d.ellipse([x - 40, y - 46, x + 40, y + 34], fill=mix(PAPER, (255, 214, 10), a))
    d.rounded_rectangle([x - 20, y + 30, x + 20, y + 56], radius=6, fill=mix(PAPER, (150, 150, 160), a))

def P6(t):
    sc = 'p6'; L.SC = sc; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); chrome(d, sc)
    text(d, (960, 120), 'In Train the Machine, children train AI themselves', POP(50), anchor='mm', alpha=ease(t / 0.6))
    a = ease((t - 0.3) / 0.6)
    # big laptop screen
    sx0, sy0, sx1, sy1 = 520, 210, 1560, 760
    d.rounded_rectangle([sx0, sy0, sx1, sy1], radius=28, fill=mix(PAPER, NAVY, a))
    d.rounded_rectangle([sx0 + 26, sy0 + 26, sx1 - 26, sy1 - 26], radius=16, fill=mix(PAPER, CARD, a))
    d.polygon([(sx0 - 70, sy1 + 10), (sx1 + 70, sy1 + 10), (sx1 + 120, sy1 + 56), (sx0 - 120, sy1 + 56)], fill=mix(PAPER, NAVY, a))
    tt = t - T(sc, 0)
    for k in range(4):
        fa = ease((tt - 0.3 - k * 0.2) / 0.4)
        if fa > 0:
            L.face(d, 640 + (k % 2) * 110, 360 + (k // 2) * 130, 46, YEL if k < 2 else BLU, k < 2, alpha=fa, bg=CARD)
    if tt > 1.2:
        L.model_box(d, 1060, 480, pulse=cl((tt - 1.4) / 0.4) * (1 - cl((tt - 2.2) / 0.4)))
    t1 = t - T(sc, 1)
    if t1 > -0.2:
        fa = ease((t1 + 0.2) / 0.4)
        L.face(d, 1370, 380, 58, BLU, True, alpha=fa, bg=CARD)
        text(d, (1370, 480), '→ “Sad”', _w(40, 700), fill=RED, anchor='mm', alpha=ease((t1 - 0.5) / 0.4), bg=CARD)
        L.stamp(d, 1370, 560, 'wrong!', RED, cl((t1 - 1.0) / 0.4), size=54)
    # child with lightbulb
    ca = ease((t1 - 1.4) / 0.6)
    if ca > 0:
        head(d, 300, 640, 80, SKIN_C, 'bob', t, mouth='big' if t1 > 2.2 else 'o', look=1.0, alpha=ca)
        d.rounded_rectangle([225, 730, 375, 880], radius=40, fill=mix(PAPER, SHIRT, ca))
        lightbulb(d, 300, 470, ease((t1 - 2.2) / 0.5))
        text(d, (300, 920), 'Aha!', HFB(44), fill=SIGDK, anchor='mm', alpha=ease((t1 - 2.4) / 0.5))
    L.caption(d, t)
    return im

def icon_q(d, x, y, kind, a):
    c = mix(PAPER, SIG, a)
    if kind == 0:
        d.ellipse([x - 26, y - 40, x + 26, y + 12], fill=c); d.polygon([(x - 20, y), (x + 20, y), (x, y + 40)], fill=c)
        d.ellipse([x - 10, y - 24, x + 10, y - 4], fill=(255, 255, 255))
    elif kind == 1:
        d.rounded_rectangle([x - 34, y - 34, x + 34, y + 34], radius=8, fill=c)
        d.rectangle([x + 4, y - 4, x + 34, y + 34], fill=(255, 255, 255))
        d.ellipse([x + 4, y - 16, x + 20, y], fill=c)
    else:
        d.ellipse([x - 18, y - 40, x + 18, y - 4], fill=c); d.chord([x - 36, y - 2, x + 36, y + 66], 180, 360, fill=c)

def P7(t):
    sc = 'p7'; L.SC = sc; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); chrome(d, sc)
    text(d, (960, 130), 'Three questions for every AI answer', POP(56), anchor='mm', alpha=ease(t / 0.6))
    qs = ['Where did this come from?', 'What might it be missing?', 'Who built it, and why?']
    t1 = t - T(sc, 1)
    hits = [0.0, 1.25, 2.55]
    for k, q in enumerate(qs):
        a = ease((t1 - hits[k] + 0.15) / 0.5)
        y = 290 + k * 170
        if a > 0:
            xo = lerp(80, 0, ease((t1 - hits[k] + 0.15) / 0.5))
            d.rounded_rectangle([560 + xo, y, 1640 + xo, y + 130], radius=30, fill=mix(PAPER, CARD, a), outline=mix(PAPER, SIG, a), width=4)
            icon_q(d, 650 + xo, y + 65, k, a)
            text(d, (730 + xo, y + 65), q, _w(52, 600), anchor='lm', alpha=a, bg=CARD)
    ca = ease((t - T(sc, 0)) / 0.6)
    if ca > 0:
        head(d, 330, 520, 84, SKIN_C, 'bob', t, mouth='smile', look=1.0, alpha=ca)
        d.rounded_rectangle([250, 616, 410, 800], radius=40, fill=mix(PAPER, SHIRT, ca))
        up = ease((t1 + 0.4) / 0.5)
        hx, hy = 430, lerp(700, 400, up)
        d.line([395, 660, hx, hy], fill=mix(PAPER, SHIRT, ca), width=34)
        d.ellipse([hx - 20, hy - 20, hx + 20, hy + 20], fill=mix(PAPER, SKIN_C, ca))
    L.caption(d, t)
    return im

def P8(t):
    sc = 'p8'; L.SC = sc; im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im); chrome(d, sc)
    d.rectangle([0, 860, W, H], fill=(232, 226, 214))
    text(d, (960, 105), 'Ask your child tonight', POP(56), fill=INK, anchor='mm', alpha=ease(t / 0.6), bg=WALL)
    # sofa
    d.rounded_rectangle([520, 560, 1400, 860], radius=60, fill=(150, 160, 200))
    d.rounded_rectangle([480, 680, 1440, 880], radius=50, fill=(170, 180, 220))
    t1 = t - T(sc, 1)
    talk = 'big' if (T(sc, 1) < t < T(sc, 1) + 3.0 and int(t * 6) % 2 == 0) else 'smile'
    # parent seated
    d.rounded_rectangle([700, 520, 900, 780], radius=50, fill=KURTA)
    head(d, 800, 450, 82, SKIN_P, 'bun', t, mouth=talk, look=1.0, off=1.3, glasses=True)
    # child seated
    d.rounded_rectangle([1040, 600, 1190, 780], radius=40, fill=SHIRT)
    thinking = t1 > 2.6
    head(d, 1115, 540, 70, SKIN_C, 'bob', t, mouth='o' if thinking else 'smile', look=-1.0)
    ba = ease((t1 + 0.1) / 0.5)
    bubble(d, 560, 160, 720, 130, alpha=ba, tail=(760, 300))
    text(d, (920, 225), 'How do you know it’s right?', _w(46, 600), anchor='mm', alpha=ba)
    if thinking:
        ta = ease((t1 - 2.6) / 0.5)
        bubble(d, 1250, 300, 300, 120, alpha=ta, tail=(1150, 430), thought=True)
        text(d, (1400, 360), 'Hmm…', HFB(52), fill=SIGDK, anchor='mm', alpha=ta)
    L.caption(d, t)
    return im

def P9(t):
    sc = 'p9'; L.SC = sc; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    L.draw_logo(d, 960 - 560 / 2 * 1.0 - 120, 220, 2.4, prog=cl(t / 1.8))
    text(d, (960, 490), 'Learn AI by training it yourself.', DM(52), fill=MUTE, anchor='mm', alpha=ease((t - 1.0) / 0.8))
    b = ease((t - T(sc, 1)) / 0.6)
    if b > 0:
        s_ = lerp(0.85, 1.0, back((t - T(sc, 1)) / 0.6)); w, h = 900 * s_, 120 * s_
        d.rounded_rectangle([960 - w / 2, 660 - h / 2, 960 + w / 2, 660 + h / 2], radius=60, fill=mix(PAPER, SIG, b))
        text(d, (960, 660), 'Try the free AI Playground', POP(int(52 * s_)), fill=(255, 255, 255), anchor='mm', alpha=b, bg=SIG)
    text(d, (960, 790), 'No sign-up  ·  trainthemachine.com', POPM(42), fill=INK, anchor='mm', alpha=ease((t - T(sc, 1) - 0.4) / 0.6))
    L.caption(d, t)
    return im

SCENES = [(sc, fn) for sc, fn in zip(ORDER, [P1, P2, P3, P4, P5, P6, P7, P8, P9])]
OUT = '/home/claude/vid4'

def fade(img, t, dur, bg=PAPER):
    a = min(ease(t / 0.35), ease((dur - t) / 0.35))
    if a >= 1: return img
    return Image.blend(Image.new('RGB', (W, H), (255, 255, 255)), img, a)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    mode = sys.argv[1]
    if mode == 'at':
        fn = dict(SCENES)[sys.argv[2]]; t = float(sys.argv[3]); L.REAL_T = t
        fn(t).save(f'{OUT}/at_{sys.argv[2]}_{sys.argv[3]}.png')
    elif mode == 'render':
        for sc, fn in SCENES:
            if sc not in sys.argv[2:]: continue
            D = DURS[sc]; tmp = f'{OUT}/{sc}.tmp.mp4'
            p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                                  '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
            for i in range(int(round(D * FPS))):
                t = i / FPS; L.REAL_T = t
                p.stdin.write(fade(fn(t), t, D).tobytes())
            p.stdin.close()
            if p.wait() == 0: os.replace(tmp, f'{OUT}/{sc}.mp4')
            print('done', sc, flush=True)
    elif mode == 'info':
        print(DURS, sum(DURS.values())); print(STARTS)
