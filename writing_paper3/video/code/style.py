"""Shared look, easing and drawing primitives for the Paper 3 video (1920x1080, dark).

All stage coordinates are pixels with y pointing down. Font sizes are given in px
(em height at 1080p) and converted to points for matplotlib (dpi 100).
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties, fontManager
from matplotlib.patches import FancyBboxPatch, Rectangle, Polygon, Circle

W, H, FPS = 1920, 1080, 30
PT = 72 / 100                      # px -> pt at dpi 100
HEADER_H = 118                     # rows above this are the persistent header (not faded)

# dark palette
BG = '#0E1116'
FG = '#E8ECF1'        # primary text
FG2 = '#A3ADBA'       # secondary text
FG3 = '#5C6675'       # spines, tertiary
GRID = '#1D232D'
PANEL = '#151B24'
EDGE = '#3A4452'
RED = '#E5533C'       # Lead (C1)
BLUE = '#2FA9DC'      # Lead + notch (C2)
DES = '#E8ECF1'       # desired displacement (thick dashed)
HCL = '#C3CAD4'       # H_cl alone
AMBER = '#F2B134'     # damage
GREEN = '#39BF5E'     # outer controller loop
PURPLE = '#B36CC6'    # numerical substructure loop (force), dark-mode tint of #74058A

FONTS = {'light': 'segoeuil.ttf', 'semilight': 'segoeuisl.ttf', 'regular': 'segoeui.ttf',
         'semibold': 'seguisb.ttf', 'bold': 'segoeuib.ttf', 'italic': 'segoeuii.ttf'}
for f in FONTS.values():
    fontManager.addfont('C:/Windows/Fonts/' + f)
plt.rcParams.update({'font.family': 'Segoe UI', 'mathtext.fontset': 'custom', 'mathtext.rm': 'Segoe UI',
                     'mathtext.it': 'Segoe UI:italic', 'mathtext.bf': 'Segoe UI:bold',
                     'axes.unicode_minus': True, 'lines.scale_dashes': False, 'path.simplify': True,
                     'lines.solid_capstyle': 'round', 'lines.dash_capstyle': 'butt'})


def fp(weight='regular', px=32):
    p = FontProperties(fname='C:/Windows/Fonts/' + FONTS[weight])
    p.set_size(px * PT)
    return p


# ---------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0):
    return min(max(x, a), b)


def ease(x):
    """ease-in-out cubic on [0, 1]."""
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def prog(t, t0, dur):
    return ease((t - t0) / dur)


def lerp(a, b, e):
    return a + (b - a) * e


def fade(t, t0, t1=None, d=0.6):
    """Alpha that eases in at t0 (over d) and out ending at t1."""
    a = ease((t - t0) / d)
    if t1 is not None:
        a *= 1 - ease((t - (t1 - d)) / d)
    return a


def mix(c1, c2, e):
    a, b = np.array(matplotlib.colors.to_rgb(c1)), np.array(matplotlib.colors.to_rgb(c2))
    return tuple(a + (b - a) * e)


def partial(x, y, e):
    """First fraction e of a polyline (by index), with the tip interpolated."""
    n = len(x)
    if e >= 1 or n < 2:
        return np.asarray(x), np.asarray(y)
    k = max(e, 0) * (n - 1)
    i = int(k)
    fr = k - i
    xs = np.r_[x[:i + 1], x[i] + (x[i + 1] - x[i]) * fr]
    ys = np.r_[y[:i + 1], y[i] + (y[i + 1] - y[i]) * fr]
    return xs, ys


# ---------------------------------------------------------------- renderer
class Renderer:
    def __init__(self):
        self.fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor=BG)

    def begin(self):
        self.fig.clf()
        self.bg = self._stage(0)
        self.top = self._stage(10)

    def _stage(self, z):
        ax = self.fig.add_axes([0, 0, 1, 1], zorder=z)
        ax.set_xlim(0, W)
        ax.set_ylim(H, 0)
        ax.axis('off')
        ax.patch.set_alpha(0)
        return ax

    def render(self):
        self.fig.canvas.draw()
        return np.asarray(self.fig.canvas.buffer_rgba())[..., :3].copy()

    # ---- text and shapes on the stage (pixels, y down)
    def text(self, x, y, s, px=32, color=FG, alpha=1.0, weight='regular', ha='left', va='baseline',
             ax=None, **kw):
        if alpha <= 0.004:
            return None
        return (ax or self.top).text(x, y, s, fontproperties=fp(weight, px), color=color, alpha=alpha,
                                     ha=ha, va=va, **kw)

    def box(self, x, y, w, h, fc=PANEL, ec=EDGE, lw=2.0, alpha=1.0, r=16, ax=None, z=1):
        if alpha <= 0.004:
            return None
        p = FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec,
                           lw=lw, alpha=alpha, zorder=z)
        (ax or self.bg).add_patch(p)
        return p

    def rect(self, x, y, w, h, fc, ec='none', lw=0, alpha=1.0, ax=None, z=1):
        if alpha <= 0.004:
            return None
        p = Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw, alpha=alpha, zorder=z)
        (ax or self.bg).add_patch(p)
        return p

    def poly(self, pts, fc, ec='none', lw=0, alpha=1.0, ax=None, z=2):
        if alpha <= 0.004:
            return None
        p = Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw, alpha=alpha, zorder=z)
        (ax or self.bg).add_patch(p)
        return p

    def circle(self, x, y, r, fc, ec='none', lw=0, alpha=1.0, ax=None, z=3):
        if alpha <= 0.004:
            return None
        p = Circle((x, y), r, fc=fc, ec=ec, lw=lw, alpha=alpha, zorder=z)
        (ax or self.top).add_patch(p)
        return p

    def line(self, xs, ys, color, lw=3.0, alpha=1.0, ax=None, z=2, glow=0.0, **kw):
        """Polyline in px; lw in px. Optional soft glow underneath."""
        if alpha <= 0.004:
            return
        ax = ax or self.bg
        if glow > 0:
            for k, a in ((5.0, 0.05), (3.2, 0.09), (2.0, 0.16)):
                ax.plot(xs, ys, color=color, lw=lw * k * PT, alpha=a * glow * alpha, zorder=z,
                        solid_capstyle='round')
        ax.plot(xs, ys, color=color, lw=lw * PT, alpha=alpha, zorder=z, **kw)

    def arrow(self, pts, e, color=FG2, lw=3.0, alpha=1.0, head=16, ax=None, z=2):
        """Polyline arrow drawn on to fraction e of its length, head at the tip."""
        if e <= 0 or alpha <= 0.004:
            return
        pts = np.asarray(pts, float)
        seg = np.hypot(*np.diff(pts, axis=0).T)
        L = seg.sum() * e
        cum = np.r_[0, np.cumsum(seg)]
        i = min(np.searchsorted(cum, L) - 1, len(seg) - 1)
        i = max(i, 0)
        tip = pts[i] + (pts[i + 1] - pts[i]) * ((L - cum[i]) / seg[i])
        d = (pts[i + 1] - pts[i]) / seg[i]
        base = tip - d * head * 0.9
        path = np.vstack([pts[:i + 1], base])
        self.line(path[:, 0], path[:, 1], color, lw, alpha, ax, z)
        nrm = np.array([-d[1], d[0]])
        self.poly([tip + d * 2, base + nrm * head * 0.5, base - nrm * head * 0.5], color, alpha=alpha,
                  ax=ax, z=z + 1)

    # ---- data axes
    def axes(self, x, y, w, h, xlim, ylim, xlog=False, xlabel='', ylabel='', xticks=None, yticks=None,
             xticklabels=None, yticklabels=None, minor=True):
        ax = self.fig.add_axes([x / W, 1 - (y + h) / H, w / W, h / H], zorder=2)
        ax.set_facecolor('none')
        if xlog:
            ax.set_xscale('log')
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)
        for s in ('top', 'right'):
            ax.spines[s].set_visible(False)
        for s in ('left', 'bottom'):
            ax.spines[s].set_color(FG3)
            ax.spines[s].set_linewidth(1.6 * PT)
        ax.tick_params(colors=FG2, labelsize=24 * PT, length=7 * PT, width=1.4 * PT, pad=8 * PT)
        ax.tick_params(which='minor', length=4 * PT, width=1.0 * PT, colors=FG3)
        if xticks is not None:
            ax.set_xticks(xticks)
            if xticklabels is not None:
                ax.set_xticklabels(xticklabels)
        if yticks is not None:
            ax.set_yticks(yticks)
            if yticklabels is not None:
                ax.set_yticklabels(yticklabels)
        if xlog and not minor:
            ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
        for lab in ax.get_xticklabels() + ax.get_yticklabels():
            lab.set_fontproperties(fp('regular', 24))
        ax.grid(True, which='major', color=GRID, lw=1.3 * PT, zorder=0)
        ax.set_axisbelow(True)
        if xlabel:
            ax.set_xlabel(xlabel, fontproperties=fp('regular', 27), color=FG2, labelpad=10 * PT)
        if ylabel:
            ax.set_ylabel(ylabel, fontproperties=fp('regular', 27), color=FG2, labelpad=12 * PT)
        return ax

    def to_px(self, ax, x, y):
        """Data coordinates of ax -> stage px (y down)."""
        X, Y = ax.transData.transform(np.c_[np.atleast_1d(x), np.atleast_1d(y)]).T
        return X, H - Y


def plot_line(ax, x, y, color, lw=3.0, alpha=1.0, glow=0.0, dashes=None, z=3):
    """Data-space line, lw in px, optional dashes (on, off) in px and glow."""
    if alpha <= 0.004 or len(x) < 2:
        return
    if glow > 0:
        for k, a in ((5.0, 0.05), (3.2, 0.09), (2.0, 0.16)):
            ax.plot(x, y, color=color, lw=lw * k * PT, alpha=a * glow * alpha, zorder=z - 0.5)
    kw = {} if dashes is None else {'dashes': (dashes[0] * PT, dashes[1] * PT)}
    ax.plot(x, y, color=color, lw=lw * PT, alpha=alpha, zorder=z, **kw)


def key_line(r, x, y, color, label, alpha=1.0, dashes=None, lw=3.5, px=26, marker=None):
    """Legend entry on the stage: line sample (56 px) + label. Returns end x."""
    end = x + 70 + text_width(label, px) + 44
    if alpha <= 0.004:
        return end
    if marker == 'dot':
        r.circle(x + 28, y - 9, 7, color, alpha=alpha)
    elif marker == 'square':
        r.rect(x + 12, y - 25, 32, 32, color, alpha=alpha, ax=r.top)
    else:
        kw = {} if dashes is None else {'dashes': (dashes[0] * PT, dashes[1] * PT)}
        r.top.plot([x, x + 56], [y - 9, y - 9], color=color, lw=lw * PT, alpha=alpha, **kw)
    r.text(x + 70, y, label, px, FG, alpha, 'regular')
    return end


_pil_cache = {}


def text_width(s, px, weight='regular'):
    """Approximate rendered width in px (PIL, same font file)."""
    from PIL import ImageFont
    import re
    key = (weight, px)
    if key not in _pil_cache:
        _pil_cache[key] = ImageFont.truetype('C:/Windows/Fonts/' + FONTS[weight], px)
    plain = re.sub(r'\\mathregular\{|\\,|[$_{}]', '', s).replace('\\rightarrow', '→')
    return _pil_cache[key].getlength(plain)
