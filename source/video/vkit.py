"""vkit: shared toolkit for the short narrated FAQ videos.
Voice (Kokoro af_heart, slow), timing from real voice lengths, phrase subtitles,
per-scene rendering piped to ffmpeg, pad music, final mix."""
import sys, os, json, subprocess, math
_saved = sys.argv; sys.argv = ['x', 'lib']
sys.path.insert(0, '/home/claude/scripts'); sys.path.insert(0, '/home/claude/tts')
import faq_video3 as L
import faq_parents as P
sys.argv = _saved
from PIL import Image, ImageDraw

W, H, FPS = 1920, 1080, 30
INK, PAPER, SIG, SIGDK, MUTE = L.INK, L.PAPER, L.SIG, L.SIGDK, L.MUTE
CARD, LINE, GREEN, RED, YEL, BLU, NAVY, PUR = L.CARD, L.LINE, L.GREEN, L.RED, L.YEL, L.BLU, L.NAVY, L.PUR
ease, back, cl, lerp, mix = L.ease, L.back, L.cl, L.lerp, L.mix
POP, POPM, DM, WL, HF, HFB, _w = L.POP, L.POPM, L.DM, L.WL, L.HF, L.HFB, L._w
head, bubble, desk, laptop_side, child_at_desk, parent_standing = P.head, P.bubble, P.desk, P.laptop_side, P.child_at_desk, P.parent_standing
SKIN_C, SKIN_P, SHIRT, KURTA, WALL = P.SKIN_C, P.SKIN_P, P.SHIRT, P.KURTA, P.WALL
GAP, LEAD = 0.9, 0.8

import re as _re
def _chunk_line(text):
    # like the original, but a closing quote stays with the phrase it closes
    parts = _re.findall(r"(?:[^,.?!…]|\.(?=\w))+[,.?!…]*[”’\"]?", text)
    out = []
    for p in parts:
        p = p.strip()
        if not p: continue
        w = p.split()
        while len(w) > 7:
            out.append(" ".join(w[:5])); w = w[5:]
        if w:
            if out and len(w) <= 2 and len(out[-1].split()) <= 4 and not out[-1].endswith(('.', '?', '!', '…', '”')): out[-1] = out[-1] + " " + " ".join(w)
            else: out.append(" ".join(w))
    return out
L.chunk_line = _chunk_line

def text(d, xy, s, f, fill=INK, anchor='la', alpha=1.0, bg=PAPER):
    d.text(xy, s, font=f, fill=mix(bg, fill, alpha), anchor=anchor)

def vtx(line): return line[0] if isinstance(line, tuple) else line
def ctx(line): return line[1] if isinstance(line, tuple) else line

class Video:
    def __init__(self, name, lines, out):
        self.name, self.lines, self.out = name, lines, out
        self.order = list(lines.keys())
        os.makedirs(f'{out}/tts', exist_ok=True)
        self.meta_path = f'{out}/tts/meta.json'
        self.meta = json.load(open(self.meta_path)) if os.path.exists(self.meta_path) else {}

    def voice(self):
        need = [(sc, i, vtx(tx)) for sc in self.order for i, tx in enumerate(self.lines[sc])
                if self.meta.get(f'{sc}_{i}', {}).get('text') != vtx(tx)]
        if need:
            import soundfile as sf
            from kokoro_onnx import Kokoro
            k = Kokoro('/home/claude/tts/kokoro-v1.0.onnx', '/home/claude/tts/voices-v1.0.bin')
            for sc, i, tx in need:
                a, sr = k.create(tx, voice='af_heart', speed=0.84, lang='en-us')
                sf.write(f'{self.out}/tts/{sc}_{i}.wav', a, sr)
                self.meta[f'{sc}_{i}'] = {'text': tx, 'dur': round(len(a) / sr, 3)}
            json.dump(self.meta, open(self.meta_path, 'w'), indent=1)
        self.timing()

    def timing(self):
        self.starts, self.durs = {}, {}
        for sc in self.order:
            t = 1.4 if sc == self.order[0] else LEAD
            self.starts[sc] = []
            for i, _ in enumerate(self.lines[sc]):
                self.starts[sc].append(round(t, 2)); t += self.meta[f'{sc}_{i}']['dur'] + GAP
            self.durs[sc] = round(t + 0.4, 2)
        L.CHUNKS.clear()
        for sc in self.order:
            L.CHUNKS[sc] = []
            for i, tx in enumerate(self.lines[sc]):
                L.CHUNKS[sc] += L.build_chunks(self.starts[sc][i], self.meta[f'{sc}_{i}']['dur'], ctx(tx).replace("'", "’").replace('...', '…'))

    def T(self, sc, i=0): return self.starts[sc][i]
    def D(self, sc, i=0): return self.meta[f'{sc}_{i}']['dur']
    def E(self, sc, i=0): return self.starts[sc][i] + self.D(sc, i)
    def at(self, sc, i, frag):
        tx = vtx(self.lines[sc][i]); k = tx.find(frag)
        if k < 0: raise ValueError(frag)
        return self.starts[sc][i] + self.D(sc, i) * k / max(1, len(tx))

    def chrome(self, d, sc):
        L.draw_logo(d, 48, 22, 0.85)
        i = self.order.index(sc); n = len(self.order)
        for k in range(n):
            cx = 1872 - (n - 1 - k) * 22; col = SIG if k == i else (LINE if k > i else (170, 180, 235)); r = 8 if k == i else 6
            d.ellipse([cx - r, 52 - r, cx + r, 52 + r], fill=col)

    def render(self, scenes, which=None):
        for sc, fn in scenes:
            if which and sc not in which: continue
            D = self.durs[sc]; tmp = f'{self.out}/{sc}.tmp.mp4'
            p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                                  '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
            for f in range(int(round(D * FPS))):
                t = f / FPS; L.SC = sc; L.REAL_T = t
                im = fn(t)
                a = min(ease(t / 0.35), ease((D - t) / 0.35))
                if a < 1: im = Image.blend(Image.new('RGB', (W, H), (255, 255, 255)), im, a)
                p.stdin.write(im.tobytes())
            p.stdin.close()
            if p.wait() == 0: os.replace(tmp, f'{self.out}/{sc}.mp4')
            print('done', sc, flush=True)

    def render_parallel(self, script, n=2):
        groups = [self.order[k::n] for k in range(n)]
        ps = [subprocess.Popen(['python3', script, 'render', *g], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for g in groups]
        out = [p.communicate()[0] for p in ps]
        bad = [o for p, o in zip(ps, out) if p.returncode != 0]
        if bad: print(''.join(bad)[-3000:]); raise SystemExit(1)
        print('rendered', self.order)

    def poster(self, final, t, name):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(t), '-i', final, '-frames:v', '1', '-vf', 'scale=1280:-1', '-q:v', '4', name], check=True)
        return name

    def sheet(self, scenes, shots, path):
        ims = [Image.open(self.still(scenes, s, round(t, 2))).resize((640, 360)) for s, t in shots]
        rows = (len(ims) + 1) // 2
        c = Image.new('RGB', (1290, 365 * rows), 'white')
        for k, im in enumerate(ims): c.paste(im, ((k % 2) * 650, (k // 2) * 365))
        c.save(path); return path

    def still(self, scenes, sc, t):
        fn = dict(scenes)[sc]; L.SC = sc; L.REAL_T = t
        path = f'{self.out}/at_{sc}_{t}.png'; fn(t).save(path); return path

    def finish(self, outname):
        import numpy as np, soundfile as sf
        total = sum(self.durs[sc] for sc in self.order); sr = 24000
        buf = np.zeros(int(total * sr) + sr)
        off = 0.0
        for sc in self.order:
            for i, _ in enumerate(self.lines[sc]):
                a, r = sf.read(f'{self.out}/tts/{sc}_{i}.wav'); s0 = int((off + self.starts[sc][i]) * sr)
                buf[s0:s0 + len(a)] += a
            off += self.durs[sc]
        sf.write(f'{self.out}/voice.wav', buf[:int(total * sr)].astype('float32'), sr)
        subprocess.run(['python3', '/home/claude/scripts/pad.py', str(total), f'{self.out}/pad.wav'], check=True)
        files = ' '.join(f'{sc}.mp4' for sc in self.order)
        r = subprocess.run(['bash', '/home/claude/scripts/mux.sh', self.out, files, outname], capture_output=True, text=True)
        print(r.stdout, r.stderr)
        return f'{self.out}/{outname}'
