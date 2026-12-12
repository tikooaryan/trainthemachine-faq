"""Q4 video: I'm not an AI expert. Can I still teach this?"""
import sys, math
sys.path.insert(0, '/home/claude/scripts')
from vparts import *
from vkit import _w

LINES = {
 'k1': ["I'm not an AI expert. Can I still teach this?"],
 'k2': ["Yes. Most teachers who use Train the Machine started exactly where you are.",
        "When we spoke to schools, teachers told us they were as new to AI as their students."],
 'k3': ["So we built the platform to carry them, not to test them.",
        "Every lesson comes ready to run. Objectives, a short video, a hands-on activity, a quiz, slides... and a Teacher's Corner that students never see."],
 'k4': [("Discussion prompts, like... why do you think it chose that?... turn each activity into a conversation.",
         "Discussion prompts like “Why do you think it chose that?” turn each activity into a conversation."),
        "One you can lead, without knowing the answer in advance."],
 'k5': ["And we go beyond the platform, with training workshops for teachers.",
        "Because we believe in a simple chain. Train the teachers first. The teachers train the children."],
 'k6': ["You don't need every answer. You need good questions... and we give you those too."],
}
V = Video('kit', LINES, '/home/claude/vids/kit')

def qmark(d, cx, cy, a, r=46, col=SIG):
    if a <= 0: return
    rr = r * L.back(a)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=mix(PAPER, col, min(1, a)))
    text(d, (cx, cy + 3), '?', _w(int(60 * max(a, .3) * r / 46), 700), fill=(255, 255, 255), anchor='mm', alpha=min(1, a), bg=col)

def K1(t):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    title_card(d, t, 'FAQ · FOR TEACHERS', ['“I’m not an AI expert.', 'Can I still teach this?”'], size=84)
    L.caption(d, t); return im

def K2(t):
    sc = 'k2'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    a = pop(t, V.T(sc) - 0.3, 0.6)
    _, _, thy = teacher(d, 420, 900, t, s=0.95, mouth=talking(t, V.T(sc), V.T(sc) + 1.0) if t < V.T(sc, 1) else 'smile', look=1.0, alpha=a)
    y = popb(t, V.T(sc) + 0.1)
    if y > 0: text(d, (1180, 300), 'Yes.', POP(int(150 * max(.4, min(y, 1.1)))), fill=SIG, anchor='mm')
    b = pop(t, V.at(sc, 0, 'started') - 0.2)
    if b > 0: chip(d, 1180, 470, 'started exactly where you are', col=SIGDK, alpha=b, size=40)
    # line 2: everyone is new to AI
    t1 = t - V.T(sc, 1)
    if t1 > -0.2:
        c = pop(t1, -0.2, 0.5)
        for k, (x, who, top) in enumerate([(1060, 'kid', SHIRT), (1300, 'boy', None), (1540, 'kid', GIRL2)]):
            ka = pop(t1, 0.1 + k * 0.15, 0.45)
            bust(d, x, 680, 64, t, who=who, mouth='o' if t1 > 1.8 else 'smile', look=-1.0, alpha=ka, top=top)
            qmark(d, x, 560, cl((t1 - 1.0 - k * 0.2) / 0.4), r=34)
        qmark(d, 420, thy - 140, cl((t1 - 0.7) / 0.4), r=46)
        text(d, (1300, 900), 'new to AI, together', HF(40), fill=MUTE, anchor='mm', alpha=pop(t1, 2.0, 0.6))
    L.caption(d, t); return im

ITEMS = [('Objectives', 'Objectives'), ('a short video', 'Short video'), ('a hands-on activity', 'Hands-on activity'),
         ('a quiz', 'Quiz'), ('slides', 'Slides'), ("Teacher's Corner", 'Teacher’s Corner')]
SLOT = [(380, 470), (640, 330), (900, 270), (1160, 270), (1420, 330), (1640, 480)]

def item_icon(d, k, cx, cy, a, s=1.0):
    m = lambda c: mix(PAPER, c, a)
    if k == 0:
        for r, col in ((54, (255, 204, 30)), (36, (255, 255, 255)), (20, (255, 204, 30))):
            d.ellipse([cx - r * s, cy - r * s, cx + r * s, cy + r * s], fill=m(col))
    elif k == 1:
        d.rounded_rectangle([cx - 66 * s, cy - 44 * s, cx + 66 * s, cy + 44 * s], radius=14, fill=m(RED))
        d.polygon([(cx - 16 * s, cy - 22 * s), (cx - 16 * s, cy + 22 * s), (cx + 22 * s, cy)], fill=m((255, 255, 255)))
    elif k == 2:
        d.rounded_rectangle([cx - 46 * s, cy - 46 * s, cx + 46 * s, cy + 46 * s], radius=16, fill=m(GREEN))
        d.ellipse([cx - 14 * s, cy - 14 * s, cx + 14 * s, cy + 14 * s], fill=m((255, 255, 255)))
    elif k == 3:
        d.ellipse([cx - 50 * s, cy - 50 * s, cx + 50 * s, cy + 50 * s], fill=m(PUR))
        text(d, (cx, cy + 2), '?', _w(int(64 * s), 700), fill=(255, 255, 255), anchor='mm', alpha=a, bg=PUR)
    elif k == 4:
        for j in range(3):
            o = (2 - j) * 12 * s
            d.rounded_rectangle([cx - 60 * s + o, cy - 40 * s - o, cx + 60 * s + o, cy + 36 * s - o], radius=10, fill=m(BLU if j == 2 else (150, 186, 245)))
    else:
        d.rounded_rectangle([cx - 54 * s, cy - 42 * s, cx + 54 * s, cy + 42 * s], radius=12, fill=m((44, 48, 62)))
        d.rounded_rectangle([cx - 18 * s, cy - 6 * s, cx + 18 * s, cy + 22 * s], radius=6, fill=m((255, 204, 30)))
        d.arc([cx - 12 * s, cy - 24 * s, cx + 12 * s, cy + 4 * s], 180, 360, fill=m((255, 204, 30)), width=int(6 * s))

def K3(t):
    sc = 'k3'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    sw = pop(t, V.T(sc, 1) - 0.4, 0.5)
    if sw < 1:
        al = 1 - sw
        # carry, not test
        lift = 90 * pop(t, V.at(sc, 0, 'carry'), 0.8)
        d.rounded_rectangle([300, 820 - lift, 760, 880 - lift * 0.2], radius=30, fill=mix(PAPER, (222, 228, 252), al))
        text(d, (530, 851 - lift * 0.6), 'Train the Machine', POPM(34), fill=SIGDK, anchor='mm', alpha=al, bg=(222, 228, 252))
        teacher(d, 530, 820 - lift, t, s=0.72, mouth='big' if lift > 100 else 'smile', look=1.0, alpha=al, arm_up=pop(t, V.at(sc, 0, 'carry') + 0.5))
        text(d, (530, 150), 'carry them', POP(56), fill=SIG, anchor='mm', alpha=al * pop(t, V.at(sc, 0, 'carry')))
        pa = al * pop(t, V.T(sc) + 0.2)
        d.rounded_rectangle([1160, 280, 1560, 760], radius=18, fill=mix(PAPER, (255, 255, 255), pa), outline=mix(PAPER, LINE, pa), width=4)
        text(d, (1360, 340), 'TEST', POP(54), anchor='mm', alpha=pa)
        for k in range(6): d.line([1210, 420 + k * 50, 1510 - (k % 2) * 60, 420 + k * 50], fill=mix(PAPER, (180, 186, 200), pa), width=6)
        cross(d, 1360, 520, s=4.0, col=mix(PAPER, RED, al), prog=cl((t - V.at(sc, 0, 'not to test')) / 0.5), width=16)
        text(d, (1360, 150), 'not test them', POP(56), fill=MUTE, anchor='mm', alpha=al * pop(t, V.at(sc, 0, 'not to test')))
    if sw > 0:
        heading(d, t, 'Every lesson comes ready to run', start=V.T(sc, 1) - 0.2, y=130)
        # the box
        bx, by = 960, 760
        d.rounded_rectangle([bx - 230, by - 40, bx + 230, by + 130], radius=30, fill=mix(PAPER, (226, 230, 246), sw))
        d.rounded_rectangle([bx - 250, by - 70, bx + 250, by - 20], radius=20, fill=mix(PAPER, (200, 208, 240), sw))
        for k, (frag, name) in enumerate(ITEMS):
            ts = V.at(sc, 1, frag) - 0.15
            p = pop(t, ts, 0.55)
            if p <= 0: continue
            sx, sy = SLOT[k]; cx = lerp(bx, sx, p); cy = lerp(by - 60, sy, p) - 40 * math.sin(p * math.pi)
            item_icon(d, k, cx, cy, min(1, p * 1.5), s=0.6 + 0.4 * p)
            if p > 0.7: chip(d, sx, sy + 95, name, col=INK if k < 5 else (44, 48, 62), alpha=pop(t, ts + 0.35), size=30)
        if t > V.at(sc, 1, "Teacher's Corner") + 0.6:
            text(d, (1640, 640), 'students never see it', HF(34), fill=MUTE, anchor='mm', alpha=pop(t, V.at(sc, 1, "Teacher's Corner") + 0.6))
    L.caption(d, t); return im

def K4(t):
    sc = 'k4'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    pc = popb(t, V.at(sc, 0, 'why') - 0.2)
    if pc > 0:
        s_ = min(pc, 1.05); w, h = 980 * s_, 150 * s_
        d.rounded_rectangle([960 - w / 2, 170 - h / 2 + 40, 960 + w / 2, 170 + h / 2 + 40], radius=34, fill=(255, 255, 255), outline=SIG, width=5)
        text(d, (960, 212), '“Why do you think it chose that?”', POP(int(54 * s_)), fill=SIGDK, anchor='mm', bg=(255, 255, 255))
    teacher(d, 300, 930, t, s=0.85, mouth=talking(t, V.T(sc), V.T(sc) + 1.2) if t < V.T(sc, 1) + 2 else 'smile', look=1.0,
            alpha=pop(t, V.T(sc) - 0.4), arm_up=pop(t, V.at(sc, 0, 'why') - 0.4))
    ans = [('Because of the colour?', 760), ('It saw the smile?', 1110), ('Maybe the data was off?', 1500)]
    kids = [(700, 'kid', SHIRT), (1000, 'boy', None), (1300, 'kid', GIRL2), (1600, 'boy', (156, 170, 232))]
    for k, (x, who, top) in enumerate(kids):
        bust(d, x, 700, 60, t, who=who, mouth='big' if (t > V.at(sc, 0, 'conversation') + k * 0.5 and int(t * 5 + k) % 3 == 0) else 'smile', look=-1.0, alpha=pop(t, V.T(sc) + 0.2 + k * 0.1))
    for k, (s, x) in enumerate(ans):
        ka = pop(t, V.at(sc, 0, 'turn each') + k * 0.6)
        if ka > 0:
            f = POPM(32); w = d.textlength(s, font=f) + 60
            bubble(d, x - w / 2, 420 + (k % 2) * 30, w, 86, alpha=ka, tail=(x - w / 2 + w * 0.3, 420 + (k % 2) * 30 + 130))
            text(d, (x, 463 + (k % 2) * 30), s, f, anchor='mm', alpha=ka, bg=(255, 255, 255))
    if t > V.T(sc, 1):
        chip(d, 1150, 900, 'you lead it, no answer key needed', col=GREEN, alpha=pop(t, V.T(sc, 1) + 0.4), size=36)
    L.caption(d, t); return im

def K5(t):
    sc = 'k5'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    sw = pop(t, V.T(sc, 1) - 0.3, 0.5)
    if sw < 1:
        al = 1 - sw
        heading(d, t, 'Training workshops for teachers', start=V.T(sc) - 0.2, y=150)
        d.rounded_rectangle([560, 640, 1360, 690], radius=14, fill=mix(PAPER, P.WOOD, al))
        model_card(d, 960, 365, w=300, h=230, alpha=al * pop(t, V.T(sc) + 0.3), pulse=cl((t - V.T(sc) - 1.0) / 2.0) * al, label='')
        for k, x in enumerate([640, 860, 1060, 1280]):
            bust(d, x, 560, 52, t, who='teacher' if k % 2 == 0 else 'parent', mouth='smile', look=0.8 if x < 960 else -0.8, alpha=al * pop(t, V.T(sc) + 0.4 + k * 0.12), top=TEACH if k % 2 == 0 else (120, 170, 210))
    if sw > 0:
        heading(d, t, 'A simple chain', start=V.T(sc, 1), y=150)
        nodes = [(420, 'Train the Machine'), (960, 'Teachers'), (1500, 'Children')]
        a0 = pop(t, V.T(sc, 1) + 0.2)
        if a0 > 0:
            d.ellipse([420 - 120, 480 - 120, 420 + 120, 480 + 120], fill=mix(PAPER, (236, 240, 253), a0))
            L.draw_logo(d, 420 - 30 * 2.6 / 2 - 6, 480 - 32 * 2.6, 2.6, prog=1.0, alpha=a0, text_on=False)
            text(d, (420, 660), nodes[0][1], POPM(40), anchor='mm', alpha=a0)
        a1 = pop(t, V.at(sc, 1, 'Train the teachers') + 0.3)
        if a1 > 0:
            L.arrow(d, 560, 480, 800, 480, col=SIG, w=10, prog=cl((t - V.at(sc, 1, 'Train the teachers')) / 0.5))
            bust(d, 960, 430, 70, t, who='teacher', mouth='smile', alpha=a1)
            text(d, (960, 660), nodes[1][1], POPM(40), anchor='mm', alpha=a1)
        a2 = pop(t, V.at(sc, 1, 'The teachers train') + 0.3)
        if a2 > 0:
            L.arrow(d, 1100, 480, 1340, 480, col=SIG, w=10, prog=cl((t - V.at(sc, 1, 'The teachers train')) / 0.5))
            for k, (x, who, top) in enumerate([(1430, 'kid', SHIRT), (1570, 'boy', None)]):
                bust(d, x, 440, 52, t, who=who, mouth='big' if k == 0 else 'smile', alpha=a2, top=top)
            text(d, (1500, 660), nodes[2][1], POPM(40), anchor='mm', alpha=a2)
    L.caption(d, t); return im

def K6(t):
    sc = 'k6'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    L.draw_logo(d, 960 - 400, 170, 2.4, prog=cl(t / 1.8))
    text(d, (960, 420), 'You don’t need every answer.', DM(52), fill=MUTE, anchor='mm', alpha=pop(t, 0.8, 0.7))
    text(d, (960, 500), 'You need good questions.', POP(56), fill=INK, anchor='mm', alpha=pop(t, V.at(sc, 0, 'You need'), 0.7))
    b = pop(t, V.at(sc, 0, 'and we give'), 0.6)
    if b > 0:
        f = POP(52); s_ = lerp(0.85, 1.0, back((t - V.at(sc, 0, 'and we give')) / 0.6)); w = (d.textlength('See what teachers get', font=f) + 140) * s_; h = 120 * s_
        d.rounded_rectangle([960 - w / 2, 670 - h / 2, 960 + w / 2, 670 + h / 2], radius=60, fill=mix(PAPER, SIG, b))
        text(d, (960, 670), 'See what teachers get', POP(int(52 * s_)), fill=(255, 255, 255), anchor='mm', alpha=b, bg=SIG)
        text(d, (960, 800), 'trainthemachine.com/teachers', POPM(42), anchor='mm', alpha=pop(t, V.at(sc, 0, 'and we give') + 0.4, 0.6))
    L.caption(d, t); return im

SCENES = list(zip(V.order, [K1, K2, K3, K4, K5, K6]))
OUTNAME = 'Train-the-Machine-FAQ-Teachers.mp4'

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
        print(V.sheet(SCENES, sh, '/tmp/sheet_kit.png'))
