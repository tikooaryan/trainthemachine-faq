"""Q9 video: Will this make my child even more hooked on screens?"""
import sys, math
sys.path.insert(0, '/home/claude/scripts')
from vparts import *
from vkit import _w

LINES = {
 'h1': ["Will this make my child even more hooked on screens?"],
 'h2': ["No. Apps are built to keep children scrolling.", "Our lessons are built to make them stop, predict, and think."],
 'h3': ["We're parents too, and we share the worry.", "Most of what children do on screens is designed to be endless. One more video. One more swipe."],
 'h4': ["A lesson is the opposite. It has a beginning, and an end.", "It pauses on purpose, with Pause and Reflect moments that ask a question... and then wait."],
 'h5': ["It sends the thinking off the screen too. Take-home readings, and conversations at the dinner table."],
 'h6': ["And it shows children what sits behind the screen.", "A child who understands how a machine learns from what we do... is a little harder to hook."],
 'h7': ["Notice how a session ends. A good one ends with your child arguing with a model... not staring at one."],
 'h8': ["Train the Machine. Learn AI by training it yourself."],
}
V = Video('screens', LINES, '/home/claude/vids/screens')
FEED = [RED, BLU, (255, 204, 30), PUR, GREEN]

def feed(d, box, t, speed=120, alpha=1.0):
    x0, y0, x1, y1 = box; h = 150; off = (t * speed) % (h + 20)
    for k in range(-1, int((y1 - y0) / (h + 20)) + 2):
        y = y0 + k * (h + 20) - off
        top, bot = max(y, y0), min(y + h, y1)
        if bot <= top: continue
        col = FEED[(k + int(t * speed / (h + 20))) % 5]
        d.rounded_rectangle([x0, top, x1, bot], radius=14, fill=mix(PAPER, col, alpha * 0.85))

def H1(t):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    title_card(d, t, 'FAQ · FOR PARENTS', ['“Will this make my child', 'even more hooked on screens?”'], size=78)
    L.caption(d, t); return im

def H2(t):
    sc = 'h2'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    n = popb(t, V.T(sc))
    if n > 0: text(d, (960, 190), 'No.', POP(int(130 * max(.4, min(n, 1.1)))), fill=SIG, anchor='mm')
    a = pop(t, V.at(sc, 0, 'Apps') - 0.3)
    box = phone(d, 520, 560, h=560, alpha=a)
    if a > 0: feed(d, box, t, alpha=a)
    text(d, (520, 890), 'apps: built to keep scrolling', HF(38), fill=MUTE, anchor='mm', alpha=a)
    b = pop(t, V.T(sc, 1) - 0.2)
    if b > 0:
        d.rounded_rectangle([1060, 330, 1700, 800], radius=36, fill=mix(PAPER, CARD, b), outline=mix(PAPER, SIG, b), width=4)
        text(d, (1380, 400), 'a lesson: built to', POPM(40), fill=SIGDK, anchor='mm', alpha=b, bg=CARD)
        for k, (frag, s, col) in enumerate([('stop', 'Stop', RED), ('predict', 'Predict', BLU), ('think', 'Think', GREEN)]):
            ka = pop(t, V.at(sc, 1, frag) - 0.1)
            if ka > 0: chip(d, 1380, 500 + k * 100, s, col=col, alpha=ka, size=46, solid=True, bg=CARD)
    L.caption(d, t); return im

def H3(t):
    sc = 'h3'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    sw = pop(t, V.T(sc, 1) - 0.3, 0.5)
    if sw < 1:
        al = 1 - sw
        bust(d, 800, 470, 96, t, who='parent', mouth='worried', look=0.6, alpha=al * pop(t, V.T(sc) - 0.2))
        bust(d, 1120, 490, 90, t, who='boy', mouth='worried', look=-0.6, alpha=al * pop(t, V.T(sc)), top=(110, 140, 190))
        text(d, (960, 230), 'we share the worry', HF(46), fill=SIGDK, anchor='mm', alpha=al * pop(t, V.at(sc, 0, 'share')))
    if sw > 0:
        bust(d, 560, 470, 96, t, who='kid', mouth='flat', look=1.0, alpha=sw)
        box = phone(d, 760, 640, h=300, alpha=sw)
        feed(d, box, t, speed=220, alpha=sw)
        clock(d, 1600, 260, 70, (t * 3) % 12, alpha=sw)
        for k, (frag, s) in enumerate([('One more video', '+1 video'), ('One more swipe', '+1 swipe')]):
            ka = pop(t, V.at(sc, 1, frag) - 0.1)
            for j in range(3):
                kb = pop(t, V.at(sc, 1, frag) + j * 0.35 - 0.1)
                if kb > 0: chip(d, 1060 + j * 70 + k * 230, 520 - j * 60 - k * 40, s, col=[RED, PUR][k], alpha=kb * ka, size=32, solid=True)
        text(d, (1250, 820), 'designed to be endless', HF(42), fill=MUTE, anchor='mm', alpha=pop(t, V.at(sc, 1, 'endless')))
    L.caption(d, t); return im

def H4(t):
    sc = 'h4'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    heading(d, t, 'A lesson has a shape', start=V.T(sc) - 0.2, y=140)
    a = pop(t, V.T(sc))
    d.rounded_rectangle([260, 640, 1660, 680], radius=20, fill=mix(PAPER, (226, 230, 246), a))
    fb = pop(t, V.at(sc, 0, 'beginning') - 0.2); fe = pop(t, V.at(sc, 0, 'an end') - 0.2)
    if fb > 0: flag(d, 300, 650, col=GREEN, alpha=fb); text(d, (330, 730), 'Beginning', POPM(36), anchor='mm', alpha=fb)
    if fe > 0: flag(d, 1620, 650, col=RED, alpha=fe); text(d, (1620, 730), 'End', POPM(36), anchor='mm', alpha=fe)
    tp = V.at(sc, 1, 'pauses') - 0.2; pa = pop(t, tp)
    if pa > 0:
        d.ellipse([920, 540, 1000, 620], fill=mix(PAPER, (255, 204, 30), pa))
        d.rounded_rectangle([944, 560, 956, 600], radius=4, fill=(255, 255, 255)); d.rounded_rectangle([964, 560, 976, 600], radius=4, fill=(255, 255, 255))
        text(d, (960, 730), 'Pause and Reflect', POPM(36), anchor='mm', alpha=pa)
    tq = V.at(sc, 1, 'ask a question') - 0.2; qa = pop(t, tq)
    if qa > 0:
        bubble(d, 690, 300, 540, 120, alpha=qa, tail=(960, 520))
        text(d, (960, 360), 'What do you predict?', POP(44), fill=SIGDK, anchor='mm', alpha=qa)
    tw = V.at(sc, 1, 'and then wait')
    if t > tw:
        for k in range(3):
            on = int((t - tw) * 3) % 3 >= k
            d.ellipse([1290 + k * 40, 350, 1314 + k * 40, 374], fill=SIG if on else LINE)
        text(d, (1340, 420), 'waits', HF(36), fill=MUTE, anchor='mm', alpha=pop(t, tw))
    # a little walker
    p = pop(t, V.T(sc) + 0.4, 2.6)
    x = lerp(300, 900, p) if t < tp else (900 if t < V.E(sc, 1) - 0.8 else lerp(900, 1560, pop(t, V.E(sc, 1) - 0.8, 0.8)))
    d.ellipse([x - 22, 560, x + 22, 604], fill=mix(PAPER, SKIN_C, a)); d.rounded_rectangle([x - 26, 600, x + 26, 642], radius=12, fill=mix(PAPER, SHIRT, a))
    L.caption(d, t); return im

def H5(t):
    sc = 'h5'; im = Image.new('RGB', (W, H), WALL); d = ImageDraw.Draw(im); V.chrome(d, sc)
    d.rectangle([0, 860, W, H], fill=(232, 226, 214))
    close = pop(t, V.T(sc) + 0.4, 0.6)
    sw = pop(t, V.at(sc, 0, 'Take-home') - 0.4, 0.5)
    if sw < 1:
        P.laptop_side(d, 960, 640, open_=1 - close)
        text(d, (960, 300), 'off the screen', HF(52), fill=SIGDK, anchor='mm', alpha=pop(t, V.T(sc) + 0.8) * (1 - sw), bg=WALL)
    if sw > 0:
        img2 = Image.new('RGB', (W, H), WALL); d2 = ImageDraw.Draw(img2)
        d2.rectangle([0, 860, W, H], fill=(232, 226, 214))
        d2.rounded_rectangle([520, 640, 1400, 680], radius=12, fill=P.WOOD); d2.rectangle([560, 680, 590, 860], fill=P.WOOD_D); d2.rectangle([1330, 680, 1360, 860], fill=P.WOOD_D)
        for x in (700, 1220): d2.ellipse([x - 70, 620, x + 70, 650], fill=(255, 255, 255))
        head(d2, 640, 470, 80, SKIN_P, 'bun', t, mouth=talking(t, V.at(sc, 0, 'conversations'), V.E(sc) + 1), look=1.0, off=1.3, glasses=True)
        d2.rounded_rectangle([550, 550, 730, 660], radius=40, fill=KURTA)
        head(d2, 1280, 500, 70, SKIN_C, 'bob', t, mouth='big' if int(t * 4) % 2 else 'smile', look=-1.0)
        d2.rounded_rectangle([1205, 570, 1355, 660], radius=36, fill=SHIRT)
        ra = pop(t, V.at(sc, 0, 'Take-home'))
        d2.rounded_rectangle([880, 560, 1040, 640], radius=8, fill=mix(WALL, (255, 255, 255), ra))
        for k in range(3): d2.line([900, 580 + k * 18, 1020, 580 + k * 18], fill=mix(WALL, (150, 156, 175), ra), width=4)
        text(d2, (960, 520), 'take-home reading', HF(36), fill=SIGDK, anchor='mm', alpha=ra, bg=WALL)
        ca = pop(t, V.at(sc, 0, 'conversations'))
        if ca > 0:
            bubble(d2, 360, 200, 520, 110, alpha=ca, tail=(600, 360))
            text(d2, (620, 255), 'So how did it learn that?', _w(36, 600), anchor='mm', alpha=ca)
            bubble(d2, 1080, 220, 460, 110, alpha=pop(t, V.at(sc, 0, 'dinner')), tail=(1260, 400))
            text(d2, (1310, 275), 'From the examples!', _w(36, 600), fill=SIGDK, anchor='mm', alpha=pop(t, V.at(sc, 0, 'dinner')))
        im = Image.blend(im, img2, sw); d = ImageDraw.Draw(im)
    L.caption(d, t); return im

def H6(t):
    sc = 'h6'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    a = pop(t, V.T(sc) - 0.2)
    # what sits behind: the model, fed by taps
    peel = pop(t, V.at(sc, 0, 'behind') - 0.3, 0.9)
    model_card(d, 700, 500, w=330, h=260, alpha=a * peel, label='learns from taps', pulse=cl(t - V.at(sc, 0, 'behind')) * 0.6)
    box = phone(d, 700 + 330 * peel, 520, h=520, alpha=a)
    feed(d, box, t, speed=60, alpha=a)
    for k in range(3):
        q = (t * 0.9 + k * 0.33) % 1
        if peel > 0.5:
            hx = lerp(860, 760, q); hy = lerp(420 + k * 60, 500, q)
            d.ellipse([hx - 8, hy - 8, hx + 8, hy + 8], fill=mix(PAPER, SIG, (1 - q) * peel))
    t1 = t - V.T(sc, 1)
    if t1 > -0.3:
        b = pop(t1, -0.3)
        bust(d, 1430, 560, 90, t, who='kid', mouth='big' if t1 > 2.5 else 'smile', look=-1.0, alpha=b)
        hy = lerp(160, 360, pop(t1, 0.4, 1.2)) - 120 * pop(t1, 2.4, 0.6)
        ha = b * (1 - pop(t1, 2.6, 0.6))
        d.line([1430, 120, 1430, hy], fill=mix(PAPER, (120, 126, 140), ha), width=5)
        d.arc([1400, hy - 10, 1460, hy + 50], 0, 180, fill=mix(PAPER, (120, 126, 140), ha), width=8)
        d.line([1400, hy + 20, 1392, hy], fill=mix(PAPER, (120, 126, 140), ha), width=8)
        if t1 > 2.4: chip(d, 1430, 860, 'a little harder to hook', col=GREEN, alpha=pop(t1, 2.6), size=38)
    L.caption(d, t); return im

def H7(t):
    sc = 'h7'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    a = pop(t, V.T(sc) - 0.2)
    x0, y0, x1, y1 = screen(d, 900, 260, 760, 480, alpha=a)
    L.face(d, x0 + 160, y0 + 200, 90, BLU, True, alpha=a, bg=CARD)
    text(d, (x0 + 470, y0 + 160), 'Model:', POPM(40), fill=MUTE, anchor='mm', alpha=a, bg=CARD)
    text(d, (x0 + 470, y0 + 230), '“Sad”', POP(64), fill=RED, anchor='mm', alpha=a, bg=CARD)
    ta = V.at(sc, 0, 'arguing') - 0.3
    bust(d, 520, 560, 100, t, who='kid', mouth=talking(t, ta, ta + 2.5) if t > ta else 'o', look=1.0, alpha=a)
    q = pop(t, ta)
    if q > 0:
        bubble(d, 140, 160, 720, 140, alpha=q, tail=(520, 420))
        text(d, (500, 205), 'No! Look at the smile!', HFB(46), fill=SIGDK, anchor='mm', alpha=q)
        text(d, (500, 258), 'It’s happy!', HFB(46), fill=SIGDK, anchor='mm', alpha=pop(t, ta + 0.8))
    text(d, (960, 860), 'arguing with a model, not staring at one', HF(42), fill=MUTE, anchor='mm', alpha=pop(t, V.at(sc, 0, 'not staring')))
    L.caption(d, t); return im

def H8(t):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    end_card(d, t, 'Stop. Predict. Think.', 'Try the free AI Playground', sub='No sign-up  ·  trainthemachine.com', bstart=1.6)
    L.caption(d, t); return im

SCENES = list(zip(V.order, [H1, H2, H3, H4, H5, H6, H7, H8]))
OUTNAME = 'Train-the-Machine-FAQ-Screens.mp4'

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
        print(V.sheet(SCENES, sh, '/tmp/sheet_screens.png'))
