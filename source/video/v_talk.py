"""Q2 video: How should I talk to my child about AI?"""
import sys, math
sys.path.insert(0, '/home/claude/scripts')
from vkit import *
from vkit import _w

LINES = {
 't1': ["How should I talk to my child about AI?"],
 't2': ["Not with a lecture.", "With a question you explore together."],
 't3': ["AI is already shaping the world our children are growing into.", "Meet it with rules or worry, and children quietly stop listening to both."],
 't4': ["So sit beside them, not across from them.", "And when the AI answers, ask: how do you think it knew that?"],
 't5': ["Let your child be the teacher sometimes.", "And agree together: AI can check the first draft. The first draft is theirs."],
 't6': ["Talk about the future without fear.", "The children who do well will ask AI good questions... and know when to question the answer."],
 't7': ["Train the Machine. Try the free AI Playground, together."],
}
V = Video('talk', LINES, '/home/claude/vids/talk')

def sofa(d, x0=520, x1=1400, y=560):
    d.rounded_rectangle([x0, y, x1, y + 300], radius=60, fill=(150, 160, 200))
    d.rounded_rectangle([x0 - 40, y + 120, x1 + 40, y + 320], radius=50, fill=(170, 180, 220))

def seated_parent(d, x, t, mouth='smile', look=1.0):
    d.rounded_rectangle([x - 100, 520, x + 100, 780], radius=50, fill=KURTA)
    head(d, x, 450, 82, SKIN_P, 'bun', t, mouth=mouth, look=look, off=1.3, glasses=True)

def seated_child(d, x, t, mouth='smile', look=-1.0):
    d.rounded_rectangle([x - 75, 600, x + 75, 780], radius=40, fill=SHIRT)
    head(d, x, 540, 70, SKIN_C, 'bob', t, mouth=mouth, look=look)

def talking(t, a, b): return 'big' if (a < t < b and int(t * 6) % 2 == 0) else 'smile'

def T1(t):
    sc = 't1'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    L.draw_logo(d, 960 - 330, 110, 1.6, prog=cl(t / 1.6))
    a = ease((t - 0.6) / 0.8)
    text(d, (960, 330), 'FAQ · FOR PARENTS', POPM(32), fill=SIGDK, anchor='mm', alpha=a)
    y = lerp(540, 490, ease((t - 0.6) / 1.0))
    text(d, (960, y), '“How should I talk to', POP(84), anchor='mm', alpha=a)
    text(d, (960, y + 115), 'my child about AI?”', POP(84), fill=SIG, anchor='mm', alpha=ease((t - 1.4) / 0.8))
    L.caption(d, t); return im

def T2(t):
    sc = 't2'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    # left card: a lecture
    a = ease((t - V.T(sc) + 0.2) / 0.5)
    x0 = 150; d.rounded_rectangle([x0, 170, x0 + 760, 860], radius=40, fill=mix(PAPER, CARD, a), outline=mix(PAPER, LINE, a), width=3)
    text(d, (x0 + 380, 230), 'A lecture', POP(54), anchor='mm', alpha=a, bg=CARD)
    if a > 0:
        parent_standing(d, x0 + 230, 820, t, mouth=talking(t, V.T(sc), V.T(sc) + 1.6), look=1.0, s=0.78, mug=False, alpha=a, arm_up=0.6)
        sh = ease((t - V.T(sc) - 0.3) / 0.6)
        for k, s in enumerate(['Rules!', 'Don’t!', 'Be careful!']):
            ka = ease((t - V.T(sc) - 0.2 - k * 0.35) / 0.4)
            if ka > 0:
                bx, by = x0 + 380, 300 + k * 120
                bubble(d, bx, by, 330, 90, alpha=ka, fill=(255, 255, 255))
                text(d, (bx + 165, by + 45), s, POPM(40), anchor='mm', alpha=ka, bg=(255, 255, 255))
        L.stamp(d, x0 + 560, 720, 'not this', RED, cl((t - V.T(sc, 1) + 0.2) / 0.45), size=70)
    # right card: a question explored together
    b = ease((t - V.T(sc, 1) + 0.1) / 0.6)
    x1 = 1010
    d.rounded_rectangle([x1, 170, x1 + 760, 860], radius=40, fill=mix(PAPER, CARD, b), outline=mix(PAPER, SIG, b), width=4)
    text(d, (x1 + 380, 230), 'A question', POP(54), fill=SIG, anchor='mm', alpha=b, bg=CARD)
    if b > 0:
        head(d, x1 + 250, 600, 88, SKIN_P, 'bun', t, mouth='smile', look=1.0, off=1.3, glasses=True, alpha=b)
        head(d, x1 + 520, 630, 74, SKIN_C, 'bob', t, mouth='o' if t > V.T(sc, 1) + 1.6 else 'smile', look=-1.0, alpha=b)
        q = ease((t - V.T(sc, 1) - 0.5) / 0.5)
        if q > 0:
            r = 70 * L.back(q); cx, cy = x1 + 385, 400
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=mix(CARD, SIG, q))
            text(d, (cx, cy + 4), '?', _w(int(96 * max(q, .3)), 700), fill=(255, 255, 255), anchor='mm', alpha=q, bg=SIG)
        text(d, (x1 + 380, 790), 'explored together', HF(42), fill=SIGDK, anchor='mm', alpha=ease((t - V.T(sc, 1) - 1.2) / 0.5), bg=CARD)
    L.caption(d, t); return im

def T3(t):
    sc = 't3'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    # a world with AI spreading over it
    a = ease((t - V.T(sc) + 0.2) / 0.6); cx, cy, R = 560, 520, 260
    if a > 0:
        d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=mix(PAPER, (222, 236, 252), a), outline=mix(PAPER, (180, 200, 235), a), width=4)
        for k in range(3):
            yy = cy - 150 + k * 150; ww = math.sqrt(max(0, R * R - (yy - cy) ** 2))
            d.line([cx - ww, yy, cx + ww, yy], fill=mix(PAPER, (196, 214, 244), a), width=3)
        d.ellipse([cx - 120, cy - R, cx + 120, cy + R], outline=mix(PAPER, (196, 214, 244), a), width=3)
        pts = [(cx - 150, cy - 120), (cx + 40, cy - 170), (cx + 170, cy - 40), (cx - 60, cy + 30), (cx + 90, cy + 160), (cx - 170, cy + 140)]
        sp = cl((t - V.T(sc) - 0.4) / 2.4) * len(pts)
        for k in range(len(pts) - 1):
            if sp > k + 1: d.line([pts[k], pts[k + 1]], fill=SIG, width=5)
        for k, (px, py) in enumerate(pts):
            if sp > k:
                r = 16 * L.back(cl(sp - k)); col = L.DOTS[k % 5]
                d.ellipse([px - r, py - r, px + r, py + r], fill=col)
        text(d, (cx, cy + R + 70), 'the world they’re growing into', HF(40), fill=MUTE, anchor='mm', alpha=ease((t - V.T(sc) - 1.5) / 0.6))
    # rules and worry, tuned out
    t1 = t - V.T(sc, 1)
    ca = ease((t1 + 0.4) / 0.6)
    if ca > 0:
        kx = 1450
        head(d, kx, 560, 100, SKIN_C, 'bob', t, mouth='flat' if t1 > 2.4 else 'smile', look=1.0 if t1 < 2.4 else -0.6, alpha=ca)
        d.rounded_rectangle([kx - 100, 680, kx + 100, 880], radius=46, fill=mix(PAPER, SHIRT, ca))
        for k, (s, col) in enumerate([('Rules!', INK), ('Worry…', INK)]):
            ka = ease((t1 - k * 0.6) / 0.45); fade_ = 1 - 0.75 * ease((t1 - 2.4) / 0.9)
            if ka > 0:
                bx, by = 1010 + k * 40, 250 + k * 150
                al = ka * fade_
                bubble(d, bx, by, 300, 96, alpha=al, tail=(kx - 120, 500))
                text(d, (bx + 150, by + 48), s, POPM(42), anchor='mm', alpha=al, bg=(255, 255, 255))
        if t1 > 2.6:
            text(d, (kx, 950 - 60), 'quietly stops listening', HF(38), fill=MUTE, anchor='mm', alpha=ease((t1 - 2.6) / 0.5))
    L.caption(d, t); return im

def T4(t):
    sc = 't4'; im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im); V.chrome(d, sc)
    d.rectangle([0, 860, W, H], fill=(232, 226, 214))
    m = ease((t - V.T(sc) - 1.4) / 0.5)
    # across a table -> beside on the sofa
    if m < 0.5:
        al = 1 - 2 * m
        d.rounded_rectangle([760, 620, 1160, 660], radius=10, fill=mix(WALL, P.WOOD, al))
        head(d, 600, 470, 82, SKIN_P, 'bun', t, mouth='flat', look=1.0, off=1.3, glasses=True, alpha=al)
        d.rounded_rectangle([500, 550, 700, 800], radius=50, fill=mix(WALL, KURTA, al))
        head(d, 1320, 520, 70, SKIN_C, 'bob', t, mouth='flat', look=-1.0, alpha=al)
        d.rounded_rectangle([1245, 600, 1395, 800], radius=40, fill=mix(WALL, SHIRT, al))
        text(d, (960, 560), 'across', HF(44), fill=MUTE, anchor='mm', alpha=al * ease((t - V.T(sc)) / 0.4), bg=WALL)
    if m > 0.5:
        img2 = Image.new('RGB', (W, H), WALL); d2 = ImageDraw.Draw(img2)
        d2.rectangle([0, 860, W, H], fill=(232, 226, 214))
        sofa(d2)
        t1 = t - V.T(sc, 1)
        seated_parent(d2, 800, t, mouth=talking(t, V.T(sc, 1), V.T(sc, 1) + 2.6), look=1.0)
        seated_child(d2, 1110, t, mouth='o' if t1 > 3.2 else 'smile', look=-1.0)
        d2.rounded_rectangle([870, 700, 1050, 712], radius=4, fill=(60, 66, 82)); d2.rounded_rectangle([880, 600, 1040, 702], radius=8, fill=(44, 48, 62)); d2.rounded_rectangle([892, 612, 1028, 694], radius=5, fill=(214, 226, 250))
        text(d2, (960, 150), 'beside', HF(48), fill=SIGDK, anchor='mm', bg=WALL)
        ba = ease((t1 + 0.1) / 0.5)
        if ba > 0:
            bubble(d2, 430, 200, 860, 130, alpha=ba, tail=(760, 340))
            text(d2, (860, 265), 'How do you think it knew that?', _w(44, 600), anchor='mm', alpha=ba)
        if t1 > 3.2:
            ta = ease((t1 - 3.2) / 0.5)
            bubble(d2, 1250, 320, 300, 120, alpha=ta, tail=(1150, 450), thought=True)
            text(d2, (1400, 380), 'Hmm…', HFB(52), fill=SIGDK, anchor='mm', alpha=ta)
        im = Image.blend(im, img2, 2 * m - 1); d = ImageDraw.Draw(im)
    L.caption(d, t); return im

def T5(t):
    sc = 't5'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    t0 = t - V.T(sc); t1 = t - V.T(sc, 1)
    sw = ease((t1 + 0.2) / 0.6)
    if sw < 1:
        al = 1 - sw
        # child teaches at a board
        d.rounded_rectangle([760, 220, 1500, 700], radius=24, fill=mix(PAPER, (240, 244, 252), al), outline=mix(PAPER, LINE, al), width=4)
        for k in range(4):
            fa = ease((t0 - 0.4 - k * 0.15) / 0.4) * al
            if fa > 0: L.face(d, 860 + (k % 2) * 110, 330 + (k // 2) * 120, 42, YEL if k < 2 else BLU, k < 2, alpha=fa, bg=(240, 244, 252))
        if t0 > 0.9 and al > 0.05:
            L.arrow(d, 1010, 390, 1130, 390, col=mix(PAPER, INK, al), prog=ease((t0 - 0.9) / 0.4))
            text(d, (1300, 380), 'it learned', HF(40), fill=SIGDK, anchor='mm', alpha=al * ease((t0 - 1.2) / 0.4), bg=(240, 244, 252))
            text(d, (1300, 430), 'colour, not smiles!', HF(40), fill=SIGDK, anchor='mm', alpha=al * ease((t0 - 1.5) / 0.4), bg=(240, 244, 252))
        head(d, 600, 470, 90, SKIN_C, 'bob', t, mouth=talking(t, V.T(sc), V.T(sc) + 2.2), look=1.0, alpha=al)
        d.rounded_rectangle([515, 570, 685, 800], radius=44, fill=mix(PAPER, SHIRT, al))
        d.line([660, 620, 770, 430], fill=mix(PAPER, SHIRT, al), width=30)
        head(d, 1680, 520, 76, SKIN_P, 'bun', t, mouth='smile', look=-1.0, off=1.3, glasses=True, alpha=al)
        d.rounded_rectangle([1590, 600, 1770, 820], radius=46, fill=mix(PAPER, KURTA, al))
        text(d, (1680, 870), 'listening', HF(36), fill=MUTE, anchor='mm', alpha=al * ease((t0 - 1.0) / 0.5))
        text(d, (330, 260), 'the teacher', HF(44), fill=SIGDK, anchor='mm', alpha=al * ease((t0 - 0.3) / 0.5))
    if sw > 0:
        # first draft: theirs; AI checks
        px, py = 520, 200
        d.rounded_rectangle([px, py, px + 560, py + 640], radius=20, fill=mix(PAPER, (255, 255, 255), sw), outline=mix(PAPER, LINE, sw), width=4)
        text(d, (px + 50, py + 70), 'My first draft', POP(46), anchor='lm', alpha=sw)
        nl = int(cl((t1 - 0.4) / 1.6) * 8)
        for k in range(nl): d.line([px + 50, py + 150 + k * 52, px + 510 - (k % 3) * 70, py + 150 + k * 52], fill=(150, 156, 175), width=6)
        text(d, (px + 280, py + 600), '— written by me', HF(36), fill=MUTE, anchor='mm', alpha=ease((t1 - 1.6) / 0.5))
        ca = ease((t1 - 2.6) / 0.6)
        if ca > 0:
            bx = 1220; d.rounded_rectangle([bx, 360, bx + 440, 600], radius=30, fill=mix(PAPER, CARD, ca), outline=mix(PAPER, SIG, ca), width=4)
            d.ellipse([bx + 40, 400, bx + 100, 460], fill=mix(CARD, SIG, ca)); text(d, (bx + 70, 430), 'AI', _w(26, 700), fill=(255, 255, 255), anchor='mm', bg=SIG)
            text(d, (bx + 130, 430), 'checks it', POPM(40), anchor='lm', alpha=ca, bg=CARD)
            ck = cl((t1 - 3.0) / 0.4)
            if ck > 0:
                d.line([bx + 50, 532, bx + 66, 548, bx + 96, 512], fill=GREEN, width=8, joint='curve')
                text(d, (bx + 120, 530), 'spelling, facts', POPM(38), fill=GREEN, anchor='lm', alpha=ck, bg=CARD)
            L.arrow(d, bx - 10, 480, px + 580, 480, col=mix(PAPER, SIG, ca), w=6, prog=ease((t1 - 2.8) / 0.4))
    L.caption(d, t); return im

def T6(t):
    sc = 't6'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    a = ease((t - V.T(sc) + 0.3) / 0.7)
    # sunrise horizon and a path
    sr = 160 * ease((t - V.T(sc)) / 2.0)
    d.pieslice([960 - sr, 520 - sr, 960 + sr, 520 + sr], 180, 360, fill=mix(PAPER, (255, 214, 10), a))
    d.rectangle([0, 520, W, 900], fill=mix(PAPER, (236, 242, 236), a))
    d.polygon([(800, 900), (1120, 900), (980, 520), (940, 520)], fill=mix(PAPER, (214, 222, 214), a))
    p = ease((t - V.T(sc) - 0.3) / 6.5)
    cy = lerp(820, 600, p); cs = lerp(1.0, 0.55, p); cx = 960
    head(d, cx, cy - 120 * cs, 60 * cs, SKIN_C, 'bob', t, mouth='smile', look=0.0, alpha=a)
    d.rounded_rectangle([cx - 50 * cs, cy - 70 * cs, cx + 50 * cs, cy + 40 * cs], radius=int(26 * cs), fill=mix(PAPER, SHIRT, a))
    t1 = t - V.T(sc, 1)
    spots = [(420, 330), (700, 240), (1250, 250), (1520, 340), (560, 460), (1380, 470)]
    for k, (x, y) in enumerate(spots):
        q = ease((t1 - k * 0.45) / 0.45)
        if q > 0:
            r = 46 * L.back(q); col = L.DOTS[k % 5] if k % 5 != 2 else (230, 190, 0)
            d.ellipse([x - r, y - r, x + r, y + r], fill=col)
            text(d, (x, y + 3), '?', _w(int(56 * max(q, .3)), 700), fill=(255, 255, 255), anchor='mm', alpha=q, bg=col)
    if t1 > 4.2:
        text(d, (960, 150), 'Good questions. And questioning the answer.', POP(50), anchor='mm', alpha=ease((t1 - 4.2) / 0.6))
    else:
        text(d, (960, 150), 'The future, without fear', POP(54), anchor='mm', alpha=a)
    L.caption(d, t); return im

def T7(t):
    sc = 't7'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    L.draw_logo(d, 960 - 400, 200, 2.4, prog=cl(t / 1.8))
    text(d, (960, 470), 'Ask one question tonight.', DM(52), fill=MUTE, anchor='mm', alpha=ease((t - 1.0) / 0.8))
    b = ease((t - 2.2) / 0.6)
    if b > 0:
        s_ = lerp(0.85, 1.0, back((t - 2.2) / 0.6)); w, h = 1000 * s_, 120 * s_
        d.rounded_rectangle([960 - w / 2, 650 - h / 2, 960 + w / 2, 650 + h / 2], radius=60, fill=mix(PAPER, SIG, b))
        text(d, (960, 650), 'Try the AI Playground together', POP(int(52 * s_)), fill=(255, 255, 255), anchor='mm', alpha=b, bg=SIG)
    text(d, (960, 780), 'No sign-up  ·  trainthemachine.com', POPM(42), fill=INK, anchor='mm', alpha=ease((t - 2.6) / 0.6))
    L.caption(d, t); return im

SCENES = list(zip(V.order, [T1, T2, T3, T4, T5, T6, T7]))

if __name__ == '__main__':
    V.voice()
    m = sys.argv[1]
    if m == 'info': print(V.durs, round(sum(V.durs.values()), 1))
    elif m == 'at': print(V.still(SCENES, sys.argv[2], float(sys.argv[3])))
    elif m == 'render': V.render(SCENES, sys.argv[2:] or None)
    elif m == 'finish': print(V.finish('Train-the-Machine-FAQ-Talk.mp4'))
