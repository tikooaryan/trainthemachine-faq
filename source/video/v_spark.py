"""Q10 video: My child gets excited at first, then loses interest. How do you keep the spark alive?"""
import sys, math
sys.path.insert(0, '/home/claude/scripts')
from vparts import *
from vkit import _w

LINES = {
 'e1': ["My child gets excited at first, then loses interest. How do you keep the spark alive?"],
 'e2': ["Every parent knows the pattern.", "A new hobby, a new kit, a week of excitement... then the box at the back of the cupboard."],
 'e3': ["Interest fades when nothing new is being discovered.", "So we designed for discovery, not novelty."],
 'e4': ["Each chapter opens with something the child already has an opinion about.", "So they're invested, before the lesson even begins."],
 'e5': ["And the surprises are engineered.", "A model that fails. A model that suddenly works. An agent that finally crosses the river."],
 'e6': ["Each lesson opens a door to the next.", "So it feels like a journey, not a list of topics."],
 'e7': ["Curiosity isn't something we add. Every child already carries it.", "We just keep giving it somewhere to go."],
 'e8': ["After a lesson, notice what your child asks... not what they remember. The questions are the spark."],
}
V = Video('spark', LINES, '/home/claude/vids/spark')

def flame(d, cx, cy, s, t, alpha=1.0, bg=PAPER):
    """cy = base of the flame."""
    if s <= 0 or alpha <= 0: return
    w = math.sin(t * 9) * 4 * s
    for col, k in (((250, 110, 60), 1.0), ((255, 170, 40), 0.72), ((255, 226, 90), 0.45)):
        r = 46 * s * k; top = cy - 150 * s * k
        c = mix(bg, col, alpha)
        d.ellipse([cx - r, cy - 2 * r, cx + r, cy], fill=c)
        d.polygon([(cx - r * 0.92, cy - r * 1.25), (cx + r * 0.92, cy - r * 1.25), (cx + w * k, top)], fill=c)

def gift(d, cx, cy, s, a, lid=0.0):
    m = lambda c: mix(PAPER, c, a)
    d.rounded_rectangle([cx - 90 * s, cy - 80 * s, cx + 90 * s, cy + 60 * s], radius=14, fill=m((240, 110, 120)))
    d.rectangle([cx - 14 * s, cy - 80 * s, cx + 14 * s, cy + 60 * s], fill=m((255, 214, 90)))
    ly = cy - 80 * s - 120 * s * lid; lx = 60 * s * lid
    d.rounded_rectangle([cx - 100 * s + lx, ly - 34 * s, cx + 100 * s + lx, ly], radius=10, fill=m((228, 90, 104)))
    d.rectangle([cx - 14 * s + lx, ly - 34 * s, cx + 14 * s + lx, ly], fill=m((255, 214, 90)))

def E1(t):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    title_card(d, t, 'FAQ · FOR PARENTS', ['“My child gets excited, then', 'loses interest. How do you', 'keep the spark alive?”'], size=70, y0=540, step=100)
    L.caption(d, t); return im

def E2(t):
    sc = 'e2'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    heading(d, t, 'Every parent knows the pattern', start=V.T(sc) - 0.2, y=140)
    tk = V.at(sc, 1, 'a new kit'); tw = V.at(sc, 1, 'a week'); tb = V.at(sc, 1, 'the box')
    lid = pop(t, tk, 0.4)
    level = pop(t, tk, 0.5) * (1 - 0.85 * pop(t, tw + 0.3, 1.6))
    away = pop(t, tb, 1.0)
    bust(d, 520, 470, 88, t, who='kid', mouth='big' if level > 0.6 else ('flat' if away > 0.2 else 'smile'), look=1.0, alpha=pop(t, V.T(sc) + 0.2))
    gx = lerp(820, 1500, away); gy = lerp(700, 560, away); gs = lerp(1.0, 0.55, away)
    if t > V.T(sc, 1) - 0.4: gift(d, gx, gy, gs, pop(t, V.T(sc, 1) - 0.4), lid=lid * (1 - away))
    if lid > 0.5 and level > 0.4:
        for k, (sx, sy) in enumerate([(-130, -200), (110, -230), (0, -280)]):
            sparkle(d, 820 + sx, 700 + sy, 26 * (0.7 + 0.3 * math.sin(t * 6 + k)), alpha=level)
    # excitement meter
    mx = 1100; a = pop(t, V.T(sc) + 0.4)
    text(d, (mx, 280), 'excitement', POPM(32), fill=MUTE, anchor='mm', alpha=a)
    d.rounded_rectangle([mx - 30, 320, mx + 30, 760], radius=30, fill=mix(PAPER, LINE, a))
    if level > 0.02: d.rounded_rectangle([mx - 30, 760 - 440 * level, mx + 30, 760], radius=30, fill=mix(LINE, (250, 150, 60), a))
    if t > tw:
        dd = min(7, 1 + int((t - tw) * 4))
        chip(d, mx, 830, f'Day {dd}', col=MUTE, alpha=pop(t, tw), size=32)
    # cupboard
    ca = pop(t, tb - 0.4)
    if ca > 0:
        d.rounded_rectangle([1360, 330, 1660, 760], radius=14, fill=mix(PAPER, (196, 160, 120), ca))
        d.rectangle([1380, 350, 1640, 740], fill=mix(PAPER, (226, 200, 170), ca))
        d.line([1380, 560, 1640, 560], fill=mix(PAPER, (196, 160, 120), ca), width=8)
        door = 1 - pop(t, tb + 1.1, 0.4)
        if door < 1:
            d.rectangle([1380, 350, 1380 + 260 * (1 - door), 740], fill=mix(PAPER, (180, 140, 100), ca))
    L.caption(d, t); return im

def chart(d, x0, y0, w, h, fn, prog, col, a):
    d.line([x0, y0 + h, x0 + w, y0 + h], fill=mix(PAPER, LINE, a), width=4)
    d.line([x0, y0, x0, y0 + h], fill=mix(PAPER, LINE, a), width=4)
    pts = []
    n = int(60 * prog)
    for k in range(n + 1):
        u = k / 60; pts.append((x0 + w * u, y0 + h - h * fn(u)))
    if len(pts) > 1: d.line(pts, fill=mix(PAPER, col, a), width=10, joint='curve')

def E3(t):
    sc = 'e3'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    a = pop(t, V.T(sc) - 0.2)
    text(d, (520, 220), 'Novelty', POP(56), fill=MUTE, anchor='mm', alpha=a)
    chart(d, 240, 300, 560, 420, lambda u: 0.95 * math.exp(-((u - 0.12) / 0.09) ** 2) if u < 0.12 else 0.95 * math.exp(-(u - 0.12) * 4.5), pop(t, V.T(sc), 2.6), (230, 120, 90), a)
    text(d, (520, 800), 'a spike, then the cupboard', HF(36), fill=MUTE, anchor='mm', alpha=pop(t, V.at(sc, 0, 'fades')))
    b = pop(t, V.T(sc, 1) - 0.2)
    if b > 0:
        text(d, (1400, 220), 'Discovery', POP(56), fill=SIG, anchor='mm', alpha=b)
        f = lambda u: 0.25 + 0.6 * u + 0.08 * math.sin(u * 22)
        chart(d, 1120, 300, 560, 420, f, pop(t, V.T(sc, 1), 2.6), GREEN, b)
        for k, u in enumerate([0.2, 0.5, 0.8]):
            if pop(t, V.T(sc, 1), 2.6) > u: sparkle(d, 1120 + 560 * u, 300 + 420 - 420 * f(u) - 40, 20, col=(255, 200, 0), alpha=b)
        text(d, (1400, 800), 'something new, again and again', HF(36), fill=SIGDK, anchor='mm', alpha=pop(t, V.at(sc, 1, 'discovery')))
        check(d, 1720, 220, s=1.1, prog=cl((t - V.at(sc, 1, 'discovery')) / 0.4))
    L.caption(d, t); return im

def E4(t):
    sc = 'e4'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    a = pop(t, V.T(sc) - 0.1)
    d.rounded_rectangle([280, 220, 1160, 600], radius=30, fill=mix(PAPER, CARD, a), outline=mix(PAPER, SIG, a), width=4)
    text(d, (720, 290), 'CHAPTER OPENER', POPM(32), fill=SIGDK, anchor='mm', alpha=a, bg=CARD)
    text(d, (720, 400), 'Can a computer read', POP(56), anchor='mm', alpha=a, bg=CARD)
    text(d, (720, 470), 'YOUR handwriting?', POP(56), fill=SIG, anchor='mm', alpha=a, bg=CARD)
    op = V.at(sc, 0, 'opinion')
    inv = t > V.T(sc, 1)
    bust(d, 1460, 500, 96, t, who='kid', mouth='big' if inv else ('o' if t > op else 'smile'), look=-1.0, alpha=pop(t, V.T(sc)))
    q = pop(t, op - 0.2)
    if q > 0:
        bubble(d, 1220, 160, 460, 120, alpha=q, tail=(1400, 380), thought=True)
        text(d, (1450, 220), 'No way. Bet it can’t!', HFB(40), fill=SIGDK, anchor='mm', alpha=q)
    if inv:
        chip(d, 1460, 820, 'invested before it begins', col=GREEN, alpha=pop(t, V.T(sc, 1) + 0.3), size=38)
        for k in range(3): sparkle(d, 1330 + k * 130, 700 - (k % 2) * 40, 18, alpha=pop(t, V.T(sc, 1) + 0.5 + k * 0.15))
    L.caption(d, t); return im

def E5(t):
    sc = 'e5'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    heading(d, t, 'Surprises, built in', start=V.T(sc) - 0.2, y=140)
    marks = [V.at(sc, 1, 'A model that fails'), V.at(sc, 1, 'suddenly works'), V.at(sc, 1, 'An agent')]
    n = sum(1 for m in marks if t > m + 0.3)
    xs = [430, 960, 1490]
    for k, (x, tm) in enumerate(zip(xs, marks)):
        a = pop(t, tm - 0.1)
        ph = pop(t, V.T(sc) + 0.3 + k * 0.25) * (1 - a)
        if ph > 0:
            d.rounded_rectangle([x - 230, 300, x + 230, 700], radius=30, outline=mix(PAPER, LINE, ph), width=5)
            text(d, (x, 500), '?', POP(120), fill=mix(PAPER, (200, 206, 226), ph), anchor='mm')
        if a <= 0: continue
        d.rounded_rectangle([x - 230, 300, x + 230, 700], radius=30, fill=mix(PAPER, CARD, a))
        if k < 2:
            model_card(d, x, 450, w=230, h=180, alpha=a, label='', bg=CARD)
            if k == 0: cross(d, x, 588, s=1.3, prog=cl((t - tm - 0.2) / 0.4))
            else:
                check(d, x, 588, s=1.3, prog=cl((t - tm - 0.2) / 0.4))
                for j in range(2): sparkle(d, x - 120 + j * 240, 360, 22, alpha=pop(t, tm + 0.3))
        else:
            d.rectangle([x - 200, 470, x + 200, 540], fill=mix(CARD, (170, 206, 246), a))
            d.rectangle([x - 220, 460, x - 150, 560], fill=mix(CARD, (160, 214, 160), a)); d.rectangle([x + 150, 460, x + 220, 560], fill=mix(CARD, (160, 214, 160), a))
            p = pop(t, tm, 1.2); ax = lerp(x - 185, x + 185, p); ay = 460 - 60 * abs(math.sin(p * math.pi * 3))
            d.ellipse([ax - 22, ay - 44, ax + 22, ay], fill=mix(CARD, (140, 150, 240) if p < 1 else GREEN, a))
            flag(d, x + 200, 460, col=(255, 204, 30), alpha=a, s=0.6)
        text(d, (x, 664), ['fails', 'suddenly works', 'finally crosses'][k], HF(38), fill=[RED, GREEN, SIGDK][k], anchor='mm', alpha=a, bg=CARD)
    flame(d, 960, 900, 0.35 + 0.18 * n, t, alpha=pop(t, V.T(sc, 1)))
    L.caption(d, t); return im

def E6(t):
    sc = 'e6'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    heading(d, t, 'Each lesson opens a door to the next', start=V.T(sc) - 0.2, y=140)
    d.rounded_rectangle([200, 700, 1720, 730], radius=15, fill=(226, 230, 246))
    xs = [380, 760, 1140, 1520]
    t0 = V.T(sc) + 0.4
    for k, x in enumerate(xs):
        o = pop(t, t0 + k * 0.9, 0.5)
        d.rounded_rectangle([x - 90, 400, x + 90, 700], radius=10, fill=(255, 238, 190) if o > 0 else (240, 242, 248))
        dw = 180 * (1 - o)
        d.rounded_rectangle([x - 90, 400, x - 90 + dw, 700], radius=10, fill=[BLU, PUR, GREEN, (250, 150, 60)][k])
        if dw > 30: d.ellipse([x - 90 + dw - 26, 545, x - 90 + dw - 12, 559], fill=(255, 255, 255))
        text(d, (x, 370), ['Numbers', 'Images', 'Sound', 'Next…'][k], POPM(34), anchor='mm', alpha=pop(t, t0 + k * 0.9 - 0.2))
    p = cl((t - t0) / (0.9 * 3.6)); wx = lerp(260, 1520, p)
    d.ellipse([wx - 24, 620, wx + 24, 668], fill=SKIN_C); d.rounded_rectangle([wx - 28, 664, wx + 28, 702], radius=12, fill=SHIRT)
    b = pop(t, V.at(sc, 1, 'not a list') - 0.2)
    if b > 0:
        x0 = 1460
        d.rounded_rectangle([x0, 160 + 40, x0 + 320, 340], radius=16, fill=mix(PAPER, CARD, b))
        for k in range(3):
            d.rectangle([x0 + 24, 222 + k * 36, x0 + 46, 244 + k * 36], outline=mix(PAPER, MUTE, b), width=3)
            d.line([x0 + 60, 233 + k * 36, x0 + 280, 233 + k * 36], fill=mix(PAPER, (190, 196, 210), b), width=6)
        cross(d, x0 + 160, 270, s=2.2, prog=cl((t - V.at(sc, 1, 'not a list')) / 0.4), width=10)
        chip(d, 960, 820, 'a journey', col=SIG, alpha=pop(t, V.at(sc, 1, 'journey') - 0.1), size=44, solid=True)
    L.caption(d, t); return im

def E7(t):
    sc = 'e7'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    bust(d, 480, 420, 100, t, who='kid', mouth='big', look=1.0, alpha=pop(t, V.T(sc) - 0.2))
    fa = pop(t, V.at(sc, 0, 'already carries') - 0.2)
    t1 = t - V.T(sc, 1)
    if t1 < 0:
        if fa > 0:
            r = 74 * fa
            d.ellipse([480 - r, 590 - r, 480 + r, 590 + r], fill=mix(SHIRT, (255, 236, 160), fa * 0.9))
            sparkle(d, 480, 590, 46 * (0.85 + 0.15 * math.sin(t * 6)), col=(255, 176, 0), alpha=fa, bg=SHIRT)
            text(d, (480, 820), 'already there', HF(38), fill=SIGDK, anchor='mm', alpha=fa)
    else:
        stops = [(900, 520), (1250, 380), (1600, 560)]
        names = ['Numbers', 'Images', 'Sound']
        p = cl(t1 / 2.6) * 3
        for k, (x, y) in enumerate(stops):
            lit = p > k + 0.9
            d.rounded_rectangle([x - 110, y - 80, x + 110, y + 80], radius=24, fill=(255, 240, 200) if lit else CARD, outline=(250, 170, 60) if lit else LINE, width=4)
            text(d, (x, y), names[k], POPM(36), fill=INK if lit else MUTE, anchor='mm', bg=(255, 240, 200) if lit else CARD)
        path = [(480, 590)] + [(x, y - 125) for x, y in stops]
        k = min(int(p), 2); f = p - k
        fx = lerp(path[k][0], path[k + 1][0], f) if p < 3 else stops[-1][0]; fy = lerp(path[k][1], path[k + 1][1], f) - 60 * math.sin(f * math.pi) if p < 3 else stops[-1][1] - 125
        for j in range(len(path) - 1):
            for u in range(0, 10):
                if j + u / 10 > p: break
                px = lerp(path[j][0], path[j + 1][0], u / 10); py = lerp(path[j][1], path[j + 1][1], u / 10)
                d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(250, 190, 90))
        d.ellipse([fx - 40, fy - 40, fx + 40, fy + 40], fill=(255, 236, 160))
        sparkle(d, fx, fy, 34 * (0.85 + 0.15 * math.sin(t * 6)), col=(255, 176, 0), bg=(255, 236, 160))
        text(d, (960, 860), 'somewhere to go', HF(42), fill=SIGDK, anchor='mm', alpha=pop(t1, 0.4))
    L.caption(d, t); return im

def E8(t):
    sc = 'e8'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    te = V.at(sc, 0, 'The questions') - 0.3
    sw = pop(t, te, 0.5)
    if sw < 1:
        al = 1 - sw
        V.chrome(d, sc)
        bust(d, 960, 520, 100, t, who='kid', mouth='big', look=0.0, alpha=al)
        qs = [('Why did it think that?', 560, 280), ('Can I train it again?', 1380, 300), ('What if we add more?', 600, 700), ('How does it know?', 1360, 720)]
        for k, (s, x, y) in enumerate(qs):
            ka = al * pop(t, V.T(sc) + 0.3 + k * 0.6)
            if ka > 0:
                f = HFB(40); w = d.textlength(s, font=f) + 70
                bubble(d, x - w / 2, y - 50, w, 100, alpha=ka)
                text(d, (x, y), s, f, fill=SIGDK, anchor='mm', alpha=ka)
        text(d, (960, 130), 'notice what they ask', HF(48), fill=MUTE, anchor='mm', alpha=al * pop(t, V.T(sc)))
    if sw > 0:
        L.draw_logo(d, 960 - 400, 200, 2.4, prog=cl((t - te) / 1.8), alpha=sw)
        text(d, (960, 470), 'The questions are the spark.', POP(56), fill=INK, anchor='mm', alpha=sw * pop(t, te + 0.4))
        b = pop(t, te + 1.0, 0.6)
        if b > 0:
            f = POP(52); w = d.textlength('Try the free AI Playground', font=f) + 140
            d.rounded_rectangle([960 - w / 2, 650 - 60, 960 + w / 2, 650 + 60], radius=60, fill=mix(PAPER, SIG, b))
            text(d, (960, 650), 'Try the free AI Playground', f, fill=(255, 255, 255), anchor='mm', alpha=b, bg=SIG)
            text(d, (960, 780), 'No sign-up  ·  trainthemachine.com', POPM(42), anchor='mm', alpha=pop(t, te + 1.4))
    L.caption(d, t); return im

SCENES = list(zip(V.order, [E1, E2, E3, E4, E5, E6, E7, E8]))
OUTNAME = 'Train-the-Machine-FAQ-Spark.mp4'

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
        sh.insert(9, ('e5', V.at('e5', 1, 'suddenly') + 0.5))
        print(V.sheet(SCENES, sh, '/tmp/sheet_spark.png'))
