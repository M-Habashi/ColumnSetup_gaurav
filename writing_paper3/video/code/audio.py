"""Synthesized soundtrack: quiet ambient pad + sound effects at scene event times.
All sounds are generated with numpy/scipy (48 kHz stereo). No samples, no voice."""
import numpy as np
import soundfile as sf
from scipy import signal

SR = 48000
RNG = np.random.default_rng(7)


def db2a(d):
    return 10 ** (d / 20)


def tt(dur):
    return np.arange(int(dur * SR)) / SR


def edge(x, ms=4.0):
    """Raised-cosine fade at both ends (no clicks)."""
    n = min(int(ms * SR / 1000), len(x) // 2)
    if n > 0:
        w = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, n))
        x[:n] *= w[:, None] if x.ndim == 2 else w
        x[-n:] *= w[::-1, None] if x.ndim == 2 else w[::-1]
    return x


def norm(x, peak_db):
    return x / (np.abs(x).max() + 1e-12) * db2a(peak_db)


def lp(x, fc, order=2):
    return signal.sosfilt(signal.butter(order, fc, 'low', fs=SR, output='sos'), x, axis=0)


def hp(x, fc, order=2):
    return signal.sosfilt(signal.butter(order, fc, 'high', fs=SR, output='sos'), x, axis=0)


def bp(x, f1, f2, order=2):
    return signal.sosfilt(signal.butter(order, [f1, f2], 'band', fs=SR, output='sos'), x, axis=0)


def glide(f0, f1, dur):
    """Phase of an exponential frequency glide."""
    t = tt(dur)
    f = f0 * (f1 / f0) ** (t / dur)
    return 2 * np.pi * np.cumsum(f) / SR


def stereo(x, pan=0.0):
    """Equal-power pan, pan in [-1, 1] (scalar or array)."""
    th = (np.asarray(pan) + 1) * np.pi / 4
    return np.stack([x * np.cos(th), x * np.sin(th)], axis=1)


def sweep_noise(dur, f0, f1, q=1.6):
    """Noise through a band whose center glides f0 -> f1 (STFT-domain)."""
    n = int(dur * SR)
    x = RNG.standard_normal(n + 2048)
    f, t, Z = signal.stft(x, SR, nperseg=1024)
    fc = f0 * (f1 / f0) ** np.clip(t / dur, 0, 1)
    G = np.exp(-0.5 * (np.log((f[:, None] + 1) / fc[None, :]) * q / np.log(2)) ** 2 * 4)
    _, y = signal.istft(Z * G, SR, nperseg=1024)
    return y[:n]


def bell(f, dur, decay, partials=((1, 1.0), (2.76, 0.32), (5.4, 0.12), (8.9, 0.04))):
    t = tt(dur)
    x = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / (decay / k ** 0.6)) for k, a in partials)
    a = np.minimum(t / 0.004, 1)
    return x * a


# ------------------------------------------------------------------ effects (mono or stereo arrays)
def fx_whoosh(dur=1.0, lo=250, hi=2600, peak=-21):
    x = sweep_noise(dur, lo, hi)
    t = tt(dur)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2.2
    env *= np.clip(t / (0.55 * dur), 0, 1) ** 0.6
    s = stereo(x * env, np.linspace(-0.5, 0.5, len(x)))
    return norm(edge(s), peak)


def fx_pop(peak=-27):
    t = tt(0.16)
    x = np.sin(glide(520, 760, 0.16)) * np.exp(-t / 0.045) * np.minimum(t / 0.004, 1)
    x += 0.25 * np.sin(2 * glide(520, 760, 0.16)) * np.exp(-t / 0.03)
    return norm(edge(stereo(x, 0.0)), peak)


def fx_tick(peak=-25, f=2300):
    t = tt(0.06)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.010) + 0.3 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / 0.005)
    x *= np.minimum(t / 0.0015, 1)
    return norm(edge(stereo(x, 0.1), 1.0), peak)


def fx_ticks(n=6, span=0.9, peak=-27):
    out = np.zeros((int((span + 0.1) * SR), 2))
    for k in range(n):
        u = k / (n - 1)
        ti = span * (0.5 - 0.5 * np.cos(np.pi * u)) * 0.95
        tk = fx_tick(peak - 3 * (1 - u), 1900 + 500 * u)
        i = int(ti * SR)
        out[i:i + len(tk)] += tk[:len(out) - i]
    return out


def fx_pulse(peak=-33):
    t = tt(0.6)
    x = np.sin(2 * np.pi * 330 * t) * np.sin(np.pi * t / 0.6) ** 2
    return norm(edge(stereo(x)), peak)


def fx_crack(peak=-9):
    d = 2.2
    out = np.zeros(int(d * SR))
    snap = hp(RNG.standard_normal(int(0.03 * SR)), 1500) * np.exp(-tt(0.03) / 0.006)
    out[:len(snap)] += snap
    for k in range(6):
        i = int(RNG.uniform(0.012, 0.16) * SR)
        c = hp(RNG.standard_normal(int(0.012 * SR)), 2500) * np.exp(-tt(0.012) / 0.002) * RNG.uniform(0.3, 0.8)
        out[i:i + len(c)] += c
    t = tt(0.6)
    thump = np.sin(glide(78, 38, 0.6)) * np.exp(-t / 0.18) * np.minimum(t / 0.003, 1)
    out[:len(thump)] += 0.9 * thump
    rum = lp(np.cumsum(RNG.standard_normal(len(out))) * 0.02, 140, 4)
    te = np.arange(len(out)) / SR
    rum *= np.minimum(te / 0.08, 1) * np.exp(-te / 0.7)
    out += 2.2 * rum / (np.abs(rum).max() + 1e-12) * 0.6
    return norm(edge(stereo(out, -0.15)), peak)


def fx_rumble(dur=1.6, peak=-20):
    n = int(dur * SR)
    rum = lp(np.cumsum(RNG.standard_normal(n)) * 0.02, 130, 4)
    t = tt(dur)
    rum *= np.minimum(t / 0.2, 1) * np.exp(-t / 0.6)
    t2 = tt(0.5)
    rum[:len(t2)] += 0.25 * np.abs(rum).max() * np.sin(glide(60, 40, 0.5)) * np.exp(-t2 / 0.2)
    return norm(edge(stereo(rum)), peak)


def fx_swell(dur=2.4, peak=-25, f=220):
    t = tt(dur)
    env = np.clip(t / dur, 0, 1) ** 2 * np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.5
    x = sweep_noise(dur, 300, 1400, 1.0) * 0.6 + np.sin(2 * np.pi * f * t) * 0.5 + 0.3 * np.sin(2 * np.pi * 1.5 * f * t)
    return norm(edge(stereo(x * env)), peak)


def fx_draw(peak=-35):
    d = 1.2
    t = tt(d)
    x = np.sin(glide(620, 930, d)) * np.sin(np.pi * t / d) ** 2
    return norm(edge(stereo(x, 0.2)), peak)


def fx_rise(dur=3.0, peak=-12):
    t = tt(dur)
    u = t / dur
    ph = glide(110, 340, dur)
    x = np.sin(ph) + 0.6 * np.sin(ph * 1.007) + 0.35 * np.sin(1.5 * ph)
    trem_rate = 3 + 11 * u ** 1.5
    trem = 1 - 0.45 * (0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(trem_rate) / SR))
    noise = sweep_noise(dur, 400, 3800, 1.2) * 0.5
    env = db2a(-28 * (1 - u) ** 1.4)
    y = (x * trem + noise) * env
    return norm(edge(stereo(y), 12), peak)


def fx_impact(peak=-9):
    d = 1.4
    t = tt(d)
    x = np.sin(glide(62, 36, d)) * np.exp(-t / 0.32) * np.minimum(t / 0.002, 1)
    nb = lp(RNG.standard_normal(len(t)), 900) * np.exp(-t / 0.08)
    met = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / 0.45) for f, a in ((341, 0.5), (517, 0.35), (779, 0.2)))
    y = x + 0.5 * nb / (np.abs(nb).max() + 1e-12) + 0.25 * met
    return norm(edge(stereo(y)), peak)


def fx_notch(dur=2.0, peak=-23):
    t = tt(dur)
    ph = glide(1500, 480, dur)
    tone = np.sin(ph) * 0.6
    nz = sweep_noise(dur, 1500, 480, 2.4)
    env = np.sin(np.pi * t / dur) ** 1.5
    return norm(edge(stereo((tone + 0.8 * nz / (np.abs(nz).max() + 1e-12)) * env, np.linspace(0.3, -0.3, len(t)))), peak)


def fx_down(peak=-27):
    out = []
    for f in (660, 494):
        t = tt(0.32)
        out.append(np.sin(2 * np.pi * f * t) * np.exp(-t / 0.12) * np.minimum(t / 0.004, 1))
    x = np.zeros(int(0.5 * SR))
    x[:len(out[0])] += out[0]
    i = int(0.16 * SR)
    x[i:i + len(out[1])] += out[1]
    return norm(edge(stereo(x)), peak)


def fx_chime(notes=(1046.5, 1318.5, 1568.0, 2093.0), gap=0.085, peak=-15):
    d = gap * len(notes) + 1.8
    out = np.zeros(int(d * SR))
    for k, f in enumerate(notes):
        b = bell(f, 1.8, 0.9) * (0.85 ** k)
        i = int(k * gap * SR)
        out[i:i + len(b)] += b
    return norm(edge(stereo(out, 0.15)), peak)


def fx_thud(peak=-19):
    t = tt(0.4)
    x = np.sin(glide(110, 58, 0.4)) * np.exp(-t / 0.09) * np.minimum(t / 0.002, 1)
    x += 0.3 * lp(RNG.standard_normal(len(t)), 1200) * np.exp(-t / 0.015)
    return norm(edge(stereo(x)), peak)


def fx_fall(dur=1.2, peak=-27):
    t = tt(dur)
    x = np.sin(glide(820, 250, dur)) * np.sin(np.pi * t / dur) ** 2
    x += 0.4 * sweep_noise(dur, 1600, 300, 2.0) / 3 * np.sin(np.pi * t / dur) ** 2
    return norm(edge(stereo(x, -0.2)), peak)


FX = {'whoosh': lambda: fx_whoosh(), 'zoom': lambda: fx_whoosh(0.8, 180, 1500, -25), 'pop': fx_pop,
      'tick': fx_tick, 'ticks': fx_ticks, 'pulse': fx_pulse, 'crack': fx_crack, 'rumble': fx_rumble,
      'swell': lambda: fx_swell(2.6, -24, 220), 'swell_low': lambda: fx_swell(1.6, -29, 110), 'draw': fx_draw,
      'rise': fx_rise, 'impact': fx_impact, 'notch': fx_notch, 'down': fx_down, 'chime': fx_chime,
      'chime_soft': lambda: fx_chime((1318.5, 1568.0), 0.09, -24), 'thud': fx_thud, 'thud_soft': lambda: fx_thud(-26), 'fall': fx_fall,
      'fall_soft': lambda: fx_fall(1.2, -30)}
# effects that start before their visual cue so that their peak lands on it [s]
LEAD = {'whoosh': 0.45, 'zoom': 0.2, 'swell': 0.0}


# ------------------------------------------------------------------ music bed
def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


CHORDS = [(45, 52, 55, 59, 60), (41, 48, 52, 57, 64), (48, 55, 59, 62, 64), (43, 50, 55, 59, 62)]


def reverb_ir(dur=2.8, seed=3):
    r = np.random.default_rng(seed)
    t = tt(dur)
    ir = r.standard_normal((len(t), 2)) * np.exp(-t / (dur / 6.5))[:, None]
    ir = lp(ir, 5000)
    ir[0] += 1.0
    return ir / np.sqrt((ir ** 2).sum(axis=0))


def music(total, duck):
    n = int(total * SR)
    out = np.zeros((n, 2))
    clen, rel = 8.0, 3.0
    t_all = np.arange(n) / SR
    for c in range(int(np.ceil(total / clen)) + 1):
        t0 = c * clen - 1.0
        notes = CHORDS[c % len(CHORDS)]
        i0, i1 = max(int(t0 * SR), 0), min(int((t0 + clen + rel) * SR), n)
        if i1 <= i0:
            continue
        t = t_all[i0:i1] - t0
        env = np.minimum(t / 2.5, 1) * np.clip((clen + rel - t) / rel, 0, 1)
        env = 0.5 - 0.5 * np.cos(np.pi * env)
        for k, m in enumerate(notes):
            f = midi(m + 12)
            for side, det in ((0, 1.0025), (1, 0.9975)):
                v = sum(a * np.sin(2 * np.pi * f * h * det * t + 1.3 * k + side) for h, a in ((1, 1.0), (2, 0.22), (3, 0.07)))
                out[i0:i1, side] += v * env * (0.9 if k else 0.6)
        sub = np.sin(2 * np.pi * midi(notes[0]) * t) * env * 0.5
        out[i0:i1] += sub[:, None]
    out = lp(out, 1600, 2)
    out *= (1 + 0.15 * np.sin(2 * np.pi * 0.08 * t_all))[:, None]
    # sparse soft bells on chord tones
    for k, tb in enumerate(np.arange(3.0, total - 6, 4.3)):
        m = CHORDS[int(tb // clen) % len(CHORDS)][(k * 2) % 5] + 24
        b = bell(midi(m), 2.6, 1.3) * 0.18
        i = int(tb * SR)
        out[i:i + len(b)] += stereo(b, 0.4 * np.sin(k))[:n - i]
    out = signal.fftconvolve(out, reverb_ir(), axes=0)[:n] * 0.45 + out * 0.55
    out *= duck[:, None]
    fi, fo = int(2.5 * SR), int(4.0 * SR)
    out[:fi] *= (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, fi)))[:, None]
    out[-fo:] *= (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, fo)))[:, None]
    rms = np.sqrt((out[int(5 * SR):-int(5 * SR)] ** 2).mean())
    return out / rms * db2a(-27)


def duck_curve(total, windows):
    """Gain curve with smooth dips: windows = [(t0, t1, depth_db)]."""
    t = np.arange(int(total * SR)) / SR
    g = np.ones_like(t)
    for t0, t1, d in windows:
        a = np.clip(np.minimum((t - t0) / 0.6, (t1 - t) / 0.8), 0, 1)
        a = 0.5 - 0.5 * np.cos(np.pi * a)
        g *= 1 - (1 - db2a(-d)) * a
    return g


def build_audio(events, total, path, duck_windows=()):
    """events: [(t_global, kind)]. Writes a 48 kHz stereo 24-bit WAV, returns peak dBFS."""
    n = int(total * SR)
    sfx = np.zeros((n, 2))
    for t, kind in events:
        x = FX[kind]()
        i = int(max(t - LEAD.get(kind, 0.0), 0) * SR)
        m = min(len(x), n - i)
        if m > 0:
            sfx[i:i + m] += x[:m]
    wet = signal.fftconvolve(sfx, reverb_ir(1.6, 5), axes=0)[:n]
    sfx = sfx + 0.18 * wet
    mix = music(total, duck_curve(total, duck_windows)) + sfx
    edge(mix, 20)
    peak = np.abs(mix).max()
    if peak > db2a(-3.0):
        mix *= db2a(-3.0) / peak
    sf.write(path, mix.astype(np.float32), SR, subtype='PCM_24')
    return 20 * np.log10(np.abs(mix).max())
