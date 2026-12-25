"""Paper 2 Figure 8: vector frame with SI dimensions and the Blender render inset (build_setup_render.py).
Run: python make_fig8.py  -> writes ../../fig_hs_substructuring.svg (writing/figures)."""
import base64, io, math, os, sys
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
here = os.path.dirname(os.path.abspath(__file__))

# render inset: our Blender render (build_setup_render.py), cropped to its content
variant = sys.argv[1] if len(sys.argv) > 1 else 'blue'
im = Image.open(os.path.join(here, 'output', f'setup_{variant}_transparent.png')).convert('RGBA')
x0b, y0b, x1b, y1b = im.getchannel('A').point(lambda a: 255 if a > 8 else 0).getbbox()
pad = 80
crop = im.crop((max(x0b - pad, 0), max(y0b - pad, 0), min(x1b + pad, im.width), min(y1b + pad, im.height)))
bg = Image.new('RGBA', crop.size, 'white'); bg.alpha_composite(crop); crop = bg.convert('RGB')
out = os.path.join(here, 'output'); tag = f'_{variant}'
crop.save(os.path.join(out, f'fig8_render{tag}.jpg'), quality=92)
small = crop.copy(); small.thumbnail((1400, 1400)); small.save(os.path.join(out, f'fig8_render{tag}_preview.jpg'), quality=88)
W, H = crop.size

red, blue, gray = '#007CA8', '#000000', '#555555'   # red: specimen accent (palette blue), blue: floor DOF arrows
s = 62                      # px per m
x0, yg = 125, 500            # left column, ground line
b, h, hs = 3.0, 2.1, 1.0    # bay, story, specimen height (m)
X = [x0 + j * b * s for j in range(4)]
Y = [yg - i * h * s for i in range(4)]
ys = yg - hs * s
iw = 520; ih = round(iw * H / W)            # inset size
ix, iy = 790, 120

def spring(x):  # rotational base spring and ground
    r = 9
    return (f'<circle cx="{x}" cy="{yg}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.4"/>'
            f'<path d="M{x},{yg} m-4,0 a4,4 0 1 1 4,4" fill="none" stroke="currentColor" stroke-width="1.2"/>'
            f'<line x1="{x-14}" y1="{yg+r+3}" x2="{x+14}" y2="{yg+r+3}" stroke="currentColor" stroke-width="1.4"/>'
            + ''.join(f'<line x1="{x-14+k*7}" y1="{yg+r+3}" x2="{x-19+k*7}" y2="{yg+r+9}" stroke="currentColor" stroke-width="0.9"/>' for k in range(5)))

def dim_h(xa, xb, y, t):
    return (f'<line x1="{xa}" y1="{y}" x2="{xb}" y2="{y}" stroke="{gray}" stroke-width="0.9" marker-start="url(#ar)" marker-end="url(#ar)"/>'
            f'<text x="{(xa+xb)/2}" y="{y-7}" text-anchor="middle" fill="{gray}" font-size="23">{t}</text>')

def dim_v(x, ya, yb, t, anchor='end', dx=-6):
    return (f'<line x1="{x}" y1="{ya}" x2="{x}" y2="{yb}" stroke="{gray}" stroke-width="0.9" marker-start="url(#ar)" marker-end="url(#ar)"/>'
            f'<text x="{x+dx}" y="{(ya+yb)/2+5}" text-anchor="{anchor}" fill="{gray}" font-size="23">{t}</text>')

def svg(href):
    g = []
    g.append(f'<g stroke="currentColor" color="#000">')
    for j, x in enumerate(X):  # columns, the specimen part of the right exterior column in red
        g.append(f'<line x1="{x}" y1="{yg}" x2="{x}" y2="{Y[3]}" stroke-width="2"/>' if j < 3 else
                 f'<line x1="{x}" y1="{ys}" x2="{x}" y2="{Y[3]}" stroke-width="2"/>')
    for i in range(1, 4):
        g.append(f'<line x1="{X[0]}" y1="{Y[i]}" x2="{X[3]}" y2="{Y[i]}" stroke-width="3.2"/>')
    g.append('</g>')
    g.append(f'<line x1="{X[3]}" y1="{yg}" x2="{X[3]}" y2="{ys}" stroke="{red}" stroke-width="3.4"/>')
    g += [f'<g color="#000">{spring(x)}</g>' for x in X[:3]] + [f'<g color="{red}">{spring(X[3])}</g>']
    for i in range(1, 4):  # floor DOFs
        xm = (X[1] + X[2]) / 2
        g.append(f'<line x1="{xm-28}" y1="{Y[i]-14}" x2="{xm+30}" y2="{Y[i]-14}" stroke="{blue}" stroke-width="1.6" marker-end="url(#arb)"/>'
                 f'<text x="{xm-30}" y="{Y[i]-20}" fill="{blue}" font-size="27" font-style="italic" text-anchor="end">x<tspan font-size="18" dy="6" font-style="normal">{i}</tspan></text>')
    # joint rotational DOFs: CCW 3/4-circle arrows around each joint, head centred on the upper-right diagonal,
    # theta_1..theta_12 bottom-to-top, left-to-right
    R, L = 22, 11.2                                    # circle radius, head length = width (matches #arb)
    hd = math.degrees(2 * math.asin(L / 2 / R))        # head span on the circle (deg)
    a1 = -45 - hd / 2; a0, ab = a1 + 270, a1 + hd      # screen angles of tip, start, head base; CCW = decreasing
    for i in range(1, 4):
        for j, x in enumerate(X):
            y, k, rgt = Y[i], 4 * (i - 1) + j + 1, j < 2   # labels: lower-right for the left two columns, lower-left for the right two
            P = lambda a, r=R: (x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)))
            (sx, sy), (ex, ey), (tx, ty), (bx, by) = P(a0), P(ab - 2), P(a1), P(ab)
            ux, uy = (tx - bx) / L, (ty - by) / L
            g.append(f'<path d="M{sx:.2f},{sy:.2f} A{R},{R} 0 1 0 {ex:.2f},{ey:.2f}" fill="none" stroke="{blue}" stroke-width="1.6"/>'
                     f'<path d="M{tx:.2f},{ty:.2f} L{bx - uy*L/2:.2f},{by + ux*L/2:.2f} L{bx + uy*L/2:.2f},{by - ux*L/2:.2f} z" fill="{blue}"/>'
                     f'<text x="{x + 28 if rgt else x - 28}" y="{y + 46}" fill="{blue}" font-size="27" font-style="italic" '
                     f'text-anchor="{"start" if rgt else "end"}">θ<tspan font-size="18" dy="6" font-style="normal">{k}</tspan></text>')
    g.append(''.join(dim_h(X[j], X[j+1], yg + 38, '3 m') for j in range(3)))
    g.append(''.join(dim_v(X[0] - 34, Y[i], Y[i+1], '2.1 m') for i in range(3)))
    g.append(dim_v(X[3] + 30, yg, ys, '1 m', 'start', 7))
    # ground acceleration
    g.append(f'<line x1="{X[0]}" y1="{yg+70}" x2="{X[0]+70}" y2="{yg+70}" stroke="#000" stroke-width="1.6" marker-end="url(#ark)"/>'
             f'<text x="{X[0]-6}" y="{yg+76}" text-anchor="end" font-size="26" font-style="italic">a<tspan font-size="18" dy="6" font-style="normal">g</tspan></text>')
    # callout box, zoom lines and inset
    bx0, bx1, by0, by1 = X[3] - 22, X[3] + 22, ys - 12, yg + 20
    g.append(f'<rect x="{bx0}" y="{by0}" width="{bx1-bx0}" height="{by1-by0}" fill="none" stroke="{red}" stroke-width="1.6" stroke-dasharray="6 4"/>'
             f'<line x1="{bx1}" y1="{by0}" x2="{ix}" y2="{iy}" stroke="{red}" stroke-width="1.2" stroke-dasharray="6 4"/>'
             f'<line x1="{bx1}" y1="{by1}" x2="{ix}" y2="{iy+ih}" stroke="{red}" stroke-width="1.2" stroke-dasharray="6 4"/>')
    if href:
        g.append(f'<image x="{ix}" y="{iy}" width="{iw}" height="{ih}" href="{href}" preserveAspectRatio="xMidYMid meet"/>')
    g.append(f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" fill="none" stroke="{red}" stroke-width="1.6" stroke-dasharray="6 4"/>')
    lx, ly = X[0], Y[3] - 58   # legend: black numerical, blue physical
    g.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+44}" y2="{ly}" stroke="#000" stroke-width="3"/>'
             f'<text x="{lx+54}" y="{ly+8}" font-size="24">Numerical substructure</text>'
             f'<line x1="{lx+330}" y1="{ly}" x2="{lx+374}" y2="{ly}" stroke="{red}" stroke-width="3.4"/>'
             f'<text x="{lx+384}" y="{ly+8}" font-size="24">Physical substructure</text>'
             f'<text x="{ix+iw/2}" y="{iy-12}" text-anchor="middle" font-size="24" fill="{red}">Experimental setup of Section 2.1</text>')
    defs = ('<defs>'
            f'<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9" fill="none" stroke="{gray}" stroke-width="1.4"/></marker>'
            f'<marker id="arb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{blue}"/></marker>'
            '<marker id="ark" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker>'
            '</defs>')
    vw, vh = ix + iw + 15, yg + 95
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {vw} {vh}" '
            f'font-family="Times New Roman, Times, serif"><rect width="{vw}" height="{vh}" fill="#fff"/>{defs}{"".join(g)}</svg>')

data = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(out, f'fig8_render{tag}.jpg'), 'rb').read()).decode()
open(os.path.join(here, '..', '..', 'fig_hs_substructuring.svg'), 'w', encoding='utf-8').write(svg(data))   # writing/figures
open(os.path.join(out, 'fig8_frame_only.svg'), 'w', encoding='utf-8').write(svg(None))
print('render', W, H, 'svg MB', round(os.path.getsize(os.path.join(here, '..', '..', 'fig_hs_substructuring.svg')) / 1e6, 1),
      'inset', ix, iy, iw, ih, 'viewBox', ix + iw + 15, yg + 95)
sm = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(out, f'fig8_render{tag}_preview.jpg'), 'rb').read()).decode()
open(os.path.join(out, f'fig8_preview{tag}.svg'), 'w', encoding='utf-8').write(svg(sm))
print('preview svg KB', round(os.path.getsize(os.path.join(out, f'fig8_preview{tag}.svg')) / 1e3))
