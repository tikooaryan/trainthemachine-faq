"""Q7 video: Will my child actually understand how tools like ChatGPT work?"""
import sys, math
sys.path.insert(0, '/home/claude/scripts')
from vparts import *
from vkit import _w

LINES = {
 'g1': ["Will my child actually understand how tools like ChatGPT work?"],
 'g2': ["Yes. Students learn the same ideas that power ChatGPT... by building small versions themselves.", "Not by memorising definitions."],
 'g3': ["A child can read that a language model predicts the next word, nod... and forget it by lunchtime.", "We'd rather they feel it."],
 'g4': ["So the course moves the way intelligence does. From numbers, to images, to sound."],
 'g5': ["Students teach a model to recognise their handwriting, then their voice.",
        "And they meet the ideas underneath every chatbot. Learning from examples, finding patterns, making a prediction... and being confidently wrong."],
 'g6': ["The next time they open ChatGPT, it isn't magic any more.", "It's a machine they've met before, in a smaller form."],
 'g7': ["Ask your child: when ChatGPT answers you, is it looking the answer up... or predicting it?"],
 'g8': ["Train the Machine. Explore the courses."],
}
V = Video('chatgpt', LINES, '/home/claude/vids/chatgpt')

def G1(t):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    title_card(d, t, 'FAQ · FOR PARENTS', ['“Will my child actually understand', 'how tools like ChatGPT work?”'], size=72)
    L.caption(d, t); return im

def G2(t):
    sc = 'g2'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    y = popb(t, V.T(sc))
    if y > 0: text(d, (520, 230), 'Yes.', POP(int(150 * max(.4, min(y, 1.1)))), fill=SIG, anchor='mm')
    tb = V.at(sc, 0, 'by building')
    cols = [BLU, GREEN, (255, 204, 30), RED, PUR]
    for k in range(5):
        p = pop(t, tb - 0.4 + k * 0.28, 0.4)
        if p <= 0: continue
        bx = 520 + [-90, 90, 0, -90, 90][k]; by = 820 - [0, 0, 110, 220, 220][k] - 200 * (1 - p)
        d.rounded_rectangle([bx - 84, by - 100, bx + 84, by], radius=18, fill=mix(PAPER, cols[k], p))
        for j in (-40, 40): d.ellipse([bx + j - 20, by - 118, bx + j + 20, by - 92], fill=mix(PAPER, cols[k], p))
    if t > tb + 1.4: chip(d, 520, 900, 'a small version, built by them', col=SIGDK, alpha=pop(t, tb + 1.4), size=36)
    c = pop(t, V.T(sc, 1) - 0.3)
    if c > 0:
        d.rounded_rectangle([1080, 300, 1720, 760], radius=24, fill=mix(PAPER, (255, 255, 255), c), outline=mix(PAPER, LINE, c), width=4)
        text(d, (1400, 370), 'DEFINITION', POPM(36), fill=MUTE, anchor='mm', alpha=c)
        for k in range(6): d.line([1140, 450 + k * 50, 1660 - (k % 3) * 80, 450 + k * 50], fill=mix(PAPER, (180, 186, 200), c), width=8)
        cross(d, 1400, 560, s=5.0, col=RED, prog=cl((t - V.T(sc, 1) - 0.3) / 0.5), width=16)
        text(d, (1400, 820), 'memorising', HF(40), fill=MUTE, anchor='mm', alpha=c)
    L.caption(d, t); return im

def G3(t):
    sc = 'g3'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    sw = pop(t, V.T(sc, 1) - 0.3, 0.5)
    if sw < 1:
        al = 1 - sw
        fade_ = 1 - pop(t, V.at(sc, 0, 'forget'), 1.2)
        d.rounded_rectangle([300, 240, 1100, 720], radius=24, fill=mix(PAPER, (255, 255, 255), al), outline=mix(PAPER, LINE, al), width=4)
        text(d, (700, 330), 'Chapter 4', POPM(36), fill=MUTE, anchor='mm', alpha=al)
        text(d, (700, 470), 'A language model', POP(52), anchor='mm', alpha=al * max(0.15, fade_))
        text(d, (700, 540), 'predicts the next word.', POP(52), anchor='mm', alpha=al * max(0.15, fade_))
        nod = 'smile' if int(t * 3) % 2 else 'flat'
        bust(d, 1380, 470, 90, t, who='kid', mouth=nod if t < V.at(sc, 0, 'forget') else 'o', look=-1.0, alpha=al)
        hrs = lerp(9.0, 13.0, pop(t, V.at(sc, 0, 'nod'), 1.6))
        clock(d, 1650, 280, 70, hrs, alpha=al * pop(t, V.at(sc, 0, 'nod') - 0.3))
        if t > V.at(sc, 0, 'lunchtime'):
            ba = al * pop(t, V.at(sc, 0, 'lunchtime'))
            bubble(d, 1170, 740, 420, 96, alpha=ba, tail=(1330, 700), thought=True)
            text(d, (1380, 788), '…what was it?', HFB(40), fill=MUTE, anchor='mm', alpha=ba)
    if sw > 0:
        heading(d, t, 'Feel it instead', start=V.T(sc, 1) - 0.1, y=150, col=SIG)
        text(d, (960, 260), 'The cat sat on the ___', POP(56), anchor='mm', alpha=sw)
        towers(d, 640, 760, [('mat', .62), ('sofa', .21), ('floor', .12), ('moon', .05)], prog=pop(t, V.T(sc, 1) + 0.2, 0.9), w=120, gap=50, hmax=380, alpha=sw)
        bust(d, 1600, 560, 70, t, who='kid', mouth='big', look=-1.0, alpha=pop(t, V.T(sc, 1) + 0.4))
    L.caption(d, t); return im

def G4(t):
    sc = 'g4'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    heading(d, t, 'The way intelligence grows', start=V.T(sc) - 0.2, y=150)
    xs = [420, 960, 1500]
    for k, frag in enumerate(['numbers', 'images', 'sound']):
        ts = V.at(sc, 0, frag) - 0.15; a = pop(t, ts); s = 0.8 + 0.2 * min(1, popb(t, ts))
        if k > 0 and a > 0: L.arrow(d, xs[k - 1] + 190, 520, xs[k] - 190, 520, col=SIG, w=10, prog=cl((t - ts + 0.2) / 0.5))
        if a <= 0: continue
        x = xs[k]; w = 300 * s
        d.rounded_rectangle([x - w / 2, 520 - w / 2, x + w / 2, 520 + w / 2], radius=40, fill=mix(PAPER, CARD, a), outline=mix(PAPER, SIG, a), width=4)
        if k == 0: text(d, (x, 520), '1 2 3', POP(int(76 * s)), fill=BLU, anchor='mm', alpha=a, bg=CARD)
        elif k == 1:
            d.rectangle([x - 90 * s, 450 * 1, x + 90 * s, 590], fill=mix(CARD, (200, 226, 250), a))
            d.polygon([(x - 90 * s, 590), (x - 20 * s, 500), (x + 30 * s, 560), (x + 60 * s, 530), (x + 90 * s, 590)], fill=mix(CARD, GREEN, a))
            d.ellipse([x + 30 * s, 465, x + 70 * s, 505], fill=mix(CARD, (255, 204, 30), a))
        else:
            for j in range(9):
                hh = [30, 70, 120, 90, 150, 80, 110, 50, 30][j] * s
                d.rounded_rectangle([x - 110 * s + j * 26 * s, 520 - hh / 2, x - 96 * s + j * 26 * s, 520 + hh / 2], radius=6, fill=mix(CARD, PUR, a))
        text(d, (x, 740), ['Numbers', 'Images', 'Sound'][k], POPM(44), anchor='mm', alpha=a)
    L.caption(d, t); return im

def G5(t):
    sc = 'g5'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    sw = pop(t, V.T(sc, 1) - 0.3, 0.5)
    if sw < 1:
        al = 1 - sw
        th = V.at(sc, 0, 'handwriting') - 0.4
        x0, y0, x1, y1 = screen(d, 260, 230, 620, 480, alpha=al, frame=(60, 66, 82), inner=(255, 255, 255))
        pts = [(420, 330), (640, 330), (520, 600)]
        q = cl((t - th) / 1.2)
        if q > 0:
            if q < 0.5: d.line([pts[0], (lerp(pts[0][0], pts[1][0], q * 2), pts[0][1])], fill=mix(PAPER, INK, al), width=18)
            else: d.line([pts[0], pts[1], (lerp(pts[1][0], pts[2][0], (q - .5) * 2), lerp(pts[1][1], pts[2][1], (q - .5) * 2))], fill=mix(PAPER, INK, al), width=18, joint='curve')
        if q >= 1:
            text(d, (570, 780), 'Model: “7”', POP(48), anchor='mm', alpha=al * pop(t, th + 1.3)); check(d, 760, 780, s=1.1, prog=cl((t - th - 1.5) / 0.4) * al)
        tv = V.at(sc, 0, 'voice') - 0.3
        va = al * pop(t, tv)
        if va > 0:
            d.rounded_rectangle([1240, 300, 1340, 470], radius=50, fill=mix(PAPER, NAVY, va)); d.arc([1210, 380, 1370, 520], 0, 180, fill=mix(PAPER, NAVY, va), width=10); d.line([1290, 520, 1290, 580], fill=mix(PAPER, NAVY, va), width=10)
            for j in range(8):
                hh = (30 + 60 * abs(math.sin(t * 7 + j))) * va
                d.rounded_rectangle([1420 + j * 34, 400 - hh / 2, 1440 + j * 34, 400 + hh / 2], radius=8, fill=mix(PAPER, PUR, va))
            text(d, (1500, 780), 'Model: “hello”', POP(48), anchor='mm', alpha=va * pop(t, tv + 0.9)); check(d, 1720, 780, s=1.1, prog=cl((t - tv - 1.1) / 0.4) * al)
    if sw > 0:
        heading(d, t, 'The ideas underneath every chatbot', start=V.T(sc, 1) - 0.1, y=170)
        ids = [('Learning from examples', 'Learning from examples', SIGDK), ('finding patterns', 'Finding patterns', SIGDK), ('making a prediction', 'Making a prediction', SIGDK), ('confidently wrong', 'Being confidently wrong', RED)]
        for k, (frag, s, col) in enumerate(ids):
            ka = pop(t, V.at(sc, 1, frag) - 0.15)
            if ka > 0: chip(d, 960, 330 + k * 140, s, col=col, alpha=ka, size=48, solid=(k == 3))
    L.caption(d, t); return im

def G6(t):
    sc = 'g6'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    a = pop(t, V.T(sc) - 0.2)
    x0, y0, x1, y1 = screen(d, 300, 200, 820, 560, alpha=a)
    d.ellipse([x0 + 30, y0 + 26, x0 + 74, y0 + 70], fill=mix(CARD, SIG, a)); text(d, (x0 + 52, y0 + 48), 'AI', _w(22, 700), fill=(255, 255, 255), anchor='mm', bg=SIG)
    text(d, (x0 + 92, y0 + 48), 'Chatbot', POPM(32), anchor='lm', alpha=a, bg=CARD)
    mg = 1 - pop(t, V.at(sc, 0, "isn't magic"), 0.8)
    gear0 = pop(t, V.at(sc, 0, "isn't magic") + 0.4)
    for k in range(4): d.rounded_rectangle([x0 + 40, y0 + 120 + k * 80, x1 - 60 - (k % 2) * 160, y0 + 170 + k * 80], radius=18, fill=mix(CARD, (230, 234, 246), a * (1 - gear0)))
    for k, (sx, sy, r) in enumerate([(320, 210, 40), (1100, 240, 34), (1150, 700, 46), (280, 720, 30), (720, 170, 28)]):
        sparkle(d, sx, sy, r * (0.8 + 0.2 * math.sin(t * 4 + k)), alpha=a * mg)
    if mg > 0.3: text(d, (710, 860), 'magic?', HF(44), fill=(220, 160, 0), anchor='mm', alpha=a * mg)
    gear = pop(t, V.at(sc, 0, "isn't magic") + 0.4)
    if gear > 0:
        towers(d, x0 + 160, y1 - 60, [('it', .5), ('is', .3), ('a', .2)], prog=gear, w=80, gap=40, hmax=200, alpha=gear, bg=CARD)
        text(d, (x1 - 150, y0 + 200), 'predicting', HF(40), fill=SIGDK, anchor='mm', alpha=gear, bg=CARD)
    b = pop(t, V.T(sc, 1) - 0.1)
    if b > 0:
        model_card(d, 1460, 430, w=340, h=230, alpha=b, label='the one they built')
        text(d, (1460, 300), 'met before', HF(40), fill=SIGDK, anchor='mm', alpha=b)
        L.arrow(d, 1310, 430, 1150, 430, col=mix(PAPER, SIG, b), w=8, prog=cl((t - V.T(sc, 1) - 0.4) / 0.5))
        bust(d, 1600, 700, 66, t, who='kid', mouth='big', look=-1.0, alpha=pop(t, V.T(sc, 1) + 0.5))
    L.caption(d, t); return im

def G7(t):
    sc = 'g7'; im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im); V.chrome(d, sc)
    d.rectangle([0, 860, W, H], fill=(232, 226, 214))
    sofa(d)
    tq = V.T(sc)
    seated_parent(d, 800, t, mouth=talking(t, tq, tq + 3.5), look=1.0)
    thinking = t > V.E(sc) - 0.6
    seated_child(d, 1110, t, mouth='o' if thinking else 'smile', look=-1.0)
    ba = pop(t, tq - 0.1)
    if ba > 0:
        bubble(d, 300, 170, 1000, 150, alpha=ba, tail=(760, 330))
        text(d, (800, 220), 'When ChatGPT answers you, is it', _w(40, 600), anchor='mm', alpha=ba)
        text(d, (800, 272), 'looking it up, or predicting it?', _w(40, 600), fill=SIGDK, anchor='mm', alpha=ba)
    if t > V.at(sc, 0, 'predicting') + 0.3:
        ta = pop(t, V.at(sc, 0, 'predicting') + 0.3)
        bubble(d, 1250, 330, 380, 120, alpha=ta, tail=(1150, 460), thought=True)
        text(d, (1440, 390), 'Predicting!', HFB(48), fill=SIGDK, anchor='mm', alpha=ta)
    L.caption(d, t); return im

def G8(t):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    end_card(d, t, 'Not magic. A machine they’ve met.', 'Explore the courses', sub='trainthemachine.com/courses', bstart=1.6)
    L.caption(d, t); return im

SCENES = list(zip(V.order, [G1, G2, G3, G4, G5, G6, G7, G8]))
OUTNAME = 'Train-the-Machine-FAQ-ChatGPT.mp4'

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
        print(V.sheet(SCENES, sh, '/tmp/sheet_chatgpt.png'))
