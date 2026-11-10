"""Scene definitions for the Paper 3 video. Every curve and number comes from
assets/video_data.mat (exported by writing_paper3/code/p3_video_data.m).

Each scene: dur [s], header title, chapter (index in NAV), captions [(t0, t1, text)] with
t0 = fade-in start and t1 = fade-out end (local time), sfx [(t, kind)], draw(r, t).
"""
from dataclasses import dataclass, field
from pathlib import Path
import numpy as np
import scipy.io as sio
from style import *  # noqa: F401,F403

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
D = sio.loadmat(ASSETS / 'video_data.mat', squeeze_me=True, struct_as_record=False)
F = D['f_hz']
db = lambda h: 20 * np.log10(np.abs(h))
M = D['metrics']                       # rows initial/damaged, columns C1/C2
DS = D['design']
F_NOTCH = float(DS.f_notch_hz)
T_DIV = float(D['td_c1_damaged'])
RUN = {k: D['run_' + k] for k in ('c1_initial', 'c2_initial', 'c1_damaged', 'c2_damaged')}
GH_DMG = {j: db(D[f'GH_{j}_damaged']) for j in ('c1', 'c2')}
PEAK = {j: (F[np.argmax(GH_DMG[j])], GH_DMG[j].max()) for j in ('c1', 'c2')}   # max over the plotted 0.5-100 Hz

NAV = ['Setup', 'Problem', 'Consequence', 'Idea', 'Compensation', 'Result']
DASH_DES = (14, 8)      # desired displacement, thick
DASH_DMG = (10, 4)      # damaged responses
LW_DES, LW_RUN, LW_TF = 5.0, 3.2, 4.0


@dataclass
class Scene:
    key: str
    dur: float
    title: str
    chapter: object
    draw: object
    captions: list = field(default_factory=list)
    sfx: list = field(default_factory=list)
    fade_in: float = 0.6
    fade_out: float = 0.6


# ------------------------------------------------------------------ shared pieces
def freq_axes(r, x, y, w, h, ylim, yticks, ylabel):
    return r.axes(x, y, w, h, (0.5, 100), ylim, xlog=True, xlabel='Frequency (Hz)', ylabel=ylabel,
                  xticks=[1, 10, 100], xticklabels=['1', '10', '100'], yticks=yticks)


def chip(r, x, y, text, color, a=1.0, ha='left'):
    """Small status label with a dot (stage px, baseline y)."""
    if a <= 0.004:
        return
    w = text_width(text, 24, 'semibold') + 54
    x0 = x if ha == 'left' else x - w
    r.box(x0, y - 31, w, 42, fc=PANEL, ec=color, lw=1.6, alpha=a, r=21, ax=r.top, z=4)
    r.circle(x0 + 22, y - 10, 6.5, color, alpha=a, z=5)
    r.text(x0 + 38, y, text, 24, color, a, 'semibold', zorder=6)


def draw_column(r, cx, by, s, crack=0.0, a=1.0, crack_glow=1.0):
    """Steel column specimen on a foundation, actuator at mid-height (stage px)."""
    if a <= 0.004:
        return
    ax = r.bg
    r.rect(cx - 170 * s, by, 340 * s, 70 * s, '#262C35', EDGE, 1.5 * PT, a, ax, z=2)
    r.rect(cx + 230 * s, by - 360 * s, 32 * s, 430 * s, '#262C35', EDGE, 1.5 * PT, a, ax, z=2)
    for dx in (-48, 48):
        r.line([cx + dx * s] * 2, [by - 24 * s, by + 34 * s], '#AEB6C0', max(4 * s, 1.5), a, ax, z=3)
    r.rect(cx - 62 * s, by - 13 * s, 124 * s, 13 * s, '#7D8794', alpha=a, ax=ax, z=4)
    for dx in (-48, 48):
        r.rect(cx + dx * s - 8 * s, by - 22 * s, 16 * s, 9 * s, '#C9D0D8', alpha=a, ax=ax, z=5)
    top = by - 400 * s
    r.rect(cx - 32 * s, top, 64 * s, 387 * s, '#4E5A69', alpha=a, ax=ax, z=3)
    r.rect(cx - 32 * s, top, 10 * s, 387 * s, '#7A8694', alpha=a, ax=ax, z=4)
    r.rect(cx + 22 * s, top, 10 * s, 387 * s, '#7A8694', alpha=a, ax=ax, z=4)
    ay = by - 230 * s
    r.rect(cx + 32 * s, ay - 7 * s, 82 * s, 14 * s, '#B7BFC9', alpha=a, ax=ax, z=3)
    r.box(cx + 112 * s, ay - 21 * s, 118 * s, 42 * s, fc='#3E4856', ec=EDGE, lw=1.5 * PT, alpha=a,
          r=6 * s, ax=ax, z=3)
    if crack > 0:
        paths = [[(-50, 0), (-62, 14), (-56, 27), (-80, 40), (-75, 53), (-101, 69)],
                 [(50, 1), (59, 13), (54, 24), (76, 35), (71, 48), (95, 62)],
                 [(-60, 3), (-24, 5), (6, 2), (34, 5), (60, 3)]]
        for p in paths:
            p = np.array(p, float)
            xs, ys = partial(cx + p[:, 0] * s, by + p[:, 1] * s, crack)
            r.line(xs, ys, AMBER, max(3.2 * s, 2), a, ax, z=6, glow=crack_glow)


def frame_icon(r, x0, y0, a=1.0):
    """3-story, 2-bay frame icon, ground at y0, left column at x0 (stage px)."""
    if a <= 0.004:
        return
    xs, sh = [x0, x0 + 78, x0 + 156], 33
    ys = [y0 - sh * k for k in range(4)]
    for x in xs:
        r.line([x, x], [ys[0], ys[3]], HCL, 3.2, a, z=3)
    for y in ys[1:]:
        r.line([xs[0], xs[2]], [y, y], HCL, 3.2, a, z=3)
    r.line([x0 - 26, x0 + 182], [y0, y0], FG3, 3.0, a, z=3)
    for k in range(9):
        xx = x0 - 20 + 23 * k
        r.line([xx, xx - 11], [y0 + 2, y0 + 13], FG3, 2.0, a, z=3)


def lock_icon(r, x, y, a=1.0, color=FG2):
    if a <= 0.004:
        return
    th = np.linspace(0, np.pi, 30)
    r.line(x + 9 * np.cos(th), y - 12 - 10 * np.sin(th), color, 3.0, a, ax=r.top, z=5)
    r.line([x - 9, x - 9], [y - 12, y - 6], color, 3.0, a, ax=r.top, z=5)
    r.line([x + 9, x + 9], [y - 12, y - 6], color, 3.0, a, ax=r.top, z=5)
    r.box(x - 15, y - 8, 30, 22, fc=color, ec='none', lw=0, alpha=a, r=4, ax=r.top, z=5)


def legend_row(r, x, y, entries):
    """entries: (color, label, alpha, dashes or None, marker or None, lw)."""
    for color, label, a, dashes, marker, lw in entries:
        x = key_line(r, x, y, color, label, a, dashes, lw, 25, marker)


def zoom_lim(l0, l1, e):
    """Camera zoom between x-ranges l0 -> l1 about their fixed point, log-width easing."""
    w0, w1 = l0[1] - l0[0], l1[1] - l1[0]
    p = (l1[0] * w0 - l0[0] * w1) / (w0 - w1)
    s = (w1 / w0) ** e
    return p + (l0[0] - p) * s, p + (l0[1] - p) * s


def run_until(run, t_end, key):
    m = run.t <= t_end
    x, y = run.t[m], getattr(run, key)[m]
    if m.sum() < len(run.t) and m.sum() > 0:           # interpolate the tip
        i = m.sum()
        x = np.r_[x, t_end]
        y = np.r_[y, np.interp(t_end, run.t[i - 1:i + 1], getattr(run, key)[i - 1:i + 1])]
    return x, y


# ------------------------------------------------------------------ S1 title
def draw_title(r, t):
    a = fade(t, 0.2, d=0.9)
    r.text(960, 375, 'PAPER 3', 26, FG2, a, 'semibold', ha='center')
    r.text(960, 478, 'Lead–notch delay compensation', 76, FG, a, 'semibold', ha='center')
    r.text(960, 570, 'for degrading specimens', 76, FG, a, 'semibold', ha='center')
    e = prog(t, 1.0, 1.0)
    if e > 0:
        n = 60
        xs = np.linspace(960 - 300 * e, 960 + 300 * e, n + 1)
        for k in range(n):
            r.line(xs[k:k + 2], [622, 622], mix(RED, BLUE, k / (n - 1)), 4.0, 1.0, ax=r.top)
    r.text(960, 690, 'Hybrid simulation with a degrading steel column specimen', 32, FG2,
           fade(t, 1.6), 'regular', ha='center')


# ------------------------------------------------------------------ S2 setup: two closed loops (Paper 1 Figs. 1-2)
LANE = 400
BLK = {'ns': (130, 270, 260, 260), 'g': (460, 305, 190, 190), 'co': (830, 315, 190, 170),
       'act': (1100, 315, 250, 170), 'sp': (1415, 270, 250, 260)}
SUM, HBOX = (770, LANE), (720, 245, 1050, 445)            # summing junction; dashed H_cl box (x, y, w, h)
OUT_RET = [(1735, LANE), (1735, 620), (770, 620), (770, 420)]                    # d_m back to the junction
NS_RET = [(1665, 330), (1830, 330), (1830, 830), (260, 830), (260, 532)]          # f_m back to the numerical substructure
OUT_LOOP = np.array([SUM, (1735, LANE)] + OUT_RET[1:3] + [SUM], float)
NS_LOOP = np.array([(260, LANE), (1540, LANE), (1540, 330)] + NS_RET[1:4] + [(260, LANE)], float)
T_SU = dict(ns=0.3, g=0.75, co=1.2, act=1.65, sp=2.1, out=2.8, odot=3.8, box=6.6, nsl=8.0, ndot=9.2, lock=13.4)


def trace(P, e):
    """Polyline P up to fraction e of its arc length."""
    P = np.asarray(P, float)
    seg = np.hypot(*np.diff(P, axis=0).T)
    cum = np.r_[0, np.cumsum(seg)]
    L = cum[-1] * clamp(e)
    i = min(np.searchsorted(cum, L, 'right') - 1, len(seg) - 1)
    return np.vstack([P[:i + 1], P[i] + (P[i + 1] - P[i]) * (L - cum[i]) / seg[i]])


def loop_dot(r, P, t, t0, period, col):
    """Signal dot with a short tail travelling once around the closed polyline P."""
    a = fade(t, t0, t0 + period + 0.4, d=0.4)
    if a <= 0.004:
        return
    for k in range(10, 0, -1):
        p = trace(P, ((t - t0 - 0.022 * k) / period) % 1)[-1]
        r.circle(p[0], p[1], 7 - 0.45 * k, '#FFFFFF', alpha=a * 0.5 * (1 - k / 11), z=8)
    p = trace(P, ((t - t0) / period) % 1)[-1]
    r.circle(p[0], p[1], 26, col, alpha=a * 0.10, z=8)
    r.circle(p[0], p[1], 15, col, alpha=a * 0.22, z=8)
    r.circle(p[0], p[1], 8, '#FFFFFF', alpha=a, z=9)


def draw_setup(r, t):
    T = T_SU
    ho, hn = prog(t, T['out'], 0.8), prog(t, T['nsl'], 0.8)          # loop highlights (green, purple)
    tint = {'ns': (PURPLE, hn), 'g': (PURPLE, hn), 'co': (GREEN, ho), 'act': (GREEN, ho), 'sp': (GREEN, ho)}
    for k, (x, y, w, h) in BLK.items():
        e = prog(t, T[k], 0.6)
        if e > 0:
            s = lerp(0.94, 1.0, e)
            r.box(x + w * (1 - s) / 2, y + h * (1 - s) / 2, w * s, h * s, ec=mix(EDGE, tint[k][0], 0.8 * tint[k][1]),
                  lw=2.4 * PT, alpha=e, z=1)
    a = {k: fade(t, T[k] + 0.15) for k in BLK}
    frame_icon(r, 182, 380, a['ns'])
    r.text(260, 425, 'Numerical', 25, FG, a['ns'], 'semibold', ha='center')
    r.text(260, 455, 'substructure', 25, FG, a['ns'], 'semibold', ha='center')
    r.text(260, 492, '3-story steel frame', 20, FG2, a['ns'], ha='center')
    r.text(555, 382, 'G', 64, FG, a['g'], 'semibold', ha='center')
    r.text(555, 428, 'Delay', 23, FG, a['g'], 'semibold', ha='center')
    r.text(555, 456, 'compensator', 23, FG, a['g'], 'semibold', ha='center')
    r.text(925, 390, r'$\mathregular{C_{out}}$', 46, FG, a['co'], ha='center')
    r.text(925, 432, 'Outer', 23, FG, a['co'], 'semibold', ha='center')
    r.text(925, 460, 'controller', 23, FG, a['co'], 'semibold', ha='center')
    r.text(1225, 378, 'Actuator', 26, FG, a['act'], 'semibold', ha='center')
    r.text(1225, 418, 'inner loop controller', 20, FG2, a['act'], ha='center')
    r.text(1225, 446, '+ servo-valve', 20, FG2, a['act'], ha='center')
    draw_column(r, 1528, 388, 0.27, a=a['sp'])
    r.text(1540, 460, 'Column specimen', 24, FG, a['sp'], 'semibold', ha='center')
    r.text(1540, 490, 'physical, steel', 20, FG2, a['sp'], ha='center')
    ac = a['co']                                                       # summing junction, appears with C_out
    r.circle(*SUM, 18, PANEL, mix(FG2, GREEN, ho), 2.4 * PT, alpha=ac, z=3)
    r.text(SUM[0] + 16, 452, '−', 28, FG, fade(t, T['out'] + 0.6), 'semibold')
    # forward path: (from, to, label, start, loop)
    fwd = [(60, 130, r'$\mathregular{a_g}$', T['ns'], None), (390, 460, r'$\mathregular{d_n}$', T['g'] - 0.2, 'n'),
           (650, 752, r'$\mathregular{G\,d_n}$', T['co'] - 0.2, 'n'), (788, 830, '', T['co'] + 0.2, 'o'),
           (1020, 1100, r'$\mathregular{d_c}$', T['act'] - 0.2, 'o'), (1350, 1415, '', T['sp'] - 0.2, 'o')]
    for x0, x1, lab, t0, lp in fwd:
        r.arrow([(x0, LANE), (x1, LANE)], prog(t, t0, 0.5), FG2, 3.0, 1.0, ax=r.top)
        if lp:
            col, hl = (GREEN, ho) if lp == 'o' else (PURPLE, hn)
            r.arrow([(x0, LANE), (x1, LANE)], 1.0, col, 3.0, hl, ax=r.top, z=3)
        x_lab = (x0 + x1) / 2 if x1 - x0 < 90 else (x0 + 720) / 2
        r.text(x_lab, LANE - 20, lab, 28, FG, fade(t, t0 + 0.2), ha='center')
    e = prog(t, T['sp'] + 0.4, 0.4)                                    # d_m leaves the specimen
    if e > 0:
        r.line([1665, lerp(1665, 1735, e)], [LANE, LANE], mix(FG2, GREEN, ho), 3.0, 1.0, ax=r.top)
    r.text(1700, LANE - 20, r'$\mathregular{d_m}$', 28, FG, fade(t, T['sp'] + 0.6), ha='center')
    # 1-2: outer controller loop (green) and its signal dot
    r.arrow(OUT_RET, ho, GREEN, 3.0, 1.0, ax=r.top)
    r.text(1250, 662, 'Outer controller loop', 26, GREEN, fade(t, T['out'] + 0.5), 'semibold', ha='center')
    loop_dot(r, OUT_LOOP, t, T['odot'], 2.6, GREEN)
    # 3: H_cl dashed box around the outer controller loop, specimen included
    x, y, w, h = HBOX
    eb = prog(t, T['box'], 1.0)
    if eb > 0:
        p = trace([(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)], eb)
        r.line(p[:, 0], p[:, 1], FG2, 2.0, 1.0, ax=r.top, z=1, dashes=(8 * PT, 6 * PT))
    r.text(x, y - 14, r'$\mathregular{H_{cl}}$ = outer controller loop (includes the specimen)', 26, FG,
           fade(t, T['box'] + 0.6))
    # 4: numerical substructure loop (purple): measured force f_m back to the numerical substructure
    r.arrow(NS_RET, hn, PURPLE, 3.0, 1.0, ax=r.top)
    r.text(1717, 316, r'$\mathregular{f_m}$', 28, FG, fade(t, T['nsl'] + 0.2), ha='center')
    r.text(1045, 872, 'Numerical substructure loop', 26, PURPLE, fade(t, T['nsl'] + 0.6), 'semibold', ha='center')
    loop_dot(r, NS_LOOP, t, T['ndot'], 4.0, PURPLE)
    al = fade(t, T['lock'])                                            # compensator fixed
    lock_icon(r, 474, 548, al)
    r.text(498, 559, 'tuned once,', 22, FG2, al)
    r.text(498, 587, 'then fixed', 22, FG2, al)


# ------------------------------------------------------------------ S3 problem
AX3 = (790, 220, 1010, 570)


def draw_problem(r, t):
    ax = freq_axes(r, *AX3, (-32, 18), [-30, -20, -10, 0, 10], 'Magnitude (dB)')
    h7, h5, g1 = db(D['H_cl_initial']), db(D['H_cl_damaged']), db(D['G_c1'])
    plot_line(ax, *partial(F, h7, prog(t, 0.6, 1.4)), HCL, LW_TF)
    em = prog(t, 3.9, 1.4)
    if em > 0:
        plot_line(ax, F, lerp(h7, h5, em), HCL, LW_TF, alpha=clamp(em * 5), dashes=(12, 7), z=3.2)
    plot_line(ax, *partial(F, g1, prog(t, 6.8, 1.5)), RED, LW_TF, z=3.4)
    legend_row(r, 790, 190, [
        (HCL, r'$\mathregular{H_{cl}}$ initial', fade(t, 0.8), None, None, LW_TF),
        (HCL, r'$\mathregular{H_{cl}}$ damaged', fade(t, 3.9), (12, 7), None, LW_TF),
        (RED, 'Lead (C1) |G|', fade(t, 6.8), None, None, LW_TF)])
    aa = fade(t, 8.6)
    if aa > 0:
        x, y = r.to_px(ax, [56.0], [g1[np.argmin(abs(F - 56))]])
        r.text(x[0], y[0] - 22, 'largest lead gain', 25, RED, aa, 'semibold', ha='center')
    # specimen with anchorage damage
    ec = prog(t, 2.4, 0.6)
    draw_column(r, 330, 700, 1.0, crack=ec, crack_glow=lerp(1.6, 0.6, prog(t, 3.0, 1.0)))
    r.text(330, 262, 'Column specimen', 27, FG, 1.0, 'semibold', ha='center')
    al = fade(t, 2.7)
    r.text(262, 666, 'anchorage', 22, AMBER, al, 'semibold', ha='right')
    r.text(262, 692, 'damage', 22, AMBER, al, 'semibold', ha='right')
    k = lerp(float(DS.k_initial_MN_m), float(DS.k_damaged_MN_m), prog(t, 2.7, 1.1))
    r.text(330, 820, 'specimen stiffness', 22, FG2, 1.0, ha='center')
    r.text(330, 862, f'{k:.2f} MN/m', 36, mix(FG, AMBER, prog(t, 2.7, 1.1)), 1.0, 'semibold', ha='center')


# ------------------------------------------------------------------ S4 consequence
AXT = (170, 220, 1630, 570)


def time_axes(r, xlim):
    ax = r.axes(*AXT, xlim, (-5.5, 5.5), xlabel='Time (s)', ylabel='Displacement (mm)', yticks=[-5, 0, 5])
    for lab in ax.get_xticklabels():
        lab.set_fontproperties(fp('regular', 24))
    return ax


def draw_consequence(r, t):
    l0, l1 = (0.0, 10.0), (5.5, 7.1)
    ax = time_axes(r, zoom_lim(l0, l1, prog(t, 2.6, 1.0)))
    run = RUN['c1_damaged']
    td = lerp(0, 6.0, prog(t, 0.6, 1.8)) if t < 3.8 else lerp(6.0, T_DIV, prog(t, 3.8, 3.0))
    x, yd = run_until(run, td, 'dn')
    _, ym = run_until(run, td, 'dm')
    plot_line(ax, x, yd, DES, LW_DES, dashes=DASH_DES, z=3)
    amp = np.abs(ym[-60:]).max() if len(ym) else 0
    sh = 0.0
    ts = t - 6.8
    if ts > 0:
        sh = 0.32 * np.exp(-ts / 0.22) * np.sin(2 * np.pi * 13 * ts)
    glow = clamp((amp - 1.2) / 2.8) * (1 + 0.6 * np.exp(-max(ts, 0) / 0.3) * (ts > 0))
    plot_line(ax, x, np.clip(ym, -5, 5) + sh * (x > 6.3), RED, LW_RUN, glow=glow, dashes=DASH_DMG, z=4)
    ae = fade(t, 6.85, d=0.35)
    if ae > 0:
        ye = float(np.clip(run.dm[-1], -5, 5))
        ax.plot([T_DIV], [ye], marker='X', ms=26 * PT, mfc=RED, mec=FG, mew=1.6 * PT, alpha=ae, zorder=6)
        X, Y = r.to_px(ax, [T_DIV], [0.0])
        r.text(X[0] + 36, Y[0] - 12, 'Lead (C1)', 32, RED, fade(t, 7.0), 'semibold')
        r.text(X[0] + 36, Y[0] + 30, f'diverges at {T_DIV:.1f} s', 32, RED, fade(t, 7.0), 'semibold')
    legend_row(r, 170, 190, [(DES, r'desired $\mathregular{d_n}$', 1.0, DASH_DES, None, LW_DES),
                             (RED, 'Lead (C1)', 1.0, DASH_DMG, None, LW_RUN)])
    chip(r, 1800, 192, 'Damaged specimen, El Centro', AMBER, ha='right')


# ------------------------------------------------------------------ S5 idea
AX5 = (170, 220, 930, 570)


def draw_idea(r, t):
    ax = freq_axes(r, *AX5, (-10, 18), [-10, -5, 0, 5, 10, 15], 'Compensator gain |G| (dB)')
    g1, g2 = db(D['G_c1']), db(D['G_c2'])
    an = prog(t, 0.8, 0.7)
    if an > 0:
        ax.plot([F_NOTCH] * 2, [18, lerp(18, -10, an)], color=FG2, lw=2.0 * PT, dashes=(3 * PT, 3 * PT), zorder=2)
    plot_line(ax, F, g1, RED, LW_TF, z=3)
    em = prog(t, 1.8, 2.0)
    if em > 0:
        plot_line(ax, F, lerp(g1, g2, em), BLUE, LW_TF, alpha=clamp(em * 5), z=3.5)
    al = fade(t, 1.2)
    X, Y = r.to_px(ax, [F_NOTCH], [0.0])
    r.text(X[0] - 56, Y[0] - 10, f'notch {F_NOTCH:.2f} Hz', 26, FG, al, 'semibold', ha='right')
    r.text(X[0] - 56, Y[0] + 22, 'predicted from the', 22, FG2, al, ha='right')
    r.text(X[0] - 56, Y[0] + 49, 'initial specimen', 22, FG2, al, ha='right')
    ap = fade(t, 4.0)
    if ap > 0:
        X, Y = r.to_px(ax, [F_NOTCH], [-6.9])
        w = text_width('+4 ms delay', 26, 'semibold') + 36
        r.box(X[0] - 24 - w, Y[0] - 22, w, 44, fc=PANEL, ec=BLUE, lw=1.8 * PT, alpha=ap, r=22, ax=r.top, z=5)
        r.text(X[0] - 24 - w / 2, Y[0] + 9, f'+{float(DS.tau_notch_ms):.0f} ms delay', 26, BLUE, ap, 'semibold',
               ha='center', zorder=6)
    legend_row(r, 170, 190, [(RED, 'Lead (C1)', 1.0, None, None, LW_TF),
                             (BLUE, 'Lead + notch (C2)', clamp(em * 5), None, None, LW_TF)])
    # transfer functions (continuous, s in rad/s)
    a1, a2, a3 = fade(t, 4.6), fade(t, 5.4), fade(t, 6.2)
    x0 = 1200
    r.text(x0, 292, 'Lead (C1)', 30, RED, a1, 'semibold')
    r.text(x0, 370, r'$C_1(s) = 4.98\;\dfrac{s + 7.37}{s + 36.7}$', 34, FG, a1)
    r.text(x0, 470, 'Lead + notch (C2)', 30, BLUE, a2, 'semibold')
    r.text(x0, 548, r'$C_2(s) = 5.72\;\dfrac{s + 6.22}{s + 35.6}\;\times$', 34, FG, a2)
    r.text(x0 + 40, 636, r'$\dfrac{s^2 + 12.6\,s + 36354}{s^2 + 158\,s + 36354}$', 34, FG, a2)
    r.text(x0, 728, r'notch delay  $\tau \approx 2(\zeta_p - \zeta_z)/\omega_n$' +
           f' = {float(DS.tau_notch_ms):.1f} ms', 25, FG2, a3)
    r.text(x0, 770, 's in rad/s, tuned on the initial specimen', 21, FG3, a3)


# ------------------------------------------------------------------ S7 result (frequency)
def draw_result_freq(r, t):
    ax = freq_axes(r, *AXT, (-16, 16), [-15, -10, -5, 0, 5, 10, 15],
                   r'$\mathregular{|G\,H_{cl}|}$ (dB), $\mathregular{d_n \rightarrow d_m}$')
    e1, e2 = prog(t, 0.6, 1.4), prog(t, 2.3, 1.4)
    plot_line(ax, *partial(F, GH_DMG['c1'], e1), RED, LW_TF, dashes=(12, 5), z=3)
    plot_line(ax, *partial(F, GH_DMG['c2'], e2), BLUE, LW_TF, dashes=(12, 5), z=3.5)
    ap = fade(t, 4.0, d=0.5)
    (f1, p1), (f2, p2) = PEAK['c1'], PEAK['c2']
    if ap > 0:
        ax.plot([f1], [p1], 'o', ms=16 * PT, mfc=RED, mec=FG, mew=1.6 * PT, alpha=ap, zorder=6)
        ax.plot([f2], [p2], 'o', ms=16 * PT, mfc=BLUE, mec=FG, mew=1.6 * PT, alpha=ap, zorder=6)
        X, Y = r.to_px(ax, [f1, f2], [p1, p2])
        r.text(X[0] - 22, Y[0] + 8, f'peak {p1:.1f} dB', 28, RED, ap, 'semibold', ha='right')
        xa = X[1] + 120
        r.text(xa + 18, Y[1] + 42, f'peak {p2:.1f} dB', 28, BLUE, ap, 'semibold', ha='left')
        ed = prog(t, 4.7, 0.7)
        if ed > 0:
            r.line([X[0] + 14, xa + 14], [Y[0], Y[0]], FG3, 1.6, ed, ax=r.top, dashes=(4 * PT, 3 * PT))
            r.arrow([(xa, Y[0]), (xa, Y[1])], ed, FG, 3.0, 1.0, head=14, ax=r.top)
            r.text(xa + 18, (Y[0] + Y[1]) / 2 + 10, f'−{p1 - p2:.1f} dB', 28, FG, fade(t, 5.1), 'semibold')
    legend_row(r, 170, 190, [(RED, 'Lead (C1), damaged', fade(t, 0.6), (12, 5), None, LW_TF),
                             (BLUE, 'Lead + notch (C2), damaged', fade(t, 2.3), (12, 5), None, LW_TF)])
    chip(r, 1800, 192, 'Damaged specimen', AMBER, ha='right')


# ------------------------------------------------------------------ S8 result (time)
def draw_result_time(r, t):
    T_END = float(RUN['c2_damaged'].t[-1])
    l0, l1 = (0.0, T_END), (6.5, 9.0)
    ez = prog(t, 4.3, 1.2)
    ax = time_axes(r, zoom_lim(l0, l1, ez))
    td = lerp(0, T_END, prog(t, 0.6, 2.5))
    r2, r1 = RUN['c2_damaged'], RUN['c1_damaged']
    plot_line(ax, *run_until(r2, td, 'dn'), DES, LW_DES, dashes=DASH_DES, z=3)
    x1, y1 = run_until(r1, min(td, T_DIV), 'dm')
    plot_line(ax, x1, np.clip(y1, -5, 5), RED, LW_RUN, dashes=DASH_DMG, z=4)
    plot_line(ax, *run_until(r2, td, 'dm'), BLUE, LW_RUN, dashes=DASH_DMG, z=4.5)
    if td >= T_DIV:
        ax.plot([T_DIV], [float(np.clip(r1.dm[-1], -5, 5))], marker='X', ms=22 * PT, mfc=RED, mec=FG,
                mew=1.4 * PT, zorder=6)
    ac = fade(t, 3.2) * (1 - prog(t, 4.3, 0.5))
    if ac > 0:
        X, Y = r.to_px(ax, [T_END], [4.4])
        r.text(X[0] - 6, Y[0], 'Lead + notch (C2) completes the test', 28, BLUE, ac, 'semibold', ha='right')
    ab = fade(t, 3.5) * (1 - prog(t, 4.9, 0.6))
    if ab > 0:
        X, Y = r.to_px(ax, [6.5, 9.0], [5.3, -5.3])
        eb = prog(t, 3.5, 0.6)
        pts = [(X[0], Y[0]), (X[1], Y[0]), (X[1], Y[1]), (X[0], Y[1]), (X[0], Y[0])]
        r.arrow(pts, eb, FG, 2.2, ab, head=0.01, ax=r.top)
        r.text(X[1] + 10, Y[0] + 26, '6.5–9 s', 24, FG, ab * fade(t, 3.8), 'semibold')
    al = fade(t, 5.7)
    if al > 0:
        X, Y = r.to_px(ax, [T_DIV], [float(np.clip(r1.dm[-1], -5, 5))])
        r.text(X[0] + 26, Y[0] + 8, f'Lead (C1) diverges at {T_DIV:.1f} s', 28, RED, al, 'semibold')
    legend_row(r, 170, 190, [(DES, r'desired $\mathregular{d_n}$ (C2 test)', 1.0, DASH_DES, None, LW_DES),
                             (RED, 'Lead (C1)', 1.0, DASH_DMG, None, LW_RUN),
                             (BLUE, 'Lead + notch (C2)', 1.0, DASH_DMG, None, LW_RUN)])
    chip(r, 1800, 192, 'Damaged specimen', AMBER, ha='right')


# ------------------------------------------------------------------ S9 metrics: initial bars, damage, then damaged with initial ghosts
MET = [('J1', 'delay (ms)', 'J1_ms', 40, 10, '{:.2f}'), ('J2', 'RMS error (%)', 'J2_pct', 80, 20, '{:.1f}'),
       ('J3', 'peak error (%)', 'J3_pct', 80, 20, '{:.1f}'),
       ('NCF', 'numerical substructure loop', 'NCF_num', 0.5, 0.1, '{:.3f}')]
T_PANEL = [0.8 + 1.2 * k for k in range(4)]      # initial bars: J1 -> J2 -> J3 -> NCF, one panel at a time
T_J1_NOTE, T_NCF_LINE = 1.8, 5.4
T_MD = dict(chip=0.3, dmg=7.0, morph=8.2, collapse=10.0)


def bar_geo(k):
    x0 = 130 + k * 436
    left, right, top, base = x0 + 70, x0 + 362, 350, 800
    return left, right, top, base, [left + 0.32 * (right - left), left + 0.68 * (right - left)]


def draw_metrics(r, t):
    T, ok = T_MD, M.Stable[1].astype(bool)
    e_m, e_c = prog(t, T['morph'], 1.2), prog(t, T['collapse'], 0.9)
    for k, (name, sub, fld, vmax, step, fmt) in enumerate(MET):
        left, right, top, base, xc = bar_geo(k)
        sc = (base - top) / vmax
        cx = (left + right) / 2
        r.text(cx, 252, name, 38, FG, 1.0, 'semibold', ha='center')
        r.text(cx, 290, sub, 23, FG2, 1.0, ha='center')
        for v in np.arange(0, vmax + 1e-9, step):
            y = base - v * sc
            r.line([left, right], [y, y], GRID if v > 0 else FG3, 1.4 if v > 0 else 2.0, 1.0, z=1)
            r.text(left - 10, y + 8, f'{v:g}', 21, FG2, 1.0, ha='right')
        vals, g = getattr(M, fld), prog(t, T_PANEL[k], 0.8)
        for j, col in enumerate((RED, BLUE)):
            x, v0 = xc[j], vals[0, j]
            v = lerp(v0, vals[1, j], e_m) if ok[j] else v0 * (1 - e_c)
            ag = fade(t, T['morph'] if ok[j] else T['collapse'])      # initial ghost: faint fill, dashed top, label
            if ag > 0:
                y0 = base - v0 * sc
                r.rect(x - 32, y0, 64, v0 * sc, col, alpha=0.25 * ag, z=1.5)
                r.line([x - 32, x - 32, x + 32, x + 32], [base, y0, y0, base], FG, 1.5, 0.75 * ag, z=4,
                       dashes=(4 * PT, 3 * PT))
                gx, gy, ha = (x + 44, y0 + 8, 'left') if ok[j] else (x, y0 - 12, 'center')   # beside, or above if collapsed
                r.text(gx, gy, fmt.format(v0), 20, FG2, 0.85 * ag, ha=ha)
            hgt = v * sc * g
            r.rect(x - 32, base - hgt, 64, hgt, col, z=2)
            la = clamp(g * 3) * (1.0 if ok[j] else 1 - clamp(e_c * 4))
            r.text(x, base - hgt - 12, fmt.format(v * g), 24, FG, la, 'semibold', ha='center')
            r.text(x, 842, f'C{j + 1}', 26, col, 1.0, 'semibold', ha='center')
            if not ok[j]:
                r.text(x, base - 14, 'diverged', 30, RED, fade(t, T['collapse'] + 0.6), 'bold', ha='center',
                       va='bottom', rotation=90, zorder=5)
        if name == 'NCF':
            e = prog(t, T_NCF_LINE, 0.9)
            y = base - float(DS.ncf_min) * sc
            if e > 0:
                r.line([left, lerp(left, right, e)], [y, y], FG, 2.4, 1.0, z=4, dashes=(2.5 * PT, 3 * PT))
                r.text(right + 8, y + 8, f'{float(DS.ncf_min):.1f}', 22, FG, fade(t, T_NCF_LINE + 0.6))
        if name == 'J1':
            ab = fade(t, T_J1_NOTE)
            if ab > 0:
                yb = base - max(vals[0]) * sc - 52
                r.line([xc[0], xc[0], xc[1], xc[1]], [yb + 10, yb, yb, yb + 10], FG2, 2.0, ab, z=4)
                r.text(xc[0] - 40, yb - 12, f'1 sample apart ({1000 * float(DS.dt):.2f} ms)', 21, FG2, ab)
    w1 = text_width('Lead (C1)', 25) + 114
    w2 = text_width('Lead + notch (C2)', 25) + 114
    legend_row(r, 960 - (w1 + w2 - 44) / 2, 172, [(RED, 'Lead (C1)', 1.0, None, 'square', 0),
                                                 (BLUE, 'Lead + notch (C2)', 1.0, None, 'square', 0)])
    # specimen badge: initial -> damaged, with a short amber glow (no shake)
    chip(r, 1800, 192, 'Initial specimen', HCL, fade(t, T['chip']) * (1 - prog(t, T['dmg'], 0.5)), ha='right')
    chip(r, 1800, 192, 'Damaged specimen', AMBER, prog(t, T['dmg'] + 0.4, 0.6), ha='right')
    fl = 0.07 * prog(t, T['dmg'], 0.3) * (1 - prog(t, T['dmg'] + 0.3, 0.9))
    r.rect(0, 0, W, H, AMBER, alpha=fl, z=0)


# ------------------------------------------------------------------ S6 compensated loop (C1 | C2 side by side)
_c0 = next(l for l in (ASSETS.parents[1] / 'md' / 'results_table.md').read_text(encoding='utf-8').splitlines()
           if l.startswith('| C0 | initial |')).split('|')
C0_J1, C0_NCF = float(_c0[3]), float(_c0[7])      # H_cl alone (C0), initial specimen: md/results_table.md
T_CL = dict(h=0.6, box=2.4, g=6.0, x=10.2, morph=10.8, cnt=12.6, dmg=16.2, hdmg=16.9, leg=18.3,
            ghdmg=19.0, peak=20.5, div=21.4, count=22.3)
AXCL = {'c1': (190, 240, 730, 430), 'c2': (1070, 240, 730, 430)}
HLAB, GHLAB = r'$\mathregular{H_{cl}}$', r'$\mathregular{G\,H_{cl}}$'


def readout(r, x, w, tags, vals, a=1.0):
    """Box under a panel: case tag, then delay J1 and NCF; tags = (text, alpha), vals = (line, text, color, alpha)."""
    if a <= 0.004:
        return
    r.box(x, 764, w, 140, fc=PANEL, ec=EDGE, lw=1.6 * PT, alpha=a, r=14, ax=r.top, z=1)
    for s, al in tags:
        r.text(x + 24, 801, s, 23, FG, a * al, 'semibold')
    r.line([x + 24, x + w - 24], [817, 817], EDGE, 1.2, a, ax=r.top, z=2)
    for i, lab in enumerate(('delay J1', 'numerical substructure loop NCF')):
        r.text(x + 24, 852 + 36 * i, lab, 25, FG2, a)
    for i, s, col, al in vals:
        r.text(x + w - 24, 852 + 36 * i, s, 27, col, a * al, 'semibold', ha='right')


def draw_comp_loop(r, t):
    T = T_CL
    h7, h5 = db(D['H_cl_initial']), db(D['H_cl_damaged'])
    e_h, e_g, e_m, e_n, e_hd, e_d = (prog(t, T[k], 1.2) for k in ('h', 'g', 'morph', 'cnt', 'hdmg', 'ghdmg'))
    swap = lambda t0: (1 - prog(t, t0, 0.5), prog(t, t0 + 0.4, 0.6))     # old out, new in
    i5 = np.argmin(abs(F - 5.0))
    for j, (name, col) in enumerate((('Lead (C1)', RED), ('Lead + notch (C2)', BLUE))):
        key = f'c{j + 1}'
        x, y, w, h = AXCL[key]
        ax = freq_axes(r, x, y, w, h, (-32, 24), [-30, -20, -10, 0, 10, 20], 'Magnitude (dB)' if j == 0 else '')
        r.text(x, 200, name, 30, col, 1.0, 'semibold')
        g, gh7, gh5 = db(D['G_' + key]), db(D[f'GH_{key}_initial']), db(D[f'GH_{key}_damaged'])
        ghost = lerp(1.0, 0.25, e_m)
        hc = lerp(h7, h5, e_hd)                       # H_cl ghost: initial (solid) -> damaged (dashed)
        plot_line(ax, *partial(F, hc, e_h), HCL, LW_TF, ghost * (1 - e_hd))
        plot_line(ax, F, hc, HCL, LW_TF, ghost * e_hd, dashes=DASH_DMG)
        plot_line(ax, *partial(F, g, e_g), col, 2.4, ghost, z=3.2)
        if e_m < 1:          # product = sum in dB: H_cl and G both morph into G H_cl
            plot_line(ax, F, lerp(h7, gh7, e_m), mix(HCL, col, e_m), LW_TF, clamp(e_m * 50), z=3.5)
            plot_line(ax, F, lerp(g, gh7, e_m), col, lerp(2.4, LW_TF, e_m), clamp(e_m * 50), z=3.5)
        else:                # initial stays solid, damaged copy morphs away dashed
            plot_line(ax, F, gh7, col, LW_TF, lerp(1, 0.45, e_d), z=3.5)
            plot_line(ax, F, lerp(gh7, gh5, e_d), col, LW_TF, clamp(e_d * 50), dashes=DASH_DMG, z=3.6)
        # direct labels at 5 Hz: G above, x between, H_cl below; then G H_cl; legend once damage enters
        X, Y = r.to_px(ax, [5.0] * 4, [g[i5] + 2.5, hc[i5] - 6.5, 0.5 * (g[i5] + h7[i5]), gh7[i5] + 3.5])
        a_lab = lerp(1.0, 0.45, e_m)
        r.text(X[0], Y[0], 'G', 30, col, fade(t, T['g'] + 0.9) * a_lab, 'semibold', ha='center')
        r.text(X[1], Y[1], HLAB, 30, HCL, fade(t, T['h'] + 0.9) * a_lab, 'semibold', ha='center')
        r.text(X[2], Y[2], '×', 44, FG, fade(t, T['x']) * (1 - prog(t, T['morph'], 0.6)), 'semibold', ha='center',
               va='center')
        out_l, in_l = swap(T['leg'])
        r.text(X[3], Y[3], GHLAB, 30, col, fade(t, T['morph'] + 1.0) * out_l, 'semibold', ha='center')
        if in_l > 0:
            X0, Y0 = r.to_px(ax, [0.5, 0.5], [-21.5, -27.5])
            for k, (lab, al, ds) in enumerate(((' initial', 0.45, None), (' damaged', 1.0, DASH_DMG))):
                kw = {} if ds is None else {'dashes': (ds[0] * PT, ds[1] * PT)}
                r.top.plot([X0[0] + 24, X0[0] + 80], [Y0[k] - 9] * 2, color=col, lw=LW_TF * PT, alpha=in_l * al, **kw)
                r.text(X0[0] + 94, Y0[k], GHLAB + lab, 26, FG, in_l)
        ap = fade(t, T['peak'])
        if ap > 0:
            fk, pk = PEAK[key]
            ax.plot([fk], [pk], 'o', ms=14 * PT, mfc=col, mec=FG, mew=1.4 * PT, alpha=ap, zorder=6)
            Xp, Yp = r.to_px(ax, [fk, fk], [pk, 19.0])
            r.line([Xp[0]] * 2, [Yp[1] + 9, Yp[0] - 11], col, 1.6, ap, ax=r.top)
            r.text(Xp[0], Yp[1], f'peak {pk:.1f} dB', 25, col, ap, 'semibold', ha='center')
        # readouts: C0 (H_cl alone) -> G H_cl initial -> damaged (metrics struct, as the bar chart)
        jv, nv = lerp(C0_J1, M.J1_ms[0, j], e_n), lerp(C0_NCF, M.NCF_num[0, j], e_n)
        ok = bool(M.Stable[1, j])
        a0, a1 = swap(T['cnt'])
        b0, b1 = swap(T['count' if ok else 'div'])
        tags = [(f'{HLAB} alone (C0), initial specimen', a0), (f'{GHLAB}, initial specimen', a1 * b0),
                (f'{GHLAB}, damaged specimen', b1)]
        if ok:
            e_c = prog(t, T['count'], 1.2)
            vals = [(0, f'{lerp(jv, M.J1_ms[1, j], e_c):.2f} ms', FG, 1), (1, f'{lerp(nv, M.NCF_num[1, j], e_c):.3f}', FG, 1)]
        else:
            vals = [(0, f'{jv:.2f} ms', FG, b0), (1, f'{nv:.3f}', FG, b0), (0, 'diverged', RED, b1), (1, 'diverged', RED, b1)]
        readout(r, x, w, tags, vals, fade(t, T['box']))
    chip(r, 1800, 192, 'Damaged specimen', AMBER, fade(t, T['dmg']), ha='right')


# ------------------------------------------------------------------ timeline
SCENES = [
    Scene('title', 5.0, '', None, draw_title, [], [(0.4, 'swell')], fade_in=0.01),
    Scene('setup', 16.4, 'Hybrid simulation', 0, draw_setup,
          [(2.6, 10.0, 'Two loops: outer controller loop inside the numerical substructure loop'),
           (10.0, 16.4, 'The delay compensator is tuned on the initial specimen and kept constant')],
          [(0.0, 'whoosh')] + [(T_SU[k], 'pop') for k in BLK] +
          [(T_SU['out'], 'draw'), (T_SU['odot'], 'pulse'), (T_SU['box'], 'draw'), (T_SU['nsl'], 'draw'),
           (T_SU['ndot'], 'pulse'), (T_SU['lock'], 'tick')]),
    Scene('problem', 12.5, 'The problem', 1, draw_problem,
          [(1.8, 6.4, 'Anchorage damage softens the column specimen'),
           (6.4, 12.5, 'Damage amplifies the loop where the lead has its largest gain')],
          [(0.0, 'whoosh'), (2.4, 'crack'), (3.9, 'swell_low'), (6.8, 'draw')]),
    Scene('consequence', 10.0, 'Consequence', 2, draw_consequence,
          [(3.2, 10.0, 'Lead alone diverges on the damaged specimen')],
          [(0.0, 'whoosh'), (2.6, 'zoom'), (3.8, 'rise'), (6.8, 'impact')]),
    Scene('idea', 12.5, 'The idea: lead + notch', 3, draw_idea,
          [(1.0, 6.8, 'A notch cuts gain where damage amplifies the loop'),
           (6.8, 12.5, 'C2 lead re-tuned to keep the same initial delay')],
          [(0.0, 'whoosh'), (0.8, 'tick'), (1.8, 'notch'), (4.0, 'tick'), (4.6, 'pop'), (5.4, 'pop')]),
    Scene('compensated_loop', 25.0, 'Compensator × outer loop', 4, draw_comp_loop,
          [(0.4, 5.8, f'Outer loop alone: {C0_J1:.1f} ms delay on the initial specimen'),
           (5.8, 10.0, 'Each side adds its compensator G'),
           (10.0, 16.0, r'G × $\mathregular{H_{cl}}$: about 31 ms delay on both sides'),
           (16.0, 25.0, 'After damage: lead diverges, lead + notch stays stable')],
          [(0.0, 'whoosh'), (T_CL['h'], 'draw'), (T_CL['box'], 'tick'), (T_CL['g'], 'draw'), (T_CL['x'], 'pop'),
           (T_CL['morph'], 'draw'), (T_CL['cnt'], 'ticks'), (T_CL['dmg'], 'crack'), (T_CL['ghdmg'], 'swell_low'),
           (T_CL['peak'], 'tick'), (T_CL['div'], 'thud'), (T_CL['count'], 'ticks')]),
    Scene('result_frequency', 7.5, 'Result in frequency', 5, draw_result_freq,
          [(0.9, 7.5, 'Lead + notch lowers the damaged peak gain')],
          [(0.0, 'whoosh'), (0.6, 'draw'), (2.3, 'draw'), (4.0, 'tick'), (4.7, 'down')]),
    Scene('result_time', 10.0, 'Result in time', 5, draw_result_time,
          [(0.9, 10.0, 'Same damaged test: lead + notch stays stable to the end')],
          [(0.0, 'whoosh'), (0.6, 'draw'), (3.1, 'chime'), (4.3, 'zoom')]),
    Scene('metrics', 15.0, 'Metrics', 5, draw_metrics,
          [(0.6, 6.8, 'Initial specimen: both designs have about 31 ms delay'),
           (6.8, 15.0, 'After damage, only lead + notch completes the test')],
          [(0.0, 'whoosh'), (T_J1_NOTE, 'tick'), (T_NCF_LINE, 'draw'), (T_MD['dmg'], 'crack'),
           (T_MD['morph'], 'ticks'), (T_MD['collapse'] + 0.6, 'thud')] + [(tk, 'ticks') for tk in T_PANEL]),
    Scene('end', 3.5, '', None, lambda r, t: draw_title(r, 10.0), [], [], fade_in=0.8, fade_out=1.2),
]
# on-screen text items of the last scenes, checked with the caption rule (t0, t1 local)
EXTRA_TEXT = {'title': [(0.2, 5.0, 'Lead–notch delay compensation for degrading specimens')]}
