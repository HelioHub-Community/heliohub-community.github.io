"""Draw an illustrative sunspot butterfly diagram to assets/butterfly.svg.

Synthetic data, not observations: each cycle's spots start near +-28 degrees
and drift toward the equator (Sporer's law), with the activity envelope from
Hathaway (2015). Standard library only. Run from the repo root:
    python3 tools/butterfly.py
"""
import math, random

rng = random.Random(7)
W, H, PAD = 1200, 360, 18
YEARS, LAT = 34.0, 40.0
COLORS = ['#FDB933', '#F7941D', '#E2561B']
WEIGHTS = [0.45, 0.4, 0.15]

def activity(tau, a=4.2):
    """Hathaway's cycle shape (tau in years from cycle start)."""
    x = max(tau, 0) / a
    return x**3 / (math.exp(x**2) - 0.71 + 1e-9)

TAUS = [i * 13 / 1999 for i in range(2000)]
PROFILE = [activity(t) for t in TAUS]

def cycle(t0, n):
    for tau in rng.choices(TAUS, weights=PROFILE, k=n):
        tau += rng.uniform(-0.05, 0.05)
        spread = 3.2 * (0.6 + 0.4 * math.exp(-tau / 6))
        lat = abs(28 * math.exp(-tau / 7.5) + rng.gauss(0, spread)) * rng.choice([-1, 1])
        yield t0 + tau, lat

spots = [(t, lat) for t0, n in [(-7.0, 420), (4.0, 520), (15.2, 460), (26.0, 500)]
         for t, lat in cycle(t0, n) if 0 < t < YEARS and abs(lat) < LAT]

groups = {c: [] for c in COLORS}
for t, lat in spots:
    x = PAD + t / YEARS * (W - 2 * PAD)
    y = H / 2 - lat / LAT * (H / 2 - PAD)
    r = rng.uniform(1.6, 3.0)
    groups[rng.choices(COLORS, weights=WEIGHTS)[0]].append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}"/>')

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">',
       f'<line x1="0" y1="{H/2:.0f}" x2="{W}" y2="{H/2:.0f}" stroke="#000000" stroke-opacity=".25" stroke-dasharray="4 6"/>']
for col, circles in groups.items():
    out += [f'<g fill="{col}" fill-opacity=".85">', *circles, '</g>']
out.append('</svg>')

with open('assets/butterfly.svg', 'w') as f:
    f.write('\n'.join(out) + '\n')
print(len(spots), 'spots')
