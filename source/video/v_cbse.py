"""Q6 video: How does it fit CBSE, ICSE and the new CBSE AI curriculum?"""
import sys, math
sys.path.insert(0, '/home/claude/scripts')
from vparts import *
from vkit import _w

LINES = {
 'b1': [("How does it fit C B S E, I C S E, and the new C B S E AI curriculum?", "How does it fit CBSE, ICSE, and the new CBSE AI curriculum?")],
 'b2': [("Courses are built for C B S E, I C S E, and N E P twenty twenty... and organised by board and grade.",
         "Courses are built for CBSE, ICSE and NEP 2020, and organised by board and grade."),
        "So AI literacy sits inside the school year, not beside it."],
 'b3': [("Schools can choose courses for C B S E Grades 6 and 7... and I C S E Grades 6, 7 and 8.",
         "Schools can choose courses for CBSE Grades 6 and 7, and ICSE Grades 6, 7 and 8."),
        "With a beginner course for anyone aged eleven and up."],
 'b4': [("From the twenty twenty-six, twenty-seven session, C B S E has introduced Computational Thinking and AI, for Classes 3 to 8.",
         "From the 2026–27 session, CBSE has introduced Computational Thinking and AI for Classes 3 to 8."),
        ("With about a hundred hours suggested, for Classes 6 to 8.", "With about 100 hours suggested for Classes 6 to 8.")],
 'b5': ["Those hours can be filled with reading.",
        "Or with students training real models, watching them fail, and working out why. We built Train the Machine for the second."],
 'b6': ["And curriculum designers can map lessons to their own syllabus.",
        "Because a platform that only works one way will always be someone else's course."],
 'b7': ["Train the Machine. Bring it to your school."],
}
V = Video('cbse', LINES, '/home/claude/vids/cbse')
SUBJ = [('Maths', (120, 160, 240)), ('Science', (90, 190, 140)), ('English', (240, 170, 90)), ('Hindi', (230, 120, 120)), ('Social', (170, 140, 220)), ('Art', (250, 200, 80))]

def B1(t):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    title_card(d, t, 'FAQ · FOR SCHOOLS', ['“How does it fit CBSE, ICSE', 'and the new CBSE AI curriculum?”'], size=72)
    L.caption(d, t); return im

def B2(t):
    sc = 'b2'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    for k, (s, col) in enumerate([('CBSE', BLU), ('ICSE', GREEN), ('NEP 2020', PUR)]):
        ka = pop(t, V.at(sc, 0, ['C B S E', 'I C S E', 'N E P'][k]) - 0.1)
        if ka > 0: chip(d, 700 + k * 260, 140, s, col=col, alpha=ka, size=40, solid=True)
    a = pop(t, V.T(sc) + 0.2)
    gx, gy, cw, ch = 360, 250, 220, 112
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
    for c, dd in enumerate(days):
        text(d, (gx + 110 + c * (cw + 12), gy - 26), dd, POPM(32), fill=MUTE, anchor='mm', alpha=a)
    slot = (3, 2)
    for r in range(5):
        for c in range(5):
            x, y = gx + c * (cw + 12), gy + r * (ch + 12)
            if (c, r) == slot:
                d.rounded_rectangle([x, y, x + cw, y + ch], radius=16, outline=mix(PAPER, LINE, a), width=4)
                continue
            s, col = SUBJ[(r * 2 + c * 3) % len(SUBJ)]
            ca = a * pop(t, V.T(sc) + 0.2 + (r * 5 + c) * 0.03)
            d.rounded_rectangle([x, y, x + cw, y + ch], radius=16, fill=mix(PAPER, col, ca * 0.35))
            text(d, (x + cw / 2, y + ch / 2), s, POPM(32), fill=mix(PAPER, INK, ca * 0.75), anchor='mm', alpha=1)
    m = pop(t, V.T(sc, 1) + 0.2, 1.1)
    sx, sy = gx + slot[0] * (cw + 12), gy + slot[1] * (ch + 12)
    bx = lerp(1640, sx, m); by = lerp(380, sy, m)
    if t > V.T(sc, 0) + 1.0:
        d.rounded_rectangle([bx, by, bx + cw, by + ch], radius=16, fill=SIG)
        text(d, (bx + cw / 2, by + ch / 2), 'AI literacy', POPM(32), fill=(255, 255, 255), anchor='mm', bg=SIG)
    if m > 0.95:
        text(d, (960, 900), 'inside the school year, not beside it', HF(42), fill=SIGDK, anchor='mm', alpha=pop(t, V.T(sc, 1) + 1.4))
    L.caption(d, t); return im

def B3(t):
    sc = 'b3'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    heading(d, t, 'Courses by board and grade', start=V.T(sc) - 0.2, y=130)
    a = pop(t, V.T(sc) + 0.1)
    cols = [880, 1180, 1480]; rows = [340, 500, 660]
    for k, x in enumerate(cols): text(d, (x, 250), f'Class {6 + k}', POP(42), anchor='mm', alpha=a)
    for k, (s, col) in enumerate([('CBSE', BLU), ('ICSE', GREEN), ('Beginner', PUR)]):
        chip(d, 480, rows[k], s, col=col, alpha=a, size=42, solid=True)
        for j, x in enumerate(cols):
            d.rounded_rectangle([x - 120, rows[k] - 56, x + 120, rows[k] + 56], radius=20, fill=mix(PAPER, CARD, a), outline=mix(PAPER, LINE, a), width=3)
    tc = V.at(sc, 0, 'C B S E Grades'); ti = V.at(sc, 0, 'I C S E Grades')
    for j in range(2): check(d, cols[j], rows[0], s=1.2, col=BLU, prog=cl((t - tc - 0.3 - j * 0.35) / 0.4), width=12)
    for j in range(3): check(d, cols[j], rows[1], s=1.2, col=GREEN, prog=cl((t - ti - 0.3 - j * 0.35) / 0.4), width=12)
    b = pop(t, V.T(sc, 1) + 0.2, 0.6)
    if b > 0:
        d.rounded_rectangle([cols[0] - 120, rows[2] - 56, cols[0] - 120 + (cols[2] - cols[0] + 240) * b, rows[2] + 56], radius=28, fill=mix(PAPER, PUR, 0.9))
        if b > 0.8: text(d, ((cols[0] + cols[2]) / 2, rows[2]), 'Anyone aged 11 and up', POPM(40), fill=(255, 255, 255), anchor='mm', bg=PUR)
    L.caption(d, t); return im

def B4(t):
    sc = 'b4'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    a = pop(t, V.T(sc) - 0.2)
    chip(d, 960, 150, 'CBSE · from the 2026–27 session', col=BLU, alpha=a, size=40)
    text(d, (960, 250), 'Computational Thinking and AI', POP(56), anchor='mm', alpha=pop(t, V.at(sc, 0, 'Computational') - 0.2))
    t6 = V.T(sc, 1)
    for k in range(6):
        cls = 3 + k; x = 360 + k * 240
        ka = pop(t, V.at(sc, 0, 'Classes 3') + k * 0.12)
        hi = pop(t, t6 + 0.2) if cls >= 6 else 0
        col = mix((206, 216, 246), BLU, hi)
        r = 86 * (1 + 0.08 * hi)
        if ka > 0:
            d.rounded_rectangle([x - r, 470 - r * 0.8, x + r, 470 + r * 0.8], radius=24, fill=mix(PAPER, col, ka))
            text(d, (x, 450), str(cls), POP(64), fill=mix(col, (255, 255, 255) if hi > 0.5 else INK, 1), anchor='mm', alpha=ka, bg=col)
            text(d, (x, 510), 'Class', POPM(26), fill=(255, 255, 255) if hi > 0.5 else MUTE, anchor='mm', alpha=ka, bg=col)
    if t > t6:
        n = int(100 * ease((t - t6 - 0.4) / 2.2))
        b = pop(t, t6 + 0.2)
        d.rounded_rectangle([1080 - 300, 640, 1080 + 300 + 300, 820], radius=40, fill=mix(PAPER, CARD, b))
        text(d, (1180, 730), f'≈ {n} hours', POP(80), fill=SIGDK, anchor='mm', alpha=b, bg=CARD)
        text(d, (1180, 800), 'suggested for Classes 6 to 8', POPM(30), fill=MUTE, anchor='mm', alpha=b, bg=CARD)
        L.arrow(d, 1080, 600, 1080, 640, col=mix(PAPER, BLU, b), w=6, prog=1.0)
    L.caption(d, t); return im

def B5(t):
    sc = 'b5'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    ch = pop(t, V.at(sc, 1, 'We built'), 0.6)
    a = pop(t, V.T(sc) - 0.2) * (1 - 0.55 * ch)
    d.rounded_rectangle([150, 170, 900, 860], radius=40, fill=mix(PAPER, CARD, a), outline=mix(PAPER, LINE, a), width=3)
    text(d, (525, 240), 'Reading', POP(54), fill=MUTE, anchor='mm', alpha=a, bg=CARD)
    for k in range(4): book(d, 300 + (k % 2) * 30, 640 - k * 62, 220, 58, col=[BLU, RED, GREEN, PUR][k], alpha=a, bg=CARD)
    bust(d, 700, 560, 70, t, who='boy', mouth='flat', look=-0.6, alpha=a)
    z = (t * 0.8) % 1
    text(d, (790 + 20 * z, 430 - 40 * z), 'z', HFB(int(36 + 20 * z)), fill=MUTE, anchor='mm', alpha=a * (1 - z))
    b = pop(t, V.T(sc, 1) - 0.2)
    if b > 0:
        d.rounded_rectangle([1020, 170, 1770, 860], radius=40, fill=mix(PAPER, CARD, b), outline=mix(PAPER, SIG if ch > 0 else LINE, b), width=3 + int(3 * ch))
        text(d, (1395, 240), 'Training real models', POP(50), fill=SIG, anchor='mm', alpha=b, bg=CARD)
        model_card(d, 1500, 470, w=260, h=210, alpha=b, pulse=cl((t - V.T(sc, 1)) / 1.5) * (1 - cl((t - V.T(sc, 1) - 1.5) / 0.3)), label='', bg=CARD)
        tf = V.at(sc, 1, 'watching them fail'); tw = V.at(sc, 1, 'working out why')
        L.stamp(d, 1500, 640, 'wrong!', RED, cl((t - tf) / 0.4), size=56)
        lb = pop(t, tw)
        kid_m = 'big' if lb > 0.5 else ('o' if t > tf else 'smile')
        bust(d, 1170, 520, 74, t, who='kid', mouth=kid_m, look=1.0, alpha=b)
        if lb > 0: P.lightbulb(d, 1170, 360, lb)
        if ch > 0: check(d, 1680, 780, s=1.4, prog=cl((t - V.at(sc, 1, 'We built') - 0.2) / 0.5), width=14)
    L.caption(d, t); return im

def B6(t):
    sc = 'b6'; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im); V.chrome(d, sc)
    a = pop(t, V.T(sc) - 0.2)
    d.rounded_rectangle([180, 180, 760, 860], radius=24, fill=mix(PAPER, (255, 255, 255), a), outline=mix(PAPER, LINE, a), width=4)
    text(d, (470, 250), 'Your syllabus', POP(48), anchor='mm', alpha=a)
    units = [(f'Unit {k + 1}', 350 + k * 125) for k in range(4)]
    for s, y in units:
        text(d, (240, y), s, POPM(36), anchor='lm', alpha=a)
        d.line([380, y, 700, y], fill=mix(PAPER, LINE, a), width=6)
    lessons = [('Numbers', BLU), ('Images', PUR), ('Sound', GREEN), ('Bias & fairness', RED)]
    order = [1, 0, 3, 2]
    for k, (s, col) in enumerate(lessons):
        tk = V.at(sc, 0, 'map') + k * 0.45
        p = pop(t, tk, 0.8)
        y_unit = units[order[k]][1]
        sx, sy = 1400, 330 + k * 140
        ex, ey = 540, y_unit
        x = lerp(sx, ex, p); y = lerp(sy, ey, p)
        ka = pop(t, V.T(sc) + 0.4 + k * 0.15)
        if ka > 0:
            f = POPM(32); w = d.textlength(s, font=f) + 50
            d.rounded_rectangle([x - w / 2, y - 34, x + w / 2, y + 34], radius=18, fill=mix(PAPER, col, ka))
            text(d, (x, y), s, f, fill=(255, 255, 255), anchor='mm', alpha=ka, bg=col)
    t1 = t - V.T(sc, 1)
    if t1 > 0:
        b = pop(t1, 0.2)
        d.rounded_rectangle([1040, 330, 1720, 560], radius=30, fill=mix(PAPER, CARD, b))
        L.arrow(d, 1100, 445, 1660, 445, col=mix(CARD, MUTE, b), w=18, prog=1.0)
        text(d, (1380, 400), 'ONE WAY ONLY', POP(40), fill=MUTE, anchor='mm', alpha=b, bg=CARD)
        cross(d, 1380, 450, s=3.2, col=RED, prog=cl((t1 - 1.0) / 0.5), width=14)
        cc = pop(t1, V.at(sc, 1, "someone else's") - V.T(sc, 1) + 0.4)
        if cc > 0: chip(d, 1380, 700, 'map it to your own syllabus', col=GREEN, alpha=cc, size=38)
    L.caption(d, t); return im

def B7(t):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    end_card(d, t, 'AI literacy, inside the school year.', 'Bring it to your school', sub='trainthemachine.com/for-schools', bstart=1.6)
    L.caption(d, t); return im

SCENES = list(zip(V.order, [B1, B2, B3, B4, B5, B6, B7]))
OUTNAME = 'Train-the-Machine-FAQ-Schools.mp4'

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
        print(V.sheet(SCENES, sh, '/tmp/sheet_cbse.png'))
