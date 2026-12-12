"""vparts: reusable drawing pieces for the FAQ videos (people, icons, cards, end cards)."""
import math
from vkit import *
from vkit import _w

TEACH = (126, 104, 200)      # teacher's cardigan
BOYTOP = (247, 178, 92)      # second student's top
GIRL2 = (120, 196, 160)

def person(d, cx, foot_y, t, s=1.0, skin=SKIN_P, hair='bun', top=KURTA, legs=(70, 70, 90), mouth='smile', look=0.0,
           alpha=1.0, glasses=False, arm_up=0.0, point=None, off=0.0, child=False):
    """A standing figure. arm_up lifts the right hand (0..1); point=(x,y) aims the right hand at a spot."""
    m = lambda c: mix(PAPER, c, alpha)
    k = 0.78 if child else 1.0
    lh = 120 * s * k; bh = 380 * s * k; hr = 80 * s * (0.92 if child else 1.0)
    d.rounded_rectangle([cx - 60 * s * k, foot_y - lh, cx - 14 * s, foot_y], radius=int(16 * s), fill=m(legs))
    d.rounded_rectangle([cx + 14 * s, foot_y - lh, cx + 60 * s * k, foot_y], radius=int(16 * s), fill=m(legs))
    top_y = foot_y - lh - bh + 30 * s
    d.rounded_rectangle([cx - 100 * s * k, top_y, cx + 100 * s * k, foot_y - lh + 30 * s], radius=int(48 * s * k), fill=m(top))
    d.rectangle([cx - 16 * s, top_y - 22 * s, cx + 16 * s, top_y + 8 * s], fill=m(skin))
    hy = top_y - 22 * s - hr * 0.85
    head(d, cx, hy, hr, skin, hair, t, mouth=mouth, look=look, off=off, glasses=glasses, alpha=alpha)
    sx = cx - 90 * s * k; d.line([sx, top_y + 40 * s, sx - 22 * s, top_y + 230 * s * k], fill=m(top), width=int(36 * s * k))
    d.ellipse([sx - 42 * s, top_y + 210 * s * k, sx - 2 * s, top_y + 250 * s * k], fill=m(skin))
    rx, ry = cx + 90 * s * k, top_y + 40 * s
    if point: hx, hy2 = point
    else: hx, hy2 = rx + 24 * s, top_y + 230 * s * k - 240 * s * arm_up
    d.line([rx, ry, hx, hy2], fill=m(top), width=int(36 * s * k))
    d.ellipse([hx - 20 * s, hy2 - 20 * s, hx + 20 * s, hy2 + 20 * s], fill=m(skin))
    return (hx, hy2, hy)

def teacher(d, cx, foot_y, t, s=1.0, **kw):
    kw.setdefault('glasses', True)
    return person(d, cx, foot_y, t, s, skin=SKIN_P, hair='bun', top=TEACH, off=1.3, **kw)

def kid(d, cx, foot_y, t, s=1.0, hair='bob', top=SHIRT, skin=SKIN_C, **kw):
    return person(d, cx, foot_y, t, s, skin=skin, hair=hair, top=top, legs=(80, 90, 120), child=True, **kw)

def bust(d, cx, cy, r, t, who='kid', mouth='smile', look=0.0, alpha=1.0, top=None):
    """Head and shoulders, for crowds and close-ups."""
    if who == 'kid': skin, hair, col, gl, off = SKIN_C, 'bob', top or SHIRT, False, 0.0
    elif who == 'boy': skin, hair, col, gl, off = (150, 98, 70), 'short', top or BOYTOP, False, 0.7
    elif who == 'teacher': skin, hair, col, gl, off = SKIN_P, 'bun', top or TEACH, True, 1.3
    else: skin, hair, col, gl, off = SKIN_P, 'bun', top or KURTA, True, 1.3
    d.rounded_rectangle([cx - r * 1.15, cy + r * 0.95, cx + r * 1.15, cy + r * 2.4], radius=int(r * 0.6), fill=mix(PAPER, col, alpha))
    head(d, cx, cy, r, skin, hair, t, mouth=mouth, look=look, off=off, glasses=gl, alpha=alpha)

def talking(t, a, b): return 'big' if (a < t < b and int(t * 6) % 2 == 0) else 'smile'

def chip(d, cx, cy, s, col=SIG, alpha=1.0, size=38, solid=False, bg=PAPER):
    f = POPM(size); w = d.textlength(s, font=f) + size * 1.4; h = size * 1.75
    fill = mix(bg, col if solid else (255, 255, 255), alpha); out = mix(bg, col, alpha)
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=int(h / 2), fill=fill, outline=out, width=3)
    d.text((cx, cy), s, font=f, fill=mix(fill, (255, 255, 255) if solid else col, alpha), anchor='mm')
    return w

def check(d, cx, cy, s=1.0, col=GREEN, prog=1.0, width=10):
    if prog <= 0: return
    pts = [(cx - 26 * s, cy), (cx - 6 * s, cy + 20 * s), (cx + 30 * s, cy - 22 * s)]
    if prog < 0.5:
        q = prog / 0.5; d.line([pts[0], (lerp(pts[0][0], pts[1][0], q), lerp(pts[0][1], pts[1][1], q))], fill=col, width=width)
    else:
        q = (prog - 0.5) / 0.5; d.line([pts[0], pts[1], (lerp(pts[1][0], pts[2][0], q), lerp(pts[1][1], pts[2][1], q))], fill=col, width=width, joint='curve')

def cross(d, cx, cy, s=1.0, col=RED, prog=1.0, width=10):
    if prog <= 0: return
    q1 = cl(prog * 2); q2 = cl(prog * 2 - 1); r = 24 * s
    d.line([cx - r, cy - r, lerp(cx - r, cx + r, q1), lerp(cy - r, cy + r, q1)], fill=col, width=width)
    if q2 > 0: d.line([cx + r, cy - r, lerp(cx + r, cx - r, q2), lerp(cy - r, cy + r, q2)], fill=col, width=width)

def clock(d, cx, cy, r, hours, alpha=1.0, bg=PAPER):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=mix(bg, (255, 255, 255), alpha), outline=mix(bg, INK, alpha), width=max(3, int(r * 0.08)))
    for k in range(12):
        a = k * math.pi / 6; d.line([cx + r * 0.78 * math.sin(a), cy - r * 0.78 * math.cos(a), cx + r * 0.88 * math.sin(a), cy - r * 0.88 * math.cos(a)], fill=mix(bg, MUTE, alpha), width=3)
    ah = (hours % 12) / 12 * 2 * math.pi; am = (hours % 1) * 2 * math.pi
    d.line([cx, cy, cx + r * 0.5 * math.sin(ah), cy - r * 0.5 * math.cos(ah)], fill=mix(bg, INK, alpha), width=max(4, int(r * 0.09)))
    d.line([cx, cy, cx + r * 0.75 * math.sin(am), cy - r * 0.75 * math.cos(am)], fill=mix(bg, SIG, alpha), width=max(3, int(r * 0.06)))

def book(d, x, y, w=150, h=110, col=BLU, alpha=1.0, bg=PAPER):
    if w < 60 or h < 50: return
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=mix(bg, col, alpha))
    d.rectangle([x + 10, y + h - 22, x + w - 6, y + h - 8], fill=mix(bg, (255, 255, 255), alpha))
    d.line([x + 22, y + 26, x + w - 30, y + 26], fill=mix(bg, (255, 255, 255), alpha * 0.8), width=6)

def screen(d, x, y, w, h, alpha=1.0, frame=NAVY, inner=CARD, bg=PAPER):
    d.rounded_rectangle([x, y, x + w, y + h], radius=24, fill=mix(bg, frame, alpha))
    d.rounded_rectangle([x + 18, y + 18, x + w - 18, y + h - 18], radius=12, fill=mix(bg, inner, alpha))
    return (x + 18, y + 18, x + w - 18, y + h - 18)

def phone(d, cx, cy, h=420, alpha=1.0, bg=PAPER):
    w = h * 0.5
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=int(w * 0.18), fill=mix(bg, NAVY, alpha))
    return (cx - w / 2 + 14, cy - h / 2 + 30, cx + w / 2 - 14, cy + h / 2 - 30)

def flag(d, x, y, col=GREEN, alpha=1.0, s=1.0):
    d.line([x, y, x, y - 160 * s], fill=mix(PAPER, INK, alpha), width=int(8 * s))
    d.polygon([(x + 4, y - 160 * s), (x + 90 * s, y - 132 * s), (x + 4, y - 104 * s)], fill=mix(PAPER, col, alpha))

def taxi(d, x, y, s=1.0, alpha=1.0, bob=0.0):
    """Side-view taxi; (x, y) is the centre of the road contact line."""
    m = lambda c: mix(PAPER, c, alpha); y = y - bob
    d.rounded_rectangle([x - 150 * s, y - 110 * s, x + 150 * s, y - 30 * s], radius=int(34 * s), fill=m((255, 204, 30)))
    d.rounded_rectangle([x - 90 * s, y - 170 * s, x + 70 * s, y - 96 * s], radius=int(28 * s), fill=m((255, 204, 30)))
    d.rounded_rectangle([x - 76 * s, y - 158 * s, x - 14 * s, y - 108 * s], radius=int(10 * s), fill=m((60, 76, 120)))
    d.rounded_rectangle([x - 4 * s, y - 158 * s, x + 56 * s, y - 108 * s], radius=int(10 * s), fill=m((60, 76, 120)))
    d.rounded_rectangle([x - 34 * s, y - 196 * s, x + 18 * s, y - 172 * s], radius=int(6 * s), fill=m(INK))
    for wx in (-92, 92):
        d.ellipse([x + (wx - 34) * s, y - 64 * s, x + (wx + 34) * s, y + 4 * s], fill=m((40, 42, 52)))
        d.ellipse([x + (wx - 13) * s, y - 43 * s, x + (wx + 13) * s, y - 17 * s], fill=m((190, 196, 210)))
    d.ellipse([x + 132 * s, y - 92 * s, x + 152 * s, y - 72 * s], fill=m((255, 246, 200)))

def model_card(d, cx, cy, w=320, h=240, alpha=1.0, pulse=0.0, label='Model', bg=PAPER):
    """White model card with the five logo dots as a little network (matches the site)."""
    g = int(8 * pulse)
    d.rounded_rectangle([cx - w / 2 - g, cy - h / 2 - g, cx + w / 2 + g, cy + h / 2 + g], radius=34, fill=mix(bg, (255, 255, 255), alpha), outline=mix(bg, SIG, alpha), width=4)
    pts = [(-60, -70), (60, -40), (-60, -10), (60, 20), (-60, 50)]
    for k in range(4):
        d.line([cx + pts[k][0], cy + pts[k][1] - 10, cx + pts[k + 1][0], cy + pts[k + 1][1] - 10], fill=mix(bg, (107, 127, 232), alpha), width=5)
    for k, (px, py) in enumerate(pts):
        r = 17 + (5 * math.sin(pulse * 12 + k) if pulse > 0 else 0)
        d.ellipse([cx + px - r, cy + py - 10 - r, cx + px + r, cy + py - 10 + r], fill=mix(bg, L.DOTS[k], alpha))
    if label: text(d, (cx, cy + h / 2 - 32), label, POPM(34), anchor='mm', alpha=alpha, bg=(255, 255, 255))

def title_card(d, t, label, lines, size=80, y0=500, step=112):
    """Opening card: logo, small label, the question in two or three lines (2nd+ lines in brand blue)."""
    L.draw_logo(d, 960 - 330, 110, 1.6, prog=cl(t / 1.6))
    a = ease((t - 0.6) / 0.8)
    text(d, (960, 330), label, POPM(32), fill=SIGDK, anchor='mm', alpha=a)
    y = lerp(y0 + 50, y0, ease((t - 0.6) / 1.0)) - (len(lines) - 2) * step / 2
    for k, ln in enumerate(lines):
        text(d, (960, y + k * step), ln, POP(size), fill=INK if k == 0 else SIG, anchor='mm', alpha=a if k == 0 else ease((t - 1.2 - 0.25 * k) / 0.8))

def end_card(d, t, line, button, sub='No sign-up  ·  trainthemachine.com', bstart=1.8):
    L.draw_logo(d, 960 - 400, 200, 2.4, prog=cl(t / 1.8))
    text(d, (960, 470), line, DM(52), fill=MUTE, anchor='mm', alpha=ease((t - 1.0) / 0.8))
    b = ease((t - bstart) / 0.6)
    if b > 0:
        f = POP(52); s_ = lerp(0.85, 1.0, back((t - bstart) / 0.6)); w = (d.textlength(button, font=f) + 140) * s_; h = 120 * s_
        d.rounded_rectangle([960 - w / 2, 650 - h / 2, 960 + w / 2, 650 + h / 2], radius=60, fill=mix(PAPER, SIG, b))
        text(d, (960, 650), button, POP(int(52 * s_)), fill=(255, 255, 255), anchor='mm', alpha=b, bg=SIG)
    if sub: text(d, (960, 780), sub, POPM(42), fill=INK, anchor='mm', alpha=ease((t - bstart - 0.4) / 0.6))

def heading(d, t, s, start=0.0, y=130, size=54, col=INK, bg=PAPER):
    text(d, (960, y), s, POP(size), fill=col, anchor='mm', alpha=ease((t - start) / 0.6), bg=bg)

def pop(t, start, dur=0.45): return ease((t - start) / dur)
def popb(t, start, dur=0.45): return back((t - start) / dur) if t > start else 0.0

def sofa(d, x0=520, x1=1400, y=560):
    d.rounded_rectangle([x0, y, x1, y + 300], radius=60, fill=(150, 160, 200))
    d.rounded_rectangle([x0 - 40, y + 120, x1 + 40, y + 320], radius=50, fill=(170, 180, 220))

def seated_parent(d, x, t, mouth='smile', look=1.0):
    d.rounded_rectangle([x - 100, 520, x + 100, 780], radius=50, fill=KURTA)
    head(d, x, 450, 82, SKIN_P, 'bun', t, mouth=mouth, look=look, off=1.3, glasses=True)

def seated_child(d, x, t, mouth='smile', look=-1.0):
    d.rounded_rectangle([x - 75, 600, x + 75, 780], radius=40, fill=SHIRT)
    head(d, x, 540, 70, SKIN_C, 'bob', t, mouth=mouth, look=look)

def sparkle(d, cx, cy, r, col=(255, 200, 0), alpha=1.0, bg=PAPER):
    if alpha <= 0 or r <= 0: return
    c = mix(bg, col, alpha); k = r * 0.28
    d.polygon([(cx, cy - r), (cx + k, cy - k), (cx + r, cy), (cx + k, cy + k), (cx, cy + r), (cx - k, cy + k), (cx - r, cy), (cx - k, cy - k)], fill=c)

def towers(d, x0, y0, items, prog=1.0, w=90, gap=40, hmax=260, alpha=1.0, bg=PAPER, sel=None):
    """Mini next-word towers: items=[(word, p)]; bars grow with prog."""
    cols = [BLU, GREEN, PUR, RED]
    for k, (wd, p) in enumerate(items):
        x = x0 + k * (w + gap); h = hmax * p * prog
        col = cols[k % 4] if sel is None or sel == k else mix(cols[k % 4], (230, 232, 240), 0.6)
        if h > 2: d.rounded_rectangle([x, y0 - h, x + w, y0], radius=14, fill=mix(bg, col, alpha))
        text(d, (x + w / 2, y0 + 34), wd, POPM(32), anchor='mm', alpha=alpha, bg=bg)
        if prog > 0.6: text(d, (x + w / 2, y0 - h - 26), f'{round(p * 100)}%', POPM(28), fill=MUTE, anchor='mm', alpha=alpha * cl((prog - 0.6) / 0.4), bg=bg)
