"""Q5 video: Does my child need to know coding or advanced maths?"""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from vparts import *
from vkit import _w

MONO = lambda s: L._f('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', s)

LINES = {
 'c1': ["Does my child need to know coding, or advanced maths?"],
 'c2': ["No. There's no code, and no equations, anywhere in the course."],
 'c3': ["Many children have already decided AI isn't for them... because they think it means programming.", "It doesn't."],
 'c4': ["Coding teaches you to build AI. Literacy teaches you to understand it.", "How it learns, where it fails, and when to trust it."],
 'c5': ["A future doctor, lawyer or teacher needs the second... far more than the first."],
 'c6': ["So every idea starts with something children already know.",
        "Maya, a baby who learns faces without anyone giving her rules. A taxi fare that gets smarter when you add the time of day."],
 'c7': ["By the time a word like clustering appears, they've already done it.", "The name arrives after the understanding. Never before."],
 'c8': ["Train the Machine. Explore the courses."],
}
V = Video('coding', LINES, '/home/claude/vids/coding')
CODE = [('for i in range(10):', 300, 300), ('Σ w·x + b', 1400, 260), ('model.fit(X, y)', 520, 560), ('dL/dw', 1560, 520),
        ('if x > 0:', 260, 760), ('y = mx + c', 1300, 760), ('def train(data):', 900, 420)]

def C1(t):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    title_card(d, t, 'FAQ · FOR PARENTS', ['“Does my child need to know', 'coding or advanced maths?”'], size=78)
    L.caption(d, t); return im

def C2(t):
    sc = 'c2'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    gone = pop(t, V.at(sc, 0, 'no code'), 0.9)
    for k, (s, x, y) in enumerate(CODE):
        a = pop(t, 0.1 + k * 0.08, 0.4) * (1 - gone)
        if a <= 0: continue
        dy = -120 * gone - 8 * math.sin(t * 1.5 + k)
        text(d, (x, y + dy), s, MONO(44), fill=(150, 156, 176), anchor='mm', alpha=a)
    n = popb(t, V.T(sc) - 0.1)
    if n > 0: text(d, (960, 430), 'No.', POP(int(190 * max(.4, min(n, 1.1)))), fill=SIG, anchor='mm')
    c = pop(t, V.at(sc, 0, 'anywhere') - 0.2)
    if c > 0:
        chip(d, 700, 640, 'no code', col=GREEN, alpha=c, size=42); chip(d, 1220, 640, 'no equations', col=GREEN, alpha=pop(t, V.at(sc, 0, 'anywhere')), size=42)
    L.caption(d, t); return im

def C3(t):
    sc = 'c3'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    flip = pop(t, V.T(sc, 1) - 0.1, 0.5)
    kid(d, 460, 900, t, s=1.0, mouth='worried' if flip < 0.5 else 'big', look=1.0, alpha=pop(t, V.T(sc) - 0.4))
    x0, y0, x1, y1 = screen(d, 860, 260, 820, 520, alpha=pop(t, V.T(sc) - 0.2))
    if flip < 0.5:
        for k, s in enumerate(['import numpy as np', 'def loss(w, b):', '  return Σ(y - w·x)²', 'for epoch in range(100):', '  w -= lr * grad']):
            text(d, (x0 + 40, y0 + 60 + k * 72), s, MONO(36), fill=(90, 96, 120), anchor='lm', alpha=pop(t, V.T(sc) + 0.2 + k * 0.15), bg=CARD)
        tb = pop(t, V.at(sc, 0, 'decided') - 0.2)
        if tb > 0:
            bubble(d, 120, 160, 520, 120, alpha=tb, tail=(380, 360), thought=True)
            text(d, (380, 220), 'AI isn’t for me…', HFB(44), fill=MUTE, anchor='mm', alpha=tb)
    else:
        a = (flip - 0.5) * 2
        for k in range(6):
            L.face(d, x0 + 110 + (k % 3) * 200, y0 + 120 + (k // 3) * 200, 62, YEL if k % 2 == 0 else BLU, k % 3 != 1, alpha=a, bg=CARD)
        L.stamp(d, 1270, 860, 'It doesn’t.', SIG, cl((t - V.T(sc, 1)) / 0.45), size=76)
    L.caption(d, t); return im

def wrench(d, cx, cy, a, s=1.0):
    col = mix(PAPER, (150, 156, 176), a)
    d.line([cx - 60 * s, cy + 60 * s, cx + 30 * s, cy - 30 * s], fill=col, width=int(30 * s))
    d.ellipse([cx + 10 * s, cy - 80 * s, cx + 90 * s, cy], fill=col)
    d.ellipse([cx + 38 * s, cy - 62 * s, cx + 72 * s, cy - 28 * s], fill=mix(PAPER, CARD, a))

def magnifier(d, cx, cy, a, s=1.0):
    col = mix(PAPER, SIG, a)
    d.ellipse([cx - 60 * s, cy - 70 * s, cx + 40 * s, cy + 30 * s], outline=col, width=int(18 * s))
    d.line([cx + 28 * s, cy + 20 * s, cx + 80 * s, cy + 72 * s], fill=col, width=int(24 * s))

def C4(t):
    sc = 'c4'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    a = pop(t, V.T(sc) - 0.2)
    d.rounded_rectangle([200, 180, 880, 880], radius=40, fill=mix(PAPER, CARD, a), outline=mix(PAPER, LINE, a), width=3)
    text(d, (540, 260), 'Coding', POP(60), fill=MUTE, anchor='mm', alpha=a, bg=CARD)
    text(d, (540, 330), 'teaches you to build AI', DM(38), fill=MUTE, anchor='mm', alpha=a, bg=CARD)
    wrench(d, 540, 560, a, 1.6)
    b = pop(t, V.at(sc, 0, 'Literacy') - 0.2)
    d.rounded_rectangle([1040, 180, 1720, 880], radius=40, fill=mix(PAPER, CARD, b), outline=mix(PAPER, SIG, b), width=5)
    text(d, (1380, 260), 'Literacy', POP(60), fill=SIG, anchor='mm', alpha=b, bg=CARD)
    text(d, (1380, 330), 'teaches you to understand it', DM(38), fill=INK, anchor='mm', alpha=b, bg=CARD)
    magnifier(d, 1380, 470, b, 1.3)
    for k, (frag, s) in enumerate([('How it learns', 'how it learns'), ('where it fails', 'where it fails'), ('when to trust', 'when to trust it')]):
        ka = pop(t, V.at(sc, 1, frag) - 0.1)
        if ka > 0: chip(d, 1380, 640 + k * 80, s, col=SIGDK, alpha=ka, size=34, bg=CARD)
    L.caption(d, t); return im

def C5(t):
    sc = 'c5'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    who = [('Doctor', 480, (236, 242, 250), 'short', (150, 98, 70)), ('Lawyer', 960, (52, 58, 84), 'bob', SKIN_C), ('Teacher', 1440, TEACH, 'bun', SKIN_P)]
    far = pop(t, V.at(sc, 0, 'far more') - 0.1, 0.8)
    for k, (name, x, top, hair, skin) in enumerate(who):
        a = pop(t, V.at(sc, 0, name.lower()) - 0.3)
        if a <= 0: continue
        person(d, x, 860, t, s=0.62, skin=skin, hair=hair, top=top, glasses=(k == 2), alpha=a, off=k * 0.7)
        if k == 0:
            d.arc([x - 40, 560, x + 40, 640], 0, 180, fill=mix(PAPER, (90, 100, 120), a), width=6)
        if k == 1:
            d.rounded_rectangle([x + 46, 760, x + 120, 820], radius=8, fill=mix(PAPER, (120, 80, 50), a))
        if k == 2: book(d, x + 40, 720, 90, 66, col=BLU, alpha=a)
        text(d, (x, 900), name, POPM(38), anchor='mm', alpha=a)
        # two meters above each person
        for j, (lab, full, col) in enumerate([('coding', 0.25, (190, 196, 210)), ('AI literacy', 1.0, GREEN)]):
            yy = 210 + j * 60; f = full * far
            text(d, (x - 170, yy), lab, POPM(28), fill=MUTE, anchor='lm', alpha=a)
            d.rounded_rectangle([x - 10, yy - 14, x + 170, yy + 14], radius=14, fill=mix(PAPER, LINE, a))
            if f > 0.01: d.rounded_rectangle([x - 10, yy - 14, x - 10 + 180 * f, yy + 14], radius=14, fill=col)
    L.caption(d, t); return im

def baby(d, cx, cy, r, t, mouth='smile', look=0.0, alpha=1.0):
    d.rounded_rectangle([cx - r * 1.0, cy + r * 0.8, cx + r * 1.0, cy + r * 2.0], radius=int(r * 0.6), fill=mix(PAPER, (250, 200, 214), alpha))
    head(d, cx, cy, r, SKIN_C, 'short', t, mouth=mouth, look=look, off=2.1, alpha=alpha)
    d.arc([cx - r * 0.2, cy - r * 1.25, cx + r * 0.25, cy - r * 0.8], 180, 330, fill=mix(PAPER, P.HAIR, alpha), width=max(3, int(r * 0.08)))

def C6(t):
    sc = 'c6'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    heading(d, t, 'Start with what they already know', start=V.T(sc) - 0.2, y=130)
    tm = V.at(sc, 1, 'Maya'); tx = V.at(sc, 1, 'A taxi')
    a = pop(t, V.T(sc) + 0.9)
    if a > 0:
        d.rounded_rectangle([140, 220, 920, 860], radius=36, fill=mix(PAPER, CARD, a))
        rec = [pop(t, tm + 1.2 + k * 1.0) for k in range(2)]
        baby(d, 330, 470, 90, t, mouth='big' if rec[0] > 0.5 else 'o', look=1.0, alpha=a)
        for k, (who, top) in enumerate([('parent', None), ('teacher', (120, 170, 210))]):
            ka = pop(t, tm + 0.6 + k * 1.0)
            if ka > 0:
                bust(d, 640 + k * 170, 400 + k * 120, 56, t, who=who, alpha=ka, top=top, look=-1.0)
                if rec[k] > 0:
                    hx, hy = 560 + k * 170, 330 + k * 120; r = 22 * L.back(rec[k])
                    d.ellipse([hx - r, hy - r, hx, hy], fill=RED); d.ellipse([hx - r * 0.1, hy - r, hx + r * 0.9, hy], fill=RED)
                    d.polygon([(hx - r, hy - r * 0.45), (hx + r * 0.9, hy - r * 0.45), (hx - r * 0.05, hy + r * 0.9)], fill=RED)
        text(d, (530, 800), 'Maya learns faces, with no rules', HF(38), fill=SIGDK, anchor='mm', alpha=pop(t, tm + 0.8), bg=CARD)
    b = pop(t, V.T(sc) + 1.6)
    if b > 0:
        d.rounded_rectangle([1000, 220, 1780, 860], radius=36, fill=mix(PAPER, CARD, b))
        d.rectangle([1040, 600, 1740, 616], fill=mix(CARD, (200, 204, 216), b))
        taxi(d, 1260, 600, s=1.0, alpha=b, bob=4 * abs(math.sin(t * 9)) * b)
        on = pop(t, V.at(sc, 1, 'time of day') - 0.2, 0.8)
        clock(d, 1650, 330, 56, 9.0 + 0.5 * on, alpha=pop(t, V.at(sc, 1, 'time of day') - 0.4), bg=CARD)
        real, guess = 0.86, lerp(0.55, 0.84, on)
        for j, (lab, v, col) in enumerate([('real fare', real, (190, 196, 210)), ('guess', guess, GREEN)]):
            yy = 690 + j * 64
            text(d, (1060, yy), lab, POPM(30), fill=MUTE, anchor='lm', alpha=b, bg=CARD)
            d.rounded_rectangle([1240, yy - 16, 1720, yy + 16], radius=16, fill=mix(CARD, LINE, b))
            d.rounded_rectangle([1240, yy - 16, 1240 + 480 * v * b, yy + 16], radius=16, fill=col)
        if on > 0.9: check(d, 1700, 790, s=0.8, prog=cl((t - V.at(sc, 1, 'time of day') - 0.6) / 0.4))
    L.caption(d, t); return im

random.seed(7)
DOTS = [(random.uniform(260, 1660), random.uniform(250, 820), k % 3) for k in range(27)]
CENT = [(560, 560), (960, 380), (1360, 600)]
DCOL = [BLU, GREEN, RED]

def C7(t):
    sc = 'c7'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    g = pop(t, V.T(sc) + 0.6, 3.0)
    for k, (x, y, c) in enumerate(DOTS):
        cx, cy = CENT[c]; ang = k * 2.39996; rr = 40 + (k % 9) * 11
        tx_, ty_ = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
        px, py = lerp(x, tx_, g), lerp(y, ty_, g)
        col = mix((180, 186, 200), DCOL[c], g); r = 18
        d.ellipse([px - r, py - r, px + r, py + r], fill=col)
    if g > 0.1: text(d, (960, 150), 'they sort them, by eye', HF(44), fill=MUTE, anchor='mm', alpha=pop(t, V.T(sc) + 1.0) * (1 - pop(t, V.T(sc, 1) - 0.2)))
    n = popb(t, V.T(sc, 1) + 0.1)
    if n > 0:
        chip(d, 960, 150 + 20 * (1 - min(n, 1)), 'clustering', col=SIG, alpha=min(1, n), size=int(52 * max(.5, min(n, 1.05))), solid=True)
        text(d, (960, 880), 'the name arrives after the understanding', HF(40), fill=SIGDK, anchor='mm', alpha=pop(t, V.at(sc, 1, 'after') + 0.2))
    L.caption(d, t); return im

def C8(t):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    end_card(d, t, 'No code. No equations. Real understanding.', 'Explore the courses', sub='trainthemachine.com/courses', bstart=1.6)
    L.caption(d, t); return im

SCENES = list(zip(V.order, [C1, C2, C3, C4, C5, C6, C7, C8]))
OUTNAME = 'Train-the-Machine-FAQ-Coding.mp4'

if __name__ == '__main__':
    V.voice()
    m = sys.argv[1]
    if m == 'info': print(V.durs, round(sum(V.durs.values()), 1))
    elif m == 'render': V.render(SCENES, sys.argv[2:] or None)
    elif m == 'all': V.render_parallel(__file__); print(V.finish(OUTNAME))
    elif m == 'sheet':
        sh = []
        for sc in V.order:
            for i in range(len(LINES[sc])): sh.append((sc, V.E(sc, i) - 0.3))
        print(V.sheet(SCENES, sh, '/tmp/sheet_coding.png'))
