#!/usr/bin/env python3
"""
DemoStudio — build the SFX kit.

Every sound is SYNTHESIZED from numpy (no samples, no external audio files), so the
whole kit is 100% original with no third-party license strings attached. Run this once to (re)generate
`sfx/*.wav`; the repo ships the pre-rendered output so you don't have to.

    pip install numpy soundfile
    python3 templates/make_kit.py            # -> ./sfx/*.wav

Why synth? The dry percussive sounds (pop, click, tick, thump, type) are things that
text-to-audio models return near-silent on, so we synth them. The airy textures
(whoosh, zoom, wash, riser) are also synthed here so the kit has ZERO dependency on any
paid/licensed generator. You can absolutely swap in richer generated/recorded textures
later (see docs/SOUND.md) — but out of the box everything below is ours to give away.
"""
import numpy as np, soundfile as sf, os

np.random.seed(7)                       # deterministic: same kit every run
SR = 44100
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'sfx')
os.makedirs(OUT, exist_ok=True)

def norm(y):
    m = np.max(np.abs(y)) or 1.0
    return (y / m * 0.97).astype(np.float32)

def w(name, y):
    sf.write(os.path.join(OUT, name + '.wav'), norm(y), SR)
    print(f'  {name:10s} {round(len(y)/SR, 3)}s')

def lowpass(y, k):                      # crude moving-average lowpass (airy, not hissy)
    k = max(1, int(k)); return np.convolve(y, np.ones(k)/k, 'same')

# ---- percussive one-shots -------------------------------------------------
def click(dur=0.018, f=2600):
    n = int(dur*SR); t = np.arange(n)/SR
    return np.random.randn(n)*np.exp(-t/0.0025) + 0.6*np.sin(2*np.pi*f*t)*np.exp(-t/0.004)

def pop(f=900, dur=0.075):
    n = int(dur*SR); t = np.arange(n)/SR
    fr = f*np.exp(-t/0.018); ph = 2*np.pi*np.cumsum(fr)/SR
    return np.sin(ph)*np.exp(-t/0.024) + 0.25*np.random.randn(n)*np.exp(-t/0.0018)

def swish(dur=0.30, bright=1.0):
    n = int(dur*SR); t = np.arange(n)/SR
    a = np.exp(-((t-dur*0.42)**2)/(2*(dur*0.17)**2))     # rise-fall bell
    return lowpass(np.random.randn(n)*a, 34/bright)

def ding(f1=1320, f2=1980, dur=0.32, dec=0.12):
    n = int(dur*SR); t = np.arange(n)/SR
    return np.sin(2*np.pi*f1*t)*np.exp(-t/dec) + 0.55*np.sin(2*np.pi*f2*t)*np.exp(-t/(dec*0.8))

def ding2(f=1175, dur=0.5):             # two-note "unlock" up
    a = ding(f, f*1.5, dur*0.5, 0.09); b = ding(f*1.335, f*2, dur*0.6, 0.12)
    y = np.zeros(int(dur*SR)); y[:len(a)] += a
    s = int(0.12*SR); y[s:s+len(b)] += b[:len(y)-s]; return y

def thump(dur=0.34):
    n = int(dur*SR); t = np.arange(n)/SR; fr = 150*np.exp(-t/0.05)
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t/0.12) + 0.35*np.random.randn(n)*np.exp(-t/0.005)

def boom(dur=0.85):                     # explosion: deep sub + noise transient
    n = int(dur*SR); t = np.arange(n)/SR; fr = 85*np.exp(-t/0.13)
    y = np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t/0.30)
    y += 0.45*np.random.randn(n)*np.exp(-t/0.05)*np.exp(-t/0.6)
    return y

def riser(dur=1.4):                     # accelerating rising noise+tone
    n = int(dur*SR); t = np.arange(n)/SR
    a = (t/dur)**2.2; fr = 200+1400*(t/dur)**2
    y = (0.5*np.random.randn(n) + 0.5*np.sin(2*np.pi*np.cumsum(fr)/SR))*a
    return lowpass(y, 20)

def typ(dur=1.2):                       # a run of clicks
    y = np.zeros(int(dur*SR)); pos = 0.02
    while pos < dur-0.05:
        c = click(0.016, 2200+np.random.randint(-400, 500))*0.8
        s = int(pos*SR); y[s:s+len(c)] += c[:len(y)-s]
        pos += 0.055 + np.random.rand()*0.05
    return y

# ---- airy textures (synth replacements for generated/recorded ones) -------
def whoosh(dur=0.62, hi=1.0):           # motion/transition swoosh: noise + faint tonal sweep
    n = int(dur*SR); t = np.arange(n)/SR
    a = np.exp(-((t-dur*0.5)**2)/(2*(dur*0.22)**2))      # smooth bell
    fr = (500 + 900*np.sin(np.pi*t/dur))                 # gentle doppler arc
    y = np.random.randn(n)*a + 0.35*np.sin(2*np.pi*np.cumsum(fr)/SR)*a
    return lowpass(y, 24/hi)

def zoomin(dur=0.55):                   # rising filtered sweep (camera push)
    n = int(dur*SR); t = np.arange(n)/SR
    a = (t/dur)**1.4 * np.exp(-(t/dur-0.85)**2/0.08)     # grow then settle
    fr = 260 + 1500*(t/dur)**1.7
    y = 0.6*np.sin(2*np.pi*np.cumsum(fr)/SR)*a + 0.4*np.random.randn(n)*a
    return lowpass(y, 16)

def wash(dur=0.55):                     # heavy-lowpass "suck in / converge" smooth wash
    n = int(dur*SR); t = np.arange(n)/SR
    a = np.exp(-((t-dur*0.55)**2)/(2*(dur*0.25)**2))
    return lowpass(np.random.randn(n)*a, 90)             # very heavy = smooth, not shattered

def coin(dur=0.30):                     # classic ascending two-tone game coin
    n = int(dur*SR); t = np.arange(n)/SR
    y = np.zeros(n)
    seg = int(0.06*SR)
    y[:seg] += np.sin(2*np.pi*988*t[:seg])               # B5
    y[seg:] += np.sin(2*np.pi*1319*t[:n-seg])            # E6
    return y*np.exp(-t/0.16)

def confirm(f=560, dur=0.34):           # warm, muffled marimba "tok" — save/captured/is-live
    n = int(dur*SR); t = np.arange(n)/SR
    y = np.sin(2*np.pi*f*t)*np.exp(-t/0.10) + 0.3*np.sin(2*np.pi*f*2*t)*np.exp(-t/0.05)
    y += 0.15*np.random.randn(n)*np.exp(-t/0.003)        # soft woody attack
    return lowpass(y, 8)                                 # muffled, NOT bright

def resolve(dur=1.1):                   # warm resolve swell on a value-prop hold
    n = int(dur*SR); t = np.arange(n)/SR
    env = np.minimum(t/0.25, 1.0) * np.exp(-np.maximum(t-0.4, 0)/0.9)   # slow in, slow out
    chord = sum(np.sin(2*np.pi*f*t) for f in (392, 494, 587))          # G major-ish
    return lowpass(chord*env, 10)

print('DemoStudio SFX kit ->', OUT)
# percussive
w('pop', pop(900));  w('pophard', pop(640, 0.09)*1.1)
w('click', click()); w('tick', click(0.012, 3400)*0.8)
w('swish', swish(0.30)); w('swishfast', swish(0.20, 1.6)); w('drag', swish(0.42, 0.7))
w('ding', ding()); w('dinghi', ding(1760, 2640, 0.28, 0.09))
w('unlock', ding2()); w('notify', ding(1568, 2350, 0.30, 0.10))
w('thump', thump()); w('boom', boom()); w('riser', riser()); w('type', typ())
# airy textures
wh = whoosh(); w('whoosh', wh)
w('implode', wh[::-1].copy())           # reversed whoosh = suck-in for a flood implode
zi = zoomin(); w('zoomin', zi); w('zoomout', zi[::-1].copy())
w('wash', wash()); w('coin', coin())
w('confirm', confirm()); w('capture', confirm()); w('success', confirm(640, 0.30))
w('resolve', resolve())
print('done — all sounds synthesized, 0 external dependencies')
