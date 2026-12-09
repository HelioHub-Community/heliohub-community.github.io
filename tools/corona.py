"""
Coronal field lines from an axisymmetric potential-field source-surface (PFSS) model.
Phi = sum_l a_l (r^-(l+1) - r^l / Rs^(2l+1)) P_l(cos th),  B = -grad Phi,  Phi(Rs)=0.
Beyond Rs the field is radial. Lines are traced in the meridional plane from
footpoints spaced by equal unsigned surface flux.
"""
import numpy as np, sys, json
RS = 2.5
def legendre(l, x):
    p0, p1 = np.ones_like(x), x
    if l == 0: return p0, np.zeros_like(x)
    P = [p0, p1]
    for n in range(1, l):
        P.append(((2*n+1)*x*P[n] - n*P[n-1])/(n+1))
    Pl, Plm1 = P[l], P[l-1]
    with np.errstate(divide='ignore', invalid='ignore'):
        dP = l*(x*Pl - Plm1)/(x**2 - 1)
    return Pl, dP

def field(r, th, coeffs):
    x = np.cos(th); s = np.sin(th)
    Br = 0.0; Bt = 0.0
    for l, a in coeffs.items():
        Pl, dPl = legendre(l, np.array(x)); Pl = float(Pl); dPl = float(dPl)
        if abs(x*x-1) < 1e-9: dPl = 0.0
        Br += a*((l+1)*r**(-(l+2)) + l*r**(l-1)/RS**(2*l+1))*Pl
        g = r**(-(l+1)) - r**l/RS**(2*l+1)
        Bt += a*g*s*dPl/r
    return Br, Bt

def bxz(X, Z, coeffs):
    r = np.hypot(X, Z); th = np.arctan2(X, Z)
    Br, Bt = field(r, th, coeffs)
    return Br*np.sin(th)+Bt*np.cos(th), Br*np.cos(th)-Bt*np.sin(th)

def trace(th0, coeffs, rmax=4.2, h=0.004):
    X, Z = np.sin(th0)*1.0, np.cos(th0)*1.0
    Br, _ = field(1.0, th0, coeffs); sgn = 1 if Br > 0 else -1
    pts = [(X, Z)]
    def f(X, Z):
        bx, bz = bxz(X, Z, coeffs); n = np.hypot(bx, bz) + 1e-30
        return sgn*bx/n, sgn*bz/n
    closed = False
    for _ in range(6000):
        k1 = f(X, Z); k2 = f(X+h/2*k1[0], Z+h/2*k1[1])
        k3 = f(X+h/2*k2[0], Z+h/2*k2[1]); k4 = f(X+h*k3[0], Z+h*k3[1])
        X += h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); Z += h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        r = np.hypot(X, Z)
        if r < 1.0:
            X, Z = X/r, Z/r; pts.append((X, Z)); closed = True; break
        pts.append((X, Z))
        if r >= RS*0.999:
            ux, uz = X/r, Z/r
            for rr in np.linspace(r, rmax, 30)[1:]:
                pts.append((ux*rr, uz*rr))
            break
        if X < 0: break
    return np.array(pts), closed

def footpoints(coeffs, n):
    th = np.linspace(1e-4, np.pi-1e-4, 4000)
    flux = np.array([abs(field(1.0, t, coeffs)[0])*np.sin(t) for t in th])
    c = np.cumsum(flux); c /= c[-1]
    targets = (np.arange(n)+0.5)/n
    return np.interp(targets, c, th)
