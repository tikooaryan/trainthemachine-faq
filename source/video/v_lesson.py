"""Q8 video (for students): What will I actually do in a lesson?"""
import sys, math
sys.path.insert(0, '/home/claude/scripts')
from vparts import *
from vkit import _w

LINES = {
 's1': ["What will I actually do in a lesson?"],
 's2': ["You'll try things before anyone explains them.", "Get some of them wrong... and work out why."],
 's3': ["You'll train a model to predict taxi fares...", "and make it smarter, by adding the time of day."],
 's4': ["You'll teach a computer to recognise your own handwriting... and your own voice."],
 's5': ["You'll watch an AI agent try to cross a river. Badly at first... then cleanly.", "And you decide how much it trains."],
 's6': ["Somewhere along the way, you'll accidentally teach a model the wrong lesson.", "That's the best part."],
 's7': ["By the end of the first course, you'll have trained more than ten real learning machines.",
        "And you'll be the one in the room asking: wait... how does it know that?"],
 's8': ["Start in the free AI Playground."],
}
V = Video('lesson', LINES, '/home/claude/vids/lesson')

def S1(t):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    title_card(d, t, 'FAQ · FOR STUDENTS', ['“What will I actually do', 'in a lesson?”'], size=84)
    L.caption(d, t); return im

def S2(t):
    sc = 's2'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    tp = V.at(sc, 0, 'try') + 0.2
    press = pop(t, tp, 0.25) * (1 - pop(t, tp + 0.35, 0.25))
    wrong = t > V.at(sc, 1, 'wrong'); why = t > V.at(sc, 1, 'work out why')
    hx, hy, khy = kid(d, 520, 900, t, s=1.0, mouth='o' if (wrong and not why) else ('big' if why else 'smile'), look=1.0, point=(820, 560 + 20 * press), alpha=pop(t, V.T(sc) - 0.4))
    d.rounded_rectangle([780, 600, 1020, 860], radius=24, fill=(214, 220, 240))
    d.ellipse([820, 520 + 24 * press, 980, 620 + 24 * press], fill=RED)
    text(d, (900, 568 + 24 * press), 'TRY', POP(44), fill=(255, 255, 255), anchor='mm', bg=RED)
    ra = pop(t, tp + 0.4)
    if ra > 0:
        d.rounded_rectangle([1180, 300, 1660, 620], radius=30, fill=mix(PAPER, CARD, ra), outline=mix(PAPER, LINE, ra), width=4)
        model_card(d, 1420, 430, w=260, h=180, alpha=ra, label='', bg=CARD)
        text(d, (1420, 575), 'what happens?', HF(36), fill=MUTE, anchor='mm', alpha=ra, bg=CARD)
    L.stamp(d, 1420, 720, 'Oops!', RED, cl((t - V.at(sc, 1, 'wrong') + 0.1) / 0.45), size=80)
    if why:
        q = pop(t, V.at(sc, 1, 'work out why'))
        bubble(d, 150, 170, 300, 110, alpha=q, tail=(420, 330), thought=True)
        text(d, (300, 225), 'Why?', HFB(52), fill=SIGDK, anchor='mm', alpha=q)
        P.lightbulb(d, 520, khy - 190, pop(t, V.at(sc, 1, 'work out why') + 0.7))
    L.caption(d, t); return im

def S3(t):
    sc = 's3'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    heading(d, t, 'Train a model to predict taxi fares', start=V.T(sc) - 0.2, y=140)
    a = pop(t, V.T(sc))
    d.rectangle([160, 560, 1000, 578], fill=mix(PAPER, (200, 204, 216), a))
    for k in range(5): d.rectangle([200 + k * 170, 566, 280 + k * 170, 572], fill=(255, 255, 255))
    tx = lerp(300, 700, pop(t, V.T(sc), 3.0))
    taxi(d, tx, 560, s=1.15, alpha=a, bob=4 * abs(math.sin(t * 9)) * a)
    on = pop(t, V.at(sc, 1, 'time of day') - 0.2, 0.9)
    clock(d, 1020, 290, 66, 9.0 + 0.5 * on, alpha=pop(t, V.at(sc, 1, 'time of day') - 0.5))
    if on > 0: text(d, (1020, 400), 'time of day', HF(36), fill=SIGDK, anchor='mm', alpha=on)
    real, guess = 0.84, lerp(0.5, 0.82, on)
    bx = 1180
    for j, (lab, v, col) in enumerate([('Real fare', real, (190, 196, 210)), ('Your model’s guess', guess, GREEN)]):
        yy = 340 + j * 150
        text(d, (bx, yy - 48), lab, POPM(38), fill=MUTE if j == 0 else INK, anchor='lm', alpha=a)
        d.rounded_rectangle([bx, yy - 22, bx + 520, yy + 22], radius=22, fill=mix(PAPER, LINE, a))
        d.rounded_rectangle([bx, yy - 22, bx + 520 * v * a, yy + 22], radius=22, fill=col)
    if on > 0.95:
        chip(d, 1440, 720, 'smarter', col=GREEN, alpha=pop(t, V.at(sc, 1, 'time of day') + 0.8), size=44, solid=True)
    L.caption(d, t); return im

def S4(t):
    sc = 's4'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    th = V.at(sc, 0, 'handwriting') - 0.6
    x0, y0, x1, y1 = screen(d, 230, 220, 640, 500, frame=(60, 66, 82), inner=(255, 255, 255))
    q = cl((t - th) / 1.4)
    if q > 0:
        # a hand-drawn "3": two bumps on the right
        pts = []
        N = 48
        for k in range(int(N * q) + 1):
            u = k / N
            if u < 0.5:
                a_ = lerp(-2.6, 1.57, u / 0.5); cx_, cy_, r_ = 545, 390, 78
            else:
                a_ = lerp(-1.57, 2.6, (u - 0.5) / 0.5); cx_, cy_, r_ = 545, 546, 78
            pts.append((cx_ + r_ * math.cos(a_), cy_ + r_ * math.sin(a_)))
        if len(pts) > 1: d.line(pts, fill=INK, width=18, joint='curve')
    if q >= 1:
        text(d, (550, 790), 'Model: “3”', POP(48), anchor='mm', alpha=pop(t, th + 1.6)); check(d, 750, 790, s=1.1, prog=cl((t - th - 1.8) / 0.4))
    text(d, (550, 175), 'your handwriting', HF(40), fill=SIGDK, anchor='mm', alpha=pop(t, th))
    tv = V.at(sc, 0, 'voice') - 0.4; va = pop(t, tv)
    if va > 0:
        d.rounded_rectangle([1170, 300, 1270, 470], radius=50, fill=mix(PAPER, NAVY, va)); d.arc([1140, 380, 1300, 520], 0, 180, fill=mix(PAPER, NAVY, va), width=10); d.line([1220, 520, 1220, 580], fill=mix(PAPER, NAVY, va), width=10)
        for j in range(9):
            hh = (30 + 70 * abs(math.sin(t * 7 + j))) * va
            d.rounded_rectangle([1360 + j * 36, 400 - hh / 2, 1382 + j * 36, 400 + hh / 2], radius=8, fill=mix(PAPER, PUR, va))
        text(d, (1460, 790), 'Model: “hello”', POP(48), anchor='mm', alpha=pop(t, tv + 1.0)); check(d, 1690, 790, s=1.1, prog=cl((t - tv - 1.2) / 0.4))
        text(d, (1400, 175), 'your voice', HF(40), fill=SIGDK, anchor='mm', alpha=va)
    L.caption(d, t); return im

STONES = [620, 800, 980, 1160, 1340]

def river(d, t, ax, ay, splash=0.0, sx=0, win=0.0, alpha=1.0):
    d.rectangle([520, 520, 1440, 700], fill=mix(PAPER, (170, 206, 246), alpha))
    for k in range(6):
        wx = 560 + ((t * 60 + k * 160) % 860)
        d.arc([wx - 40, 600 + (k % 3) * 24, wx + 40, 630 + (k % 3) * 24], 200, 340, fill=mix(PAPER, (214, 232, 252), alpha), width=4)
    d.rounded_rectangle([160, 500, 560, 720], radius=30, fill=mix(PAPER, (160, 214, 160), alpha))
    d.rounded_rectangle([1400, 500, 1800, 720], radius=30, fill=mix(PAPER, (160, 214, 160), alpha))
    for x in STONES: d.ellipse([x - 62, 560, x + 62, 616], fill=mix(PAPER, (196, 200, 210), alpha))
    flag(d, 1680, 560, col=(255, 204, 30), alpha=alpha)
    if splash > 0:
        r = 30 + 110 * splash
        d.ellipse([sx - r, 600 - r * 0.3, sx + r, 600 + r * 0.3], outline=mix(PAPER, (120, 170, 240), alpha * (1 - splash)), width=6)
    if ay < 640:
        col = mix((140, 150, 240), GREEN, win)
        d.ellipse([ax - 46, ay - 92, ax + 46, ay], fill=mix(PAPER, col, alpha))
        d.ellipse([ax - 30, ay - 140, ax + 30, ay - 80], fill=mix(PAPER, col, alpha))
        for e in (-12, 12): d.ellipse([ax + e - 6, ay - 118, ax + e + 6, ay - 106], fill=mix(PAPER, INK, alpha))

def hop_path(u, stops):
    """u in [0, len(stops)-1]: position along hops with arcs."""
    k = min(int(u), len(stops) - 2); f = u - k
    x = lerp(stops[k], stops[k + 1], f); y = 588 - 110 * math.sin(f * math.pi)
    return x, y

def S5(t):
    sc = 's5'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    heading(d, t, 'An AI agent learning to cross a river', start=V.T(sc) - 0.2, y=140)
    t_a = V.at(sc, 0, 'try to cross'); t_b = V.at(sc, 0, 'then cleanly') - 0.3
    stops = [360] + STONES + [1560]
    ax, ay, splash, sx, win = 360, 588, 0.0, 0, 0.0
    if t_a < t < t_b:
        u = (t - t_a) / 0.45
        if u < 2: ax, ay = hop_path(u, stops)
        else:
            fall = (t - t_a - 0.9); ax = stops[2] + 30 * min(fall, 1); ay = 588 + 160 * min(1, fall * 1.4); splash = cl(fall / 1.0); sx = stops[2]
    elif t >= t_b:
        u = (t - t_b) / 0.32
        if u < len(stops) - 1: ax, ay = hop_path(u, stops)
        else:
            ax = stops[-1]; ex = t - t_b - 0.32 * (len(stops) - 1); ay = 588 - 60 * abs(math.sin(ex * 7)) * max(0, 1 - ex / 1.4); win = cl(ex * 2)
    river(d, t, ax, ay, splash, sx, win)
    rounds = 10 if t < t_b - 0.4 else 100
    gl = pop(t, V.T(sc, 1) - 0.1)
    text(d, (560, 820), 'Training', POPM(40), anchor='lm')
    d.rounded_rectangle([760, 800, 1360, 840], radius=20, fill=LINE)
    f = (lerp(0.1, 1.0, pop(t, t_b - 0.6, 0.5)))
    d.rounded_rectangle([760, 800, 760 + 600 * f, 840], radius=20, fill=SIG)
    r_ = 30 + 6 * gl * abs(math.sin(t * 5))
    d.ellipse([760 + 600 * f - r_, 820 - r_, 760 + 600 * f + r_, 820 + r_], fill=(255, 255, 255), outline=SIG, width=6)
    text(d, (1400, 820), f'{rounds} rounds', POP(40), anchor='lm')
    if gl > 0: text(d, (960, 890), 'you decide', HF(40), fill=SIGDK, anchor='mm', alpha=gl)
    L.caption(d, t); return im

def S6(t):
    sc = 's6'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    a = pop(t, V.T(sc) - 0.2)
    for k in range(8):
        L.face(d, 260 + (k % 4) * 130, 330 + (k // 4) * 150, 50, YEL if k < 4 else BLU, k < 4, alpha=a * pop(t, V.T(sc) + k * 0.1))
    text(d, (455, 585), 'training data', HF(36), fill=MUTE, anchor='mm', alpha=a)
    tt = V.at(sc, 0, 'wrong lesson') - 1.0
    L.arrow(d, 800, 360, 960, 360, col=INK, prog=cl((t - V.T(sc) - 0.8) / 0.5))
    model_card(d, 1100, 360, w=240, h=190, alpha=pop(t, V.T(sc) + 0.8), label='')
    fa = pop(t, tt)
    if fa > 0:
        L.face(d, 1460, 360, 76, BLU, True, alpha=fa)
        text(d, (1460, 480), 'test: a blue smile', HF(34), fill=MUTE, anchor='mm', alpha=fa)
        text(d, (1460, 560), '→ “Sad”', POP(52), fill=RED, anchor='mm', alpha=pop(t, tt + 0.8))
        L.stamp(d, 1460, 660, 'wrong lesson!', RED, cl((t - V.at(sc, 0, 'wrong lesson')) / 0.45), size=58)
    t1 = t - V.T(sc, 1)
    if t1 > -0.3:
        q = pop(t1, -0.3)
        bust(d, 620, 760, 74, t, who='kid', mouth='big', look=1.0, alpha=q)
        bubble(d, 720, 640, 500, 110, alpha=q, tail=(690, 760))
        text(d, (970, 695), 'Ha! It learned colour!', HFB(44), fill=SIGDK, anchor='mm', alpha=q)
        text(d, (1500, 780), 'the best part', HF(44), fill=SIG, anchor='mm', alpha=pop(t1, 0.6))
    L.caption(d, t); return im

def mini_machine(d, cx, cy, s, a, k):
    d.rounded_rectangle([cx - 52 * s, cy - 52 * s, cx + 52 * s, cy + 52 * s], radius=int(16 * s), fill=mix(PAPER, (255, 255, 255), a), outline=mix(PAPER, SIG, a), width=3)
    for j in range(3):
        r = 9 * s; px = cx + (-22 if j % 2 == 0 else 22) * s; py = cy + (-24 + j * 24) * s
        d.ellipse([px - r, py - r, px + r, py + r], fill=mix(PAPER, L.DOTS[(k + j) % 5], a))

def S7(t):
    sc = 's7'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    sw = pop(t, V.T(sc, 1) - 0.3, 0.5)
    t0 = V.at(sc, 0, 'trained')
    n = 0
    for k in range(11):
        ka = pop(t, t0 - 0.6 + k * 0.22, 0.3)
        if ka > 0:
            n = k + 1
            row, col = divmod(k, 6)
            mini_machine(d, 430 + col * 210 + row * 105, 360 + row * 170 - 140 * sw, 1.0, ka * (1 - 0.6 * sw), k)
    if n: text(d, (960, 180 - 60 * sw), f'{n if n < 11 else "10+"} learning machines', POP(60), fill=SIG, anchor='mm', alpha=1 - 0.5 * sw)
    if sw > 0:
        for k, (x, who, top) in enumerate([(560, 'boy', None), (1360, 'kid', GIRL2)]):
            bust(d, x, 700, 60, t, who=who, mouth='o', look=0.6 if x < 960 else -0.6, alpha=sw * 0.85, top=top)
        kx = 960
        bust(d, kx, 660, 74, t, who='kid', mouth='big', look=0.0, alpha=sw)
        d.line([kx + 70, 720, kx + 120, 560], fill=mix(PAPER, SHIRT, sw), width=30); d.ellipse([kx + 100, 530, kx + 140, 570], fill=mix(PAPER, SKIN_C, sw))
        q = pop(t, V.at(sc, 1, 'wait') - 0.1)
        if q > 0:
            bubble(d, 1060, 400, 620, 120, alpha=q, tail=(1060, 560))
            text(d, (1370, 460), 'Wait… how does it know that?', HFB(40), fill=SIGDK, anchor='mm', alpha=q)
    L.caption(d, t); return im

def S8(t):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    end_card(d, t, 'Try first. Get it wrong. Work out why.', 'Start in the AI Playground', sub='No sign-up  ·  trainthemachine.com', bstart=1.4)
    L.caption(d, t); return im

SCENES = list(zip(V.order, [S1, S2, S3, S4, S5, S6, S7, S8]))
OUTNAME = 'Train-the-Machine-FAQ-Students.mp4'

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
        sh.insert(9, ('s5', V.at('s5', 0, 'Badly') + 0.6))
        print(V.sheet(SCENES, sh, '/tmp/sheet_lesson.png'))
