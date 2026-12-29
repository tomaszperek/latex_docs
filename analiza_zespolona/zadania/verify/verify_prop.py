import sympy as sp
from sympy import I, pi, sqrt, cos, sin, exp, simplify, expand, diff, integrate, residue, Rational, symbols, Abs, re, im
import mpmath as mp

mp.mp.dps = 30

errors = []
def check(name, cond, detail=""):
    if not cond:
        errors.append((name, detail))
        print(f"[FAIL] {name}: {detail}")
    else:
        print(f"[OK]   {name}")

# ======================================================================
# ZADANIE 1
# ======================================================================
z1 = (Rational(1, 2) - I*sqrt(3)/2)**15
z1_s = simplify(expand(z1))
check("Z1: value == -1", z1_s == -1, f"got {z1_s}")
check("Z1: Re == -1, Im == 0", re(z1_s) == -1 and im(z1_s) == 0)

# ======================================================================
# ZADANIE 2
# ======================================================================
z, w = symbols('z w')
u, v = symbols('u v', real=True)
f2 = (z + 1)/(z - 2*I)
# ad - bc
det2 = 1*(-2*I) - 1*1
check("Z2: det == -1 - 2i", det2 == -1 - 2*I)
finv2 = sp.solve(sp.Eq(w, f2), z)[0]
check("Z2: f^-1(w) == (2iw + 1)/(w - 1)", simplify(finv2 - (2*I*w + 1)/(w - 1)) == 0, f"got {finv2}")
finv2_uv = finv2.subs(w, u + I*v)
im_finv2 = simplify(im(finv2_uv))
expected_im2 = (2*u**2 - 2*u - v + 2*v**2)/((u - 1)**2 + v**2)
check("Z2: Im(f^-1(w)) intermediate", simplify(im_finv2 - expected_im2) == 0, f"got {im_finv2}")
# Inequality Im > 1 <=> num - den > 0
diff_ineq2 = expand((2*u**2 - 2*u - v + 2*v**2) - ((u - 1)**2 + v**2))
expected_ineq2 = expand(u**2 + (v - Rational(1,2))**2 - Rational(5,4))
check("Z2: inequality == u^2 + (v-1/2)^2 - 5/4 > 0", simplify(diff_ineq2 - expected_ineq2) == 0, f"got {diff_ineq2}")
# Check test points
check("Z2: f(i) == -1+i", simplify(f2.subs(z, I) - (-1 + I)) == 0)
check("Z2: f(1+i) == 1/2 + 3/2 i", simplify(f2.subs(z, 1+I) - (Rational(1,2) + Rational(3,2)*I)) == 0)
check("Z2: f(3i) == 3-i", simplify(f2.subs(z, 3*I) - (3 - I)) == 0)
for pt in [1, -1+I, Rational(1,2)+Rational(3,2)*I]:
    check(f"Z2: |{pt} - i/2| == sqrt(5)/2", simplify(Abs(pt - I/2) - sqrt(5)/2) == 0)
check("Z2: |f(3i) - i/2| == 3sqrt(5)/2", simplify(Abs((3 - I) - I/2) - 3*sqrt(5)/2) == 0)

# ======================================================================
# ZADANIE 3
# ======================================================================
x, y = symbols('x y', real=True)
f3_given = 5*y**2 + (-10*I*x + I)*y - 5*x**2 + x
u3 = expand(re(f3_given))
v3 = expand(im(f3_given))
check("Z3: u == -5x^2 + 5y^2 + x", u3 == -5*x**2 + 5*y**2 + x)
check("Z3: v == -10xy + y", v3 == -10*x*y + y)
check("Z3: CR equations", diff(u3, x) == diff(v3, y) and diff(u3, y) == -diff(v3, x))
check("Z3: f(z) == -5z^2 + z", expand((-5*(x+I*y)**2 + (x+I*y)) - f3_given) == 0)

# ======================================================================
# ZADANIE 4
# ======================================================================
u4 = -2*x**6 + 30*x**4*y**2 - 30*x**2*y**4 + 2*y**6 - x**5 + 10*x**3*y**2 - 5*x*y**4 + 12*x**2 - 12*y**2
v4_doc = -12*x**5*y + 40*x**3*y**3 - 12*x*y**5 - 5*x**4*y + 10*x**2*y**3 - y**5 + 24*x*y
ux4_doc = -12*x**5 + 120*x**3*y**2 - 60*x*y**4 - 5*x**4 + 30*x**2*y**2 - 5*y**4 + 24*x
uy4_doc = 60*x**4*y - 120*x**2*y**3 + 12*y**5 + 20*x**3*y - 20*x*y**3 - 24*y
uxx4_doc = -60*x**4 + 360*x**2*y**2 - 60*y**4 - 20*x**3 + 60*x*y**2 + 24
uyy4_doc = 60*x**4 - 360*x**2*y**2 + 60*y**4 + 20*x**3 - 60*x*y**2 - 24
check("Z4: u_x matches", expand(diff(u4, x) - ux4_doc) == 0)
check("Z4: u_y matches", expand(diff(u4, y) - uy4_doc) == 0)
check("Z4: u_xx matches", expand(diff(u4, x, 2) - uxx4_doc) == 0)
check("Z4: u_yy matches", expand(diff(u4, y, 2) - uyy4_doc) == 0)
check("Z4: Laplace(u)==0", expand(diff(u4, x, 2) + diff(u4, y, 2)) == 0)
check("Z4: CR for v4_doc", expand(diff(v4_doc, y) - diff(u4, x)) == 0 and expand(diff(v4_doc, x) + diff(u4, y)) == 0)
f4_z = expand((-2*(x+I*y)**6 - (x+I*y)**5 + 12*(x+I*y)**2) - (u4 + I*v4_doc))
check("Z4: f(z) == -2z^6 - z^5 + 12z^2", f4_z == 0)

# ======================================================================
# ZADANIE 5
# ======================================================================
t = symbols('t', real=True)
zt = 2 + I*(2 - 5*t)
zconj = 2 - I*(2 - 5*t)
integrand5 = (3*zt - 2*zconj**2)*diff(zt, t)
I5 = integrate(integrand5, (t, 0, 1))
expected5 = -Rational(55, 2) - Rational(40, 3)*I
check("Z5: integral == -55/2 - 40/3 i", simplify(I5 - expected5) == 0, f"got {I5}")
# Check intermediate y substitution
expr5_y = expand(3*(2 + I*y) - 2*(2 - I*y)**2)
check("Z5: intermediate expr in y", expr5_y == (2*y**2 - 2) + 11*I*y, f"got {expr5_y}")
check("Z5: real part integral", integrate(-11*y, (y, 2, -3)) == -Rational(55, 2))
check("Z5: imag part integral", integrate(2*y**2 - 2, (y, 2, -3)) == -Rational(40, 3))

# ======================================================================
# ZADANIE 6
# ======================================================================
f6 = cos(pi*z)/((z - 1)**2 * (z + 2)**2)
g6 = cos(pi*z)/(z - 1)**2
g6p = simplify(diff(g6, z))
g6p_doc = (-pi*(z - 1)*sin(pi*z) - 2*cos(pi*z))/(z - 1)**3
check("Z6: g'(z) formula", simplify(g6p - g6p_doc) == 0, f"got {g6p}")
check("Z6: g'(-2) == 2/27", simplify(g6p.subs(z, -2) - Rational(2, 27)) == 0)
res6 = residue(f6, z, -2)
I6 = simplify(2*pi*I*res6)
check("Z6: 2*pi*i*Res(-2) == 4*pi*i/27", simplify(I6 - 4*pi*I/27) == 0, f"got {I6}")
# Numerical contour check on |z+3| = 2
num6 = mp.quad(lambda th: mp.cos(mp.pi*(-3 + 2*mp.exp(1j*th))) / ((-3 + 2*mp.exp(1j*th) - 1)**2 * (-3 + 2*mp.exp(1j*th) + 2)**2) * 2j*mp.exp(1j*th), [0, 2*mp.pi])
err6 = abs(num6 - 4j*mp.pi/27)
check("Z6: numerical contour integral", err6 < 1e-20, f"err={err6}")

# ======================================================================
# ZADANIE 7
# ======================================================================
f7 = (3*z + 5)/((z + 2)*(z - 22))
pf7 = sp.apart(f7, z)
pf7_doc = Rational(1, 24)/(z + 2) + Rational(71, 24)/(z - 22)
check("Z7: partial fractions", simplify(pf7 - pf7_doc) == 0, f"got {pf7}")
# Numerical check of Laurent series at z = 5 + 3i (|z| = sqrt(34) ~ 5.83 in (2, 22))
for zv in [5 + 3j, -7 + 2j, 10 - 10j]:
    zv_mp = mp.mpc(zv)
    exact7 = (3*zv_mp + 5)/((zv_mp + 2)*(zv_mp - 22))
    s_neg = mp.nsum(lambda k: ((-1)**(k-1) * 2**(k-1) / mp.mpf(24)) * zv_mp**(-k), [1, mp.inf])
    s_pos = -mp.nsum(lambda n: (mp.mpf(71) / (mp.mpf(24) * 22**(n+1))) * zv_mp**n, [0, mp.inf])
    err7 = abs(exact7 - (s_neg + s_pos))
    check(f"Z7: Laurent sum at z={zv}", err7 < 1e-20, f"err={err7}")

# ======================================================================
# ZADANIE 8
# ======================================================================
f8 = (cos(z) + z)/((z**2 - 4)**3)
res8_2 = simplify(residue(f8, z, 2))
res8_m2 = simplify(residue(f8, z, -2))
doc8_2 = (6*sin(2) - cos(2))/512
doc8_m2 = (cos(2) - 6*sin(2))/512
check("Z8: Res(z=2)", simplify(res8_2 - doc8_2) == 0, f"got {res8_2}")
check("Z8: Res(z=-2)", simplify(res8_m2 - doc8_m2) == 0, f"got {res8_m2}")
# Check intermediate g1''(2), g2''(-2)
g8_1 = (cos(z) + z)/(z + 2)**3
g8_2 = (cos(z) + z)/(z - 2)**3
check("Z8: g1''(2)", simplify(diff(g8_1, z, 2).subs(z, 2) - (6*sin(2) - cos(2))/256) == 0)
check("Z8: g2''(-2)", simplify(diff(g8_2, z, 2).subs(z, -2) - (cos(2) - 6*sin(2))/256) == 0)

# ======================================================================
# ZADANIE 9
# ======================================================================
f9 = (z**2 - 1)/((z + 1 + I)**2 * (z**2 + 4))
res9_2i = simplify(residue(f9, z, 2*I))
doc9_res = (3 - 4*I)/40
check("Z9: Res(2i) == (3-4i)/40", simplify(res9_2i - doc9_res) == 0, f"got {res9_2i}")
I9_upper = simplify(2*pi*I*res9_2i)
doc9_I = pi/5 + 3*pi*I/20
check("Z9: I == pi/5 + 3*pi/20 i", simplify(I9_upper - doc9_I) == 0, f"got {I9_upper}")
# Cross-check via lower half-plane residues (-2*pi*i * sum Res in H-)
res9_m2i = residue(f9, z, -2*I)
res9_m1mi = residue(f9, z, -1 - I)
I9_lower = simplify(-2*pi*I*(res9_m2i + res9_m1mi))
check("Z9: lower half-plane residues match", simplify(I9_lower - doc9_I) == 0, f"got {I9_lower}")
# Numerical integration check
num9 = mp.quad(lambda t: (t**2 - 1)/((t + 1 + 1j)**2 * (t**2 + 4)), [-mp.inf, mp.inf])
err9 = abs(num9 - (mp.pi/5 + 3j*mp.pi/20))
check("Z9: numerical integral check", err9 < 1e-12, f"got {num9}, err={err9}")

print("\n" + "="*60)
if errors:
    print(f"FAILED: {len(errors)} error(s) in propI+II-rozwiazania.tex:")
    for n, d in errors:
        print(f"  - {n}: {d}")
    raise SystemExit(1)
else:
    print("ALL CHECKS PASSED for propI+II-rozwiazania.tex!")
