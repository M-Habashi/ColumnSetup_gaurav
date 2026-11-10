"""Build the Paper 3 lead-notch video: soundtrack, frames, mp4 and review assets.

Run from anywhere:
  python build_video.py                 full build -> ../out/paper3_lead_notch.mp4 and ../out/review/
  python build_video.py --data          first re-export ../assets/video_data.mat with MATLAB (p3_video_data.m)
  python build_video.py --preview 12 40 PNG frames at global times [s] -> ../out/preview/
  python build_video.py --review        review frames, contact sheet and scene_timings.md only
"""
import argparse
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from style import *  # noqa: E402,F401,F403
import scenes as S  # noqa: E402
from audio import build_audio  # noqa: E402

VIDEO = Path(__file__).resolve().parents[1]
OUT, REVIEW, SEG = VIDEO / 'out', VIDEO / 'out' / 'review', VIDEO / 'out' / 'segments'
MP4 = OUT / 'paper3_lead_notch.mp4'
STARTS = np.cumsum([0.0] + [s.dur for s in S.SCENES])
TOTAL = float(STARTS[-1])
NFR = int(round(TOTAL * FPS))
CAP_PX, CAP_MAXW, CAP_FADE = 48, 1580, 0.4
BG_RGB = np.array(matplotlib.colors.to_rgb(BG)) * 255


def locate(T):
    k = int(min(np.searchsorted(STARTS, T, 'right') - 1, len(S.SCENES) - 1))
    return k, T - STARTS[k]


def scene_alpha(sc, t):
    a = ease(t / sc.fade_in) if sc.fade_in > 0.02 else 1.0
    return a * (1 - ease((t - (sc.dur - sc.fade_out)) / sc.fade_out))


def wrap(text, px=CAP_PX, maxw=CAP_MAXW):
    """One line if it fits, else the most balanced two-line split."""
    if text_width(text, px) <= maxw:
        return [text]
    w = text.split()
    best = min(range(1, len(w)), key=lambda i: max(text_width(' '.join(w[:i]), px), text_width(' '.join(w[i:]), px)))
    return [' '.join(w[:best]), ' '.join(w[best:])]


def draw_caption(r, text, a):
    lines = wrap(text)
    ys = [992] if len(lines) == 1 else [950, 1008]
    for y, s in zip(ys, lines):
        r.text(960, y, s, CAP_PX, FG, a, 'regular', ha='center')


def draw_header(r, k, t):
    sc = S.SCENES[k]
    if sc.chapter is None:
        return
    a = scene_alpha(sc, t)
    r.text(96, 80, sc.title, 34, FG, a, 'semibold')
    first = S.SCENES[k - 1].chapter is None
    a_nav = ease(t / sc.fade_in) if first else 1.0
    if k == len(S.SCENES) - 1 or S.SCENES[k + 1].chapter is None:
        a_nav *= 1 - ease((t - (sc.dur - sc.fade_out)) / sc.fade_out)
    r.line([96, 1824], [110, 110], '#232A35', 1.6, a_nav, ax=r.top)
    ws = [text_width(n, 21) for n in S.NAV]
    gap = 30
    xs = 1824 - np.cumsum(ws[::-1]) - gap * np.arange(len(ws))
    xs = xs[::-1]
    prev = sc.chapter if first else S.SCENES[k - 1].chapter
    e = prog(t, 0.1, 0.8)
    for i, (n, x) in enumerate(zip(S.NAV, xs)):
        on = (i == sc.chapter) * e + (i == prev) * (1 - e)
        r.text(x, 74, n, 21, mix(FG3, FG, on), a_nav, 'semibold' if i == sc.chapter else 'regular')
    xi = lerp(xs[prev], xs[sc.chapter], e)
    wi = lerp(ws[prev], ws[sc.chapter], e)
    r.line([xi, xi + wi], [92, 92], BLUE, 3.0, a_nav, ax=r.top)


def compose(r, T):
    k, t = locate(T)
    sc = S.SCENES[k]
    r.begin()
    sc.draw(r, t)
    for t0, t1, txt in sc.captions:
        draw_caption(r, txt, fade(t, t0, t1, d=CAP_FADE))
    draw_header(r, k, t)
    img = r.render()
    a = scene_alpha(sc, t)
    if a < 0.999:
        y0 = HEADER_H if sc.chapter is not None else 0
        img[y0:] = np.round(BG_RGB + (img[y0:].astype(np.float32) - BG_RGB) * a).astype(np.uint8)
    if k == len(S.SCENES) - 1:                      # end card: fade to black
        img = np.round(img * (1 - prog(t, sc.dur - sc.fade_out, sc.fade_out))).astype(np.uint8)
    return img


def ffmpeg_writer(path):
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
           '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
           '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-tune', 'animation', '-g', str(2 * FPS),
           '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
           str(path)]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE)


def render_segment(args):
    i, f0, f1 = args
    r = Renderer()
    p = ffmpeg_writer(SEG / f'seg_{i:03d}.mp4')
    for f in range(f0, f1):
        p.stdin.write(compose(r, f / FPS).tobytes())
    p.stdin.close()
    p.wait()
    return i


def sound_events():
    ev = [(STARTS[k] + t, kind) for k, sc in enumerate(S.SCENES) for t, kind in sc.sfx]
    k4 = [s.key for s in S.SCENES].index('consequence')
    duck = [(STARTS[k4] + 3.4, STARTS[k4] + 8.2, 6.0)]
    return sorted(ev), duck


def caption_table():
    """Every on-screen caption: words, legible window and the 1.5 s + 0.3 s/word rule."""
    rows = []
    for k, sc in enumerate(S.SCENES):
        items = [(t0, t1, txt, 'caption') for t0, t1, txt in sc.captions]
        items += [(t0, t1, txt, 'text') for t0, t1, txt in S.EXTRA_TEXT.get(sc.key, [])]
        for t0, t1, txt, kind in items:
            fd = CAP_FADE if kind == 'caption' else 0.6
            v0, v1 = t0 + fd, min(t1 - CAP_FADE if kind == 'caption' else t1, sc.dur - sc.fade_out)
            nw = len(txt.split())
            rows.append(dict(scene=k + 1, key=sc.key, text=txt, words=nw, start=STARTS[k] + v0, end=STARTS[k] + v1,
                             legible=v1 - v0, need=1.5 + 0.3 * nw, kind=kind,
                             lines=len(wrap(txt)) if kind == 'caption' else 1,
                             width=max(text_width(s, CAP_PX) for s in wrap(txt)) if kind == 'caption' else 0))
    return rows


def write_review():
    REVIEW.mkdir(parents=True, exist_ok=True)
    r = Renderer()
    shots = []
    for f in REVIEW.glob('s*.png'):
        f.unlink()
    for k, sc in enumerate(S.SCENES):
        T = STARTS[k] + sc.dur / 2
        T = round(T * FPS) / FPS
        path = REVIEW / f's{k + 1:02d}_{sc.key}.png'
        Image.fromarray(compose(r, T)).save(path)
        shots.append((path, T, sc))
    # contact sheet, 5 per row
    tw, th, pad, lab = 640, 360, 16, 40
    nr = -(-len(shots) // 5)
    sheet = Image.new('RGB', (5 * tw + 6 * pad, nr * (th + lab + pad) + pad), BG)
    d = ImageDraw.Draw(sheet)
    font = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 24)
    for i, (path, T, sc) in enumerate(shots):
        x, y = pad + (i % 5) * (tw + pad), pad + (i // 5) * (th + lab + pad)
        sheet.paste(Image.open(path).resize((tw, th), Image.LANCZOS), (x, y + lab))
        d.text((x, y + 6), f'S{i + 1:02d} {sc.key}  t = {T:.1f} s', fill=FG2, font=font)
    sheet.save(REVIEW / 'contact_sheet.png')
    # timings
    rows = caption_table()
    md = ['# Scene timings', '', f'Total {TOTAL:.1f} s, {FPS} fps, {NFR} frames. Scene transitions fade through the '
          'background (0.6 s out, 0.6 s in; end card fades to black). Times in seconds of the final mp4.', '',
          '| # | Scene | Start | End | Caption(s) |', '| --- | --- | --- | --- | --- |']
    for k, sc in enumerate(S.SCENES):
        caps = [c[2] for c in sc.captions] + [c[2] for c in S.EXTRA_TEXT.get(sc.key, [])]
        md.append(f'| {k + 1} | {sc.key} | {STARTS[k]:.1f} | {STARTS[k + 1]:.1f} | ' +
                  ' / '.join(f'"{c}"' for c in caps) + ' |')
    md += ['', '## Caption check (rule: at most 12 words, at least 48 px font, legible at least 1.5 s + 0.3 s per word)', '',
           'Legible = fully faded in, before fade-out. Width in px at 48 px (wrapped to two lines above '
           f'{CAP_MAXW} px).', '',
           '| Scene | Text | Words | Legible from-to (s) | Legible (s) | Needed (s) | Lines | OK |',
           '| --- | --- | --- | --- | --- | --- | --- | --- |']
    for c in rows:
        ok = c['words'] <= 12 and c['legible'] >= c['need'] and ';' not in c['text']
        md.append(f"| {c['scene']} | {c['text']} | {c['words']} | {c['start']:.1f}-{c['end']:.1f} | {c['legible']:.1f} | "
                  f"{c['need']:.1f} | {c['lines']} | {'yes' if ok else 'NO'} |")
    ev, duck = sound_events()
    md += ['', '## Sound cues (global time, s)', '', ', '.join(f'{t:.1f} {k}' for t, k in ev), '',
           f'Music ducked by {duck[0][2]:.0f} dB from {duck[0][0]:.1f} to {duck[0][1]:.1f} s (divergence).', '',
           '## Data sources', '',
           'All curves and numbers: `assets/video_data.mat`, exported by `writing_paper3/code/p3_video_data.m` '
           '(same designs and computations as `p3_present.m`: C1 = design.mat G1, C2 = gentle.mat C2_tf{3}; '
           'metrics from results.mat gentle.table rows "C1" and "C2 tau_b 4 ms gentle"; Pareto as pres4).', '',
           '- S3: |H_cl| initial and damaged, |G| of C1 (dB). Stiffness 7.20 to 5.38 MN/m from sp1_7000/sp1_5000.',
           '- S4: C1 damaged run, its own d_n and d_m, up to |d_m| > 5 mm at '
           f'{S.T_DIV:.3f} s.',
           '- S5: |G| of C1 and C2, notch center 30.35 Hz and delay 2(zeta_p - zeta_z)/omega_n = 4.0 ms.',
           '- S6: H_cl, G, G H_cl initial and damaged (dB) for C1 and C2 (G H_cl = G * H_cl checked); readouts: '
           f'C0 (H_cl alone, initial) J1 {S.C0_J1} ms and NCF {S.C0_NCF} from md/results_table.md, C1/C2 from the '
           'metrics struct.',
           f"- S7: |G H_cl| damaged, peaks (maximum over the plotted 0.5-100 Hz) C1 {S.PEAK['c1'][1]:.2f} dB at {S.PEAK['c1'][0]:.1f} Hz, "
           f"C2 {S.PEAK['c2'][1]:.2f} dB at {S.PEAK['c2'][0]:.1f} Hz.",
           '- S8: damaged runs. The desired d_n shown is the C2 run d_n, as in pres2 (the C1 run d_n departs '
           'from it after about 6.5 s because the loop is diverging).',
           '- S9: initial bars, then damaged (C2 morphs, C1 diverged) with the initial bars as ghosts. J1 (2 decimals), '
           'J2 and J3 (1 decimal), numerical substructure loop NCF (3 decimals).',
           '- S2: block diagram after Paper 1 Figs. 1-2: numerical substructure loop (f_m) around H_cl; H_cl = '
           'outer controller loop with C_out, actuator (inner loop controller + servo-valve) and specimen.']
    (REVIEW / 'scene_timings.md').write_text('\n'.join(md) + '\n', encoding='utf-8')
    return rows


def check_transfer_functions():
    """On-screen C1/C2 formulas against the exported discrete responses (below 10 Hz, tustin ~ exact)."""
    s = 2j * np.pi * S.F
    c1 = 4.98 * (s + 7.37) / (s + 36.7)
    c2 = 5.72 * (s + 6.22) / (s + 35.6) * (s ** 2 + 12.6 * s + 36354) / (s ** 2 + 158 * s + 36354)
    m = S.F < 10
    e1 = np.abs(c1[m] / S.D['G_c1'][m] - 1).max()
    e2 = np.abs(c2[m] / S.D['G_c2'][m] - 1).max()
    print(f'formula vs data below 10 Hz: C1 {100 * e1:.2f} %, C2 {100 * e2:.2f} % max relative difference')
    e3 = max(np.abs(S.D[f'GH_{j}_{k}'] / (S.D['G_' + j] * S.D['H_cl_' + k]) - 1).max()
             for j in ('c1', 'c2') for k in ('initial', 'damaged'))
    print(f'G H_cl vs G * H_cl: {e3:.1e} max relative difference')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--preview', nargs='*', type=float)
    ap.add_argument('--review', action='store_true')
    ap.add_argument('--data', action='store_true')
    ap.add_argument('--workers', type=int, default=14)
    a = ap.parse_args()
    if a.data:
        code = VIDEO.parent / 'code'
        subprocess.run(['matlab', '-batch', f"cd('{code.as_posix()}'); p3_video_data"], check=True)
        print('re-exported data; rerun without --data to build')
        return
    if a.preview is not None:
        (OUT / 'preview').mkdir(parents=True, exist_ok=True)
        r = Renderer()
        for T in a.preview:
            Image.fromarray(compose(r, T)).save(OUT / 'preview' / f'p_{T:06.2f}.png')
        return
    check_transfer_functions()
    rows = write_review()
    bad = [c for c in rows if c['words'] > 12 or c['legible'] < c['need']]
    print(f'{len(rows)} captions/text items checked, {len(bad)} violations', *[c['text'] for c in bad], sep='\n  ')
    if a.review:
        return
    t0 = time.time()
    ev, duck = sound_events()
    peak = build_audio(ev, TOTAL, OUT / 'soundtrack.wav', duck)
    print(f'audio: {len(ev)} cues, peak {peak:.2f} dBFS ({time.time() - t0:.0f} s)')
    SEG.mkdir(parents=True, exist_ok=True)
    for f in SEG.glob('seg_*.mp4'):
        f.unlink()
    n = a.workers
    bounds = np.linspace(0, NFR, n + 1).round().astype(int)
    jobs = [(i, bounds[i], bounds[i + 1]) for i in range(n)]
    t1 = time.time()
    with ProcessPoolExecutor(n) as ex:
        for i in ex.map(render_segment, jobs):
            pass
    print(f'frames: {NFR} in {time.time() - t1:.0f} s')
    lst = SEG / 'list.txt'
    lst.write_text(''.join(f"file '{(SEG / f'seg_{i:03d}.mp4').as_posix()}'\n" for i in range(n)))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(lst),
                    '-i', str(OUT / 'soundtrack.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-shortest',
                    str(MP4)], check=True)
    for f in SEG.glob('*'):
        f.unlink()
    SEG.rmdir()
    print(f'wrote {MP4} ({MP4.stat().st_size / 1e6:.1f} MB) in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
