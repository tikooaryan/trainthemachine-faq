"""Q11 video: How is it different from free tools like Teachable Machine or Code.org?"""
import sys, math, random
sys.path.insert(0, '/home/claude/scripts')
from vparts import *
from vkit import _w

LINES = {
 'f1': [("How is it different from free tools, like Teachable Machine, or Code dot org?", "How is it different from free tools like Teachable Machine or Code.org?")],
 'f2': ["Those are excellent tools, for a single activity.", "Train the Machine is a complete, grade-by-grade journey through the school year."],
 'f3': ["We admire the free tools that got children experimenting with AI.", "They're wonderful for an afternoon."],
 'f4': ["What schools told us they lacked was a path.", "Something structured, mapped to their board and grade, with a teacher at the centre."],
 'f5': ["So every hands-on activity sits inside a lesson.", "With a story, a short video, a quiz, and a moment to pause and reflect."],
 'f6': ["And the lessons build on each other. From numbers, to images, to sound."],
 'f7': ["Not a collection of lessons.", "A journey, with a teacher guiding it."],
 'f8': ["Train the Machine. Explore the courses."],
}
V = Video('tools', LINES, '/home/claude/vids/tools')
SAND, GRASS = (240, 226, 190), (150, 206, 140)

def island(d, cx, cy, s, a, label=None, bg=PAPER):
    d.ellipse([cx - 170 * s, cy - 40 * s, cx + 170 * s, cy + 70 * s], fill=mix(bg, SAND, a))
    d.ellipse([cx - 150 * s, cy - 60 * s, cx + 150 * s, cy + 40 * s], fill=mix(bg, GRASS, a))
    if label: text(d, (cx, cy + 120 * s), label, POPM(int(38 * s)), anchor='mm', alpha=a)

def F1(t):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    title_card(d, t, 'FAQ · FOR SCHOOLS', ['“How is it different from free tools', 'like Teachable Machine or Code.org?”'], size=64)
    L.caption(d, t); return im

def F2(t):
    sc = 'f2'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    m = pop(t, V.T(sc, 1) - 0.1, 0.9)
    a = pop(t, V.T(sc) - 0.2)
    x0 = lerp(960, 380, m); s0 = lerp(1.25, 0.9, m)
    island(d, x0, 560, s0, a, label='Class 6' if m > 0.6 else None)
    d.rounded_rectangle([x0 - 40 * s0, 470 * 1 - 40 * s0, x0 + 40 * s0, 470 + 40 * s0], radius=12, fill=mix(PAPER, (255, 204, 30), a))
    if m < 0.4:
        text(d, (960, 820), 'one great activity', HF(44), fill=SIGDK, anchor='mm', alpha=pop(t, V.at(sc, 0, 'single')) * (1 - m * 2.5))
        check(d, 1180, 470, s=1.3, prog=cl((t - V.at(sc, 0, 'excellent')) / 0.4) * (1 - m * 2.5), width=12)
    for k, (x, lab, col) in enumerate([(960, 'Class 7', PUR), (1540, 'Class 8', GREEN)]):
        ka = pop(t, V.T(sc, 1) + 0.9 + k * 0.5)
        if ka > 0:
            px = [x0, 960][k]
            bw = max(0.0, (x - px - 300) * ka)
            if bw > 2: d.rounded_rectangle([px + 150, 560, px + 150 + bw, 584], radius=8, fill=(214, 180, 140))
            island(d, x, 560, 0.9, ka, label=lab)
            d.ellipse([x - 36, 434, x + 36, 506], fill=mix(PAPER, col, ka))
    if m > 0.9: text(d, (960, 240), 'a grade-by-grade journey', POP(56), fill=SIG, anchor='mm', alpha=pop(t, V.at(sc, 1, 'journey') - 0.2))
    L.caption(d, t); return im

def F3(t):
    sc = 'f3'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    a = pop(t, V.T(sc) - 0.1)
    x0, y0, x1, y1 = screen(d, 760, 360, 520, 340, alpha=a)
    for k in range(4):
        L.face(d, x0 + 80 + k * 115, y0 + 120, 40, YEL if k % 2 == 0 else BLU, k % 2 == 0, alpha=a, bg=CARD)
    bust(d, 560, 520, 84, t, who='kid', mouth='big', look=1.0, alpha=a)
    bust(d, 1460, 540, 80, t, who='boy', mouth='big' if int(t * 3) % 2 else 'smile', look=-1.0, alpha=a)
    for k, (sx, sy) in enumerate([(700, 300), (1320, 290), (1020, 250)]):
        sparkle(d, sx, sy, 26 * (0.75 + 0.25 * math.sin(t * 5 + k)), alpha=pop(t, V.at(sc, 0, 'experimenting')))
    ha = pop(t, V.at(sc, 0, 'admire') - 0.1)
    if ha > 0:
        hx, hy, r = 960, 190, 34 * L.back(ha)
        d.ellipse([hx - r, hy - r, hx, hy], fill=RED); d.ellipse([hx - r * 0.1, hy - r, hx + r * 0.9, hy], fill=RED)
        d.polygon([(hx - r, hy - r * 0.45), (hx + r * 0.9, hy - r * 0.45), (hx - r * 0.05, hy + r * 0.9)], fill=RED)
    t1 = t - V.T(sc, 1)
    if t1 > -0.2:
        b = pop(t1, -0.2)
        clock(d, 1700, 240, 64, 15.0 + 2 * pop(t1, 0, 2.0), alpha=b)
        text(d, (960, 850), 'wonderful for an afternoon', HF(44), fill=SIGDK, anchor='mm', alpha=b)
    L.caption(d, t); return im

def F4(t):
    sc = 'f4'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    heading(d, t, 'What schools said they lacked: a path', start=V.T(sc) - 0.2, y=140)
    p = pop(t, V.T(sc) + 0.2, 2.6)
    pts = [(200 + u * 1520, 560 + 120 * math.sin(u * math.pi * 1.6)) for u in [k / 60 for k in range(61)]]
    n = int(60 * p)
    for k in range(0, n, 2):
        d.ellipse([pts[k][0] - 9, pts[k][1] - 9, pts[k][0] + 9, pts[k][1] + 9], fill=SIG)
    for k, (frag, s, u) in enumerate([('structured', 'structured', 0.16), ('mapped', 'mapped to board and grade', 0.5), ('teacher', 'a teacher at the centre', 0.84)]):
        ka = pop(t, V.at(sc, 1, frag) - 0.1)
        if ka > 0:
            x, y = 200 + u * 1520, 560 + 120 * math.sin(u * math.pi * 1.6)
            chip(d, x, y - 120 + (40 if k == 1 else 0), s, col=SIGDK if k < 2 else GREEN, alpha=ka, size=36)
    ta = pop(t, V.at(sc, 1, 'teacher') + 0.3)
    if ta > 0:
        u = 0.5; x, y = 200 + u * 1520, 560 + 120 * math.sin(u * math.pi * 1.6)
        teacher(d, x, y + 300, t, s=0.5, mouth='smile', alpha=ta, arm_up=0.8)
    L.caption(d, t); return im

def F5(t):
    sc = 'f5'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    a = pop(t, V.T(sc) - 0.1)
    d.rounded_rectangle([460, 190, 1460, 870], radius=50, fill=mix(PAPER, CARD, a), outline=mix(PAPER, SIG, a), width=5)
    text(d, (960, 250), 'A lesson', POP(50), fill=SIG, anchor='mm', alpha=a, bg=CARD)
    ca = pop(t, V.at(sc, 0, 'hands-on') - 0.2)
    if ca > 0:
        d.rounded_rectangle([880, 450, 1040, 610], radius=26, fill=mix(CARD, GREEN, ca))
        d.ellipse([935, 505, 985, 555], fill=mix(CARD, (255, 255, 255), ca))
        text(d, (960, 650), 'hands-on activity', POPM(34), anchor='mm', alpha=ca, bg=CARD)
    items = [('a story', 'story', 640, 400), ('a short video', 'short video', 1280, 400), ('a quiz', 'quiz', 640, 700), ('pause and reflect', 'pause & reflect', 1280, 700)]
    for k, (frag, lab, x, y) in enumerate(items):
        ka = pop(t, V.at(sc, 1, frag) - 0.15)
        if ka <= 0: continue
        s = max(0.4, min(1.0, popb(t, V.at(sc, 1, frag) - 0.15)))
        if k == 0: book(d, x - 70 * s, y - 50 * s, 140 * s, 100 * s, col=BLU, alpha=ka, bg=CARD)
        elif k == 1:
            d.rounded_rectangle([x - 70 * s, y - 46 * s, x + 70 * s, y + 46 * s], radius=14, fill=mix(CARD, RED, ka))
            d.polygon([(x - 16 * s, y - 24 * s), (x - 16 * s, y + 24 * s), (x + 24 * s, y)], fill=(255, 255, 255))
        elif k == 2:
            d.ellipse([x - 50 * s, y - 50 * s, x + 50 * s, y + 50 * s], fill=mix(CARD, PUR, ka))
            text(d, (x, y + 2), '?', _w(int(64 * s), 700), fill=(255, 255, 255), anchor='mm', alpha=ka, bg=PUR)
        else:
            d.ellipse([x - 50 * s, y - 50 * s, x + 50 * s, y + 50 * s], fill=mix(CARD, (255, 204, 30), ka))
            d.rounded_rectangle([x - 22 * s, y - 24 * s, x - 6 * s, y + 24 * s], radius=4, fill=(255, 255, 255)); d.rounded_rectangle([x + 6 * s, y - 24 * s, x + 22 * s, y + 24 * s], radius=4, fill=(255, 255, 255))
        text(d, (x, y + 90), lab, POPM(32), anchor='mm', alpha=ka, bg=CARD)
    L.caption(d, t); return im

def F6(t):
    sc = 'f6'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    heading(d, t, 'Lessons that build on each other', start=V.T(sc) - 0.2, y=140)
    steps = [('numbers', 'Numbers', BLU, 420, 760, 160), ('images', 'Images', PUR, 960, 760, 320), ('sound', 'Sound', GREEN, 1500, 760, 480)]
    for k, (frag, lab, col, x, base, hgt) in enumerate(steps):
        ts = V.at(sc, 0, frag) - 0.6; ka = pop(t, ts, 0.5)
        ph = pop(t, V.T(sc) + 0.2 + k * 0.2) * (1 - ka)
        if ph > 0:
            d.rounded_rectangle([x - 230, base - hgt, x + 230, base], radius=24, outline=mix(PAPER, LINE, ph), width=5)
            text(d, (x, base - hgt / 2), str(k + 1), POP(64), fill=mix(PAPER, (205, 210, 228), ph), anchor='mm')
        if ka <= 0: continue
        h = hgt * ka
        d.rounded_rectangle([x - 230, base - h, x + 230, base], radius=24, fill=mix(PAPER, col, 0.25 + 0.75 * ka))
        if ka > 0.7:
            yy = base - h + 70
            if k == 0: text(d, (x, yy), '1 2 3', POP(64), fill=(255, 255, 255), anchor='mm', bg=col)
            elif k == 1:
                d.rectangle([x - 70, yy - 40, x + 70, yy + 40], fill=(255, 255, 255))
                d.polygon([(x - 70, yy + 40), (x - 20, yy - 10), (x + 20, yy + 25), (x + 45, yy), (x + 70, yy + 40)], fill=col)
            else:
                for j in range(7):
                    hh = [20, 50, 80, 60, 90, 40, 20][j]
                    d.rounded_rectangle([x - 90 + j * 28, yy - hh / 2, x - 74 + j * 28, yy + hh / 2], radius=6, fill=(255, 255, 255))
            text(d, (x, base + 50), lab, POPM(40), anchor='mm', alpha=ka)
        if k > 0 and ka > 0.5:
            px = steps[k - 1][3]; L.arrow(d, px + 120, base - steps[k - 1][5] - 60, x - 120, base - h - 30, col=SIG, w=8, prog=cl((ka - 0.5) * 2))
    L.caption(d, t); return im

random.seed(3)
CARDS = [(random.uniform(380, 1540), random.uniform(260, 720), random.uniform(-0.5, 0.5), k) for k in range(8)]
CCOL = [BLU, PUR, GREEN, RED, (255, 204, 30), SIG, (250, 150, 60), (90, 190, 200)]

def rcard(d, cx, cy, w, h, ang, col, a):
    c, s_ = math.cos(ang), math.sin(ang)
    pts = [(cx + x * c - y * s_, cy + x * s_ + y * c) for x, y in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]
    d.polygon(pts, fill=mix(PAPER, col, a))

def F7(t):
    sc = 'f7'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    lineup = pop(t, V.T(sc, 1) - 0.2, 1.2)
    for (x, y, ang, k) in CARDS:
        tx, ty = 330 + k * 180, 700
        cx, cy = lerp(x, tx, lineup), lerp(y, ty, lineup)
        rcard(d, cx, cy, 150, 104, ang * (1 - lineup), CCOL[k], pop(t, V.T(sc) - 0.2 + k * 0.05))
    if lineup < 0.3:
        text(d, (960, 150), 'a collection', HF(50), fill=MUTE, anchor='mm', alpha=pop(t, V.T(sc)) * (1 - lineup * 3))
        cross(d, 1240, 150, s=1.3, prog=cl((t - V.at(sc, 0, 'collection')) / 0.4) * (1 - lineup * 3), width=10)
    if lineup > 0.6:
        g = pop(t, V.at(sc, 1, 'teacher') - 0.4, 0.8)
        walk = pop(t, V.at(sc, 1, 'teacher'), 2.4)
        tx = lerp(360, 760, walk)
        teacher(d, tx, 620, t, s=0.55, mouth='smile', alpha=g, arm_up=0.9)
        for k, (who, top) in enumerate([('kid', SHIRT), ('boy', None), ('kid', GIRL2)]):
            kx = tx - 140 - k * 110
            if kx > 60: bust(d, kx, 480, 40, t, who=who, mouth='smile', look=1.0, alpha=g, top=top)
        text(d, (1340, 300), 'a journey', POP(64), fill=SIG, anchor='mm', alpha=pop(t, V.at(sc, 1, 'journey') - 0.1))
        text(d, (1340, 380), 'with a teacher guiding it', HF(44), fill=SIGDK, anchor='mm', alpha=pop(t, V.at(sc, 1, 'guiding') - 0.2))
    L.caption(d, t); return im

def F8(t):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    end_card(d, t, 'A journey, with a teacher guiding it.', 'Explore the courses', sub='trainthemachine.com/courses', bstart=1.6)
    L.caption(d, t); return im

SCENES = list(zip(V.order, [F1, F2, F3, F4, F5, F6, F7, F8]))
OUTNAME = 'Train-the-Machine-FAQ-Tools.mp4'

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
        print(V.sheet(SCENES, sh, '/tmp/sheet_tools.png'))
