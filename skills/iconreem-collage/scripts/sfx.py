"""مؤثرات ورق بالكود.  python -I sfx.py sfx.json  ← mix.wav
sfx.json: {"duration": 20, "events": [["tap", 0.1, 0.55, 230], ["whoosh", 3.85, 0.45, 0.4], ["snip", 7.9, 0.45]]}
الحقل: النوع، الوقت بالثانية، العلو، ثم التردد (tap) أو المدة (whoosh)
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


KINDS = {'tap': tap, 'whoosh': whoosh, 'snip': snip}
for kind, at, gain, *arg in spec['events']:
    s = KINDS[kind](*arg)
    i = int(at * SR)
    n = min(len(s), len(mix) - i)
    if n > 0:
        mix[i:i + n] += s[:n] * gain
mix *= 0.6 / max(np.abs(mix).max(), 1e-9)
with wave.open('mix.wav', 'wb') as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('mix.wav')
