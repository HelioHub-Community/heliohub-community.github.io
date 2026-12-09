import sys, numpy as np
sys.path.insert(0, '.')
from corona import field, trace, footpoints, RS

PX = 1/270          # one screen pixel in solar radii at desktop size
AMBER, FLARE, EMBER = '#FDB933', '#F7941D', '#E2561B'
SKY = '#ffffff'      # page background: fills the disc and the CME cavity
W, H = 6.4, 4.8

def pts2d(P):
    return ' L'.join(f'{x:.3f} {-y:.3f}' for x, y in P)

def side(coeffs, n, mirror):
    closed, opened = [], []
    for t in footpoints(coeffs, n):
        p, c = trace(t, coeffs)
        if c and field(1.0, t, coeffs)[0] < 0: continue
        if mirror: p = p*np.array([-1, 1])
        (closed if c else opened).append(p)
    return closed, opened

# ---------- CME geometry (local frame: s along axis u, t along v) ----------
ALPHA = np.radians(60)                     # axis angle from solar north, toward the right limb
u = np.array([np.sin(ALPHA), np.cos(ALPHA)]); v = np.array([np.cos(ALPHA), -np.sin(ALPHA)])
def G(s, t): return s*u + t*v

def bubble_local(c, rho, delta, n=90, ex=0.92, ey=1.08):
    """'lightbulb' outline in the local frame: legs rooted at limb feet (+-delta), elliptical front"""
    psi1, psi2 = np.radians(-118), np.radians(118)
    C = np.array([c, 0.0])
    E = lambda p: C + rho*np.array([ex*np.cos(p), ey*np.sin(p)])
    T = lambda p: np.array([-ex*np.sin(p), ey*np.cos(p)]) / np.hypot(ex*np.sin(p), ey*np.cos(p))
    f1 = np.array([np.cos(delta), -np.sin(delta)]); f2 = np.array([np.cos(delta), np.sin(delta)])
    P1, P2 = E(psi1), E(psi2)
    k = 0.36*np.hypot(*(P1 - f1))
    def bez(a, b, cc, d, m=30):
        tt = np.linspace(0, 1, m)[:, None]
        return (1-tt)**3*a + 3*(1-tt)**2*tt*b + 3*(1-tt)*tt**2*cc + tt**3*d
    leg1 = bez(f1, f1 + k*f1, P1 - k*T(psi1), P1)
    arc = np.array([E(p) for p in np.linspace(psi1, psi2, n)])
    leg2 = bez(P2, P2 + k*T(psi2), f2 + k*f2, f2)
    return np.vstack([leg1, arc[1:-1], leg2])

def to_global(L): return np.array([G(s, t) for s, t in L])
def bubble(c, rho, delta): return to_global(bubble_local(c, rho, delta))

def core(c, rho, phase, amp, nwave=6):
    """erupting filament: a smaller rooted loop inside the cavity, with a gentle twist"""
    L = bubble_local(0.80*c, 0.40*rho, 0.10)
    d = np.gradient(L, axis=0); nrm = np.stack([-d[:, 1], d[:, 0]], 1)
    nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-12
    sarc = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]); sarc /= sarc[-1]
    env = np.sin(np.pi*sarc)            # twist fades to zero at the feet
    L = L + (amp*env*np.sin(2*np.pi*nwave*sarc + phase))[:, None]*nrm
    return to_global(L)

def arcade_loop(h, w, n=40):
    th = np.linspace(0, np.pi, n)
    loc = np.stack([1 + h*np.sin(th), w*np.cos(th)], 1)
    return np.array([G(s, t)/np.hypot(*G(s, t))*(1 + h*np.sin(a)) if False else G(s, t) for (s, t), a in zip(loc, th)])

# ---------- build ----------
right = {1: 1.0, 2: 0.18, 3: -0.42, 5: 0.12}
left  = {1: 1.0, 2: -0.12, 3: -0.30, 4: 0.10}
N = int(sys.argv[1]) if len(sys.argv) > 1 else 26
cr, orr = side(right, N, False)
cl, ol = side(left, N, True)

cme_c, cme_rho = 1.78, 0.56
outer = bubble(cme_c, cme_rho, 0.26)

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-W/2} {-H/2} {W} {H}">',
 '<defs>',
 f'<radialGradient id="halo" cx="0" cy="0" r="2.4" gradientUnits="userSpaceOnUse">'
 f'<stop offset="0.40" stop-color="{AMBER}" stop-opacity="0.30"/>'
 f'<stop offset="0.50" stop-color="{FLARE}" stop-opacity="0.08"/>'
 f'<stop offset="0.70" stop-color="{FLARE}" stop-opacity="0.015"/>'
 f'<stop offset="1" stop-color="{FLARE}" stop-opacity="0"/></radialGradient>',
 f'<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{6*PX:.4f}" result="b"/>'
 '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>',
 f'<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{14*PX:.4f}"/></filter>',
 '</defs>',
 '<circle r="2.4" fill="url(#halo)"/>']

# field lines
g = ['<g filter="url(#glow)" fill="none" stroke-linecap="round">']
for P in ol + orr:
    r = np.hypot(P[:, 0], P[:, 1])
    bins = [1.0, 1.5, 2.1, 2.8, 4.3]; ops = [0.75, 0.45, 0.22, 0.08]
    for b in range(4):
        idx = np.where((r >= bins[b]-1e-6) & (r <= bins[b+1]))[0]
        if len(idx) < 2: continue
        seg = P[idx[0]:min(idx[-1]+3, len(P))][::2]
        g.append(f'<path d="M{pts2d(seg)}" stroke="{AMBER}" stroke-width="{1.1*PX:.4f}" stroke-opacity="{ops[b]}"/>')
for loops in (cl, cr):
    apex = [np.hypot(*p.T).max() for p in loops]
    order = np.argsort(apex)
    for rank, i in enumerate(order):
        frac = rank/max(1, len(order)-1)
        w = (1.2 + 2.0*frac)*PX
        g.append(f'<path d="M{pts2d(loops[i][::2])}" stroke="{FLARE}" stroke-width="{w:.4f}" stroke-opacity="{0.55+0.4*frac:.2f}"/>')
g.append('</g>')
out += g

# CME: cavity hides the lines it has pushed aside, then soft white-light glow, front, core, arcade
out.append(f'<path d="M{pts2d(outer)} Z" fill="{SKY}" fill-opacity="0.92"/>')
out.append(f'<path d="M{pts2d(outer)}" fill="none" stroke="{AMBER}" stroke-width="{10*PX:.4f}" stroke-opacity="0.35" filter="url(#soft)"/>')
cme = ['<g filter="url(#glow)" fill="none" stroke-linecap="round">']
for k, (cc, rr, op, wpx) in enumerate([(1.78, 0.56, 0.95, 2.4), (1.64, 0.47, 0.55, 1.4), (1.52, 0.39, 0.32, 1.0)]):
    shell = bubble(cc, rr, 0.26)
    cme.append(f'<path d="M{pts2d(shell)}" stroke="{AMBER}" stroke-width="{wpx*PX:.4f}" stroke-opacity="{op}"/>')
for ph, col, wpx, op in [(0, EMBER, 2.4, 0.9), (np.pi, FLARE, 1.6, 0.85)]:
    cme.append(f'<path d="M{pts2d(core(cme_c, cme_rho, ph, 0.016))}" stroke="{col}" stroke-width="{wpx*PX:.4f}" stroke-opacity="{op}"/>')
for h, w in [(0.06, 0.05), (0.10, 0.075), (0.14, 0.10), (0.18, 0.125)]:
    cme.append(f'<path d="M{pts2d(arcade_loop(h, w))}" stroke="{FLARE}" stroke-width="{1.6*PX:.4f}" stroke-opacity="0.9"/>')
cme.append('</g>')
out += cme

# the occulting disc and the thin red chromosphere at the limb
out.append(f'<circle r="1" fill="{SKY}"/>')
out.append(f'<circle r="1.004" fill="none" stroke="{EMBER}" stroke-width="{3*PX:.4f}" filter="url(#glow)"/>')
out.append('</svg>')
open(sys.argv[2] if len(sys.argv) > 2 else 'corona.svg', 'w').write('\n'.join(out))
print(len(cl)+len(cr), 'closed', len(ol)+len(orr), 'open')
