"""مؤثرات ورق بالكود.  python -I sfx.py sfx.json  ← mix.wav
sfx.json: {"duration": 20, "events": [["tap", 0.1, 0.55, 230], ["whoosh", 3.85, 0.45, 0.4], ["snip", 7.9, 0.45]]}
الحقل: النوع، الوقت بالثانية، العلو، ثم التردد (tap, pop, chirp, ding) أو المدة (whoosh, crinkle)
الأنواع: tap whoosh snip pop crinkle chirp ding click
"""
import json, sys, wave
import numpy as np

SR = 48000
spec = json.load(open(sys.argv[1], encoding='utf-8'))
rng = np.random.default_rng(5)
mix = np.zeros(int(SR * spec['duration']))


def whoosh(d=0.35):
    n = int(SR * d)
    x = np.linspace(0, 1, n)
    noise = rng.standard_normal(n)
    low = np.convolve(noise, np.ones(40) / 40, 'same')
    return ((noise - low) * 0.25 * x + low * 2.0 * (1 - x)) * np.sin(np.pi * x) ** 2


def tap(f=190):
    t = np.arange(int(SR * 0.16)) / SR
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 34) + rng.standard_normal(len(t)) * np.exp(-t * 130) * 0.5


def snip():
    t = np.arange(int(SR * 0.09)) / SR
    n = rng.standard_normal(len(t))
    hp = n - np.convolve(n, np.ones(8) / 8, 'same')
    return (hp * 0.8 + np.sin(2 * np.pi * 3400 * t) * 0.35) * np.exp(-t * 55)


def pop(f=420):
    t = np.arange(int(SR * 0.14)) / SR
    return np.sin(2 * np.pi * (f * t + f * 6 * t * t)) * np.exp(-t * 28)


def crinkle(d=0.4):
    n = int(SR * d)
    noise = rng.standard_normal(n)
    grains = np.repeat(rng.random(n // 160 + 1) ** 4, 160)[:n]
    return (noise - np.convolve(noise, np.ones(12) / 12, 'same')) * grains * np.sin(np.pi * np.linspace(0, 1, n))


def chirp(f=2600):
    t = np.arange(int(SR * 0.09)) / SR
    one = np.sin(2 * np.pi * (f * t + 9000 * t * t)) * np.sin(np.pi * t / t[-1]) ** 2
    gap = np.zeros(int(SR * 0.04))
    return np.concatenate([one, gap, one * 0.8])


def ding(f=1046):
    t = np.arange(int(SR * 0.9)) / SR
    return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.5 * t) + 0.25 * np.sin(2 * np.pi * f * 2.76 * t)) * np.exp(-t * 5) / 1.75


def click():
    t = np.arange(int(SR * 0.025)) / SR
    return rng.standard_normal(len(t)) * np.exp(-t * 260)


KINDS = {'tap': tap, 'whoosh': whoosh, 'snip': snip, 'pop': pop, 'crinkle': crinkle, 'chirp': chirp, 'ding': ding, 'click': click}
for kind, at, gain, *arg in spec['events']:
    s = KINDS[kind](*arg)
    i = int(at * SR)
    n = min(len(s), len(mix) - i)
    if n > 0:
        mix[i:i + n] += s[:n] * gain
mix = np.tanh(mix * 1.3)
mix *= 0.85 / max(np.abs(mix).max(), 1e-9)
with wave.open('mix.wav', 'wb') as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('mix.wav')
