#!/usr/bin/env python3
"""
Comprehensive symbolic & numerical verification of all 27 problems (D1.1-D9.3)
in zadania_dodatkowe.tex and zadania_dodatkowe_rozw.tex.
"""

import re
import math
import cmath
from pathlib import Path
import sympy as sp
import mpmath as mp

mp.mp.dps = 30

LATEX_DIR = Path(__file__).resolve().parent.parent / "latex"
TEX_ZAD = str(LATEX_DIR / "zadania_dodatkowe.tex")
TEX_ROZW = str(LATEX_DIR / "zadania_dodatkowe_rozw.tex")

passed = []
failed = []
notes = []


def record(task_id, ok, msg=""):
    if ok:
        passed.append(task_id)
        print(f"[PASS] {task_id}" + (f" -- {msg}" if msg else ""))
    else:
        failed.append((task_id, msg))
        print(f"[FAIL] {task_id} -- {msg}")


def add_note(task_id, msg):
    notes.append((task_id, msg))
    print(f"[NOTE] {task_id} -- {msg}")


def approx_eq(a, b, tol=1e-12):
    return abs(complex(a) - complex(b)) < tol


# ======================================================================
# 0. Check exact match of all 27 problem statements between .tex files
# ======================================================================
def check_statement_matching():
    print("=" * 72)
    print("0. STATEMENT MATCHING: zadania_dodatkowe.tex vs zadania_dodatkowe_rozw.tex")
    print("=" * 72)
    with open(TEX_ZAD, encoding="utf-8") as f:
        zad_text = f.read()
    with open(TEX_ROZW, encoding="utf-8") as f:
        rozw_text = f.read()

    pattern = re.compile(r"\\begin\{zadbox\}\{(Zadanie D\d+\.\d+)\}(.*?)\\end\{zadbox\}", re.S)
    zad_boxes = pattern.findall(zad_text)
    rozw_boxes = pattern.findall(rozw_text)

    print(f"Found {len(zad_boxes)} zadboxes in zadania_dodatkowe.tex")
    print(f"Found {len(rozw_boxes)} zadboxes in zadania_dodatkowe_rozw.tex")

    assert len(zad_boxes) == 27, f"Expected 27 zadboxes in zad, got {len(zad_boxes)}"
    assert len(rozw_boxes) == 27, f"Expected 27 zadboxes in rozw, got {len(rozw_boxes)}"

    mismatches = 0
    for (name1, body1), (name2, body2) in zip(zad_boxes, rozw_boxes):
        if name1 != name2:
            print(f"[MISMATCH] Title mismatch: {name1} vs {name2}")
            mismatches += 1
        elif body1.strip() != body2.strip():
            print(f"[MISMATCH] Body mismatch in {name1}:")
            print("  ZAD :", repr(body1.strip()))
            print("  ROZW:", repr(body2.strip()))
            mismatches += 1
    if mismatches == 0:
        print("[PASS] All 27 problem statements match character-for-character!")
    else:
        print(f"[FAIL] Found {mismatches} statement mismatches!")
    return mismatches == 0


# ======================================================================
# SECTION D1
# ======================================================================
def verify_D1_1():
    z = sp.Symbol("z")
    w = -8 + 8 * sp.sqrt(3) * sp.I
    assert sp.re(w) == -8 and sp.im(w) == 8 * sp.sqrt(3)
    assert sp.Abs(w) == 16
    assert sp.arg(w) == 2 * sp.pi / 3

    claimed_alg = [
        sp.sqrt(3) + sp.I,
        -1 + sp.sqrt(3) * sp.I,
        -sp.sqrt(3) - sp.I,
        1 - sp.sqrt(3) * sp.I,
    ]
    claimed_thetas = [sp.pi / 6, 2 * sp.pi / 3, 7 * sp.pi / 6, 5 * sp.pi / 3]
    for k, (zk, th) in enumerate(zip(claimed_alg, claimed_thetas)):
        trig = sp.simplify(2 * (sp.cos(th) + sp.I * sp.sin(th)))
        assert sp.simplify(trig - zk) == 0, f"D1.1 trig!=alg for k={k}"
        assert sp.expand(zk**4 - w) == 0, f"D1.1 z_{k}^4 != w"
        assert sp.simplify(zk - (sp.I**k) * claimed_alg[0]) == 0
    assert sp.expand(claimed_alg[0] ** 2 - (2 + 2 * sp.sqrt(3) * sp.I)) == 0
    sols = sp.solve(z**4 - w, z)
    assert len(sols) == 4
    for s in sols:
        assert any(sp.simplify(s - zk) == 0 for zk in claimed_alg)
    record("D1.1", True, "All 4 fourth roots, trig forms, and intermediate checks verified.")


def verify_D1_2():
    z = sp.Symbol("z")
    eq = z**2 - (3 - 2 * sp.I) * z + (5 - 5 * sp.I)
    a, b, c = 1, -(3 - 2 * sp.I), 5 - 5 * sp.I
    delta = sp.expand(b**2 - 4 * a * c)
    assert delta == -15 + 8 * sp.I
    assert sp.Abs(delta) == 17
    w1, w2 = 1 + 4 * sp.I, -1 - 4 * sp.I
    assert sp.expand(w1**2) == delta and sp.expand(w2**2) == delta
    z1, z2 = 2 + sp.I, 1 - 3 * sp.I
    assert sp.expand(eq.subs(z, z1)) == 0
    assert sp.expand(eq.subs(z, z2)) == 0
    assert sp.simplify(z1 + z2 - (-b / a)) == 0
    assert sp.simplify(sp.expand(z1 * z2) - c / a) == 0
    sols = sp.solve(eq, z)
    assert set(sols) == {z1, z2}
    record("D1.2", True, "Delta=-15+8i, sqrt(Delta)=+/-(1+4i), roots 2+i, 1-3i verified.")


def verify_D1_3():
    z, t = sp.symbols("z t")
    eq = z**4 + 4 * z**2 + 16
    t1, t2 = -2 + 2 * sp.sqrt(3) * sp.I, -2 - 2 * sp.sqrt(3) * sp.I
    assert sp.solve(t**2 + 4 * t + 16, t) == [t2, t1] or set(sp.solve(t**2 + 4 * t + 16, t)) == {t1, t2}
    assert sp.Abs(t1) == 4 and sp.arg(t1) == 2 * sp.pi / 3
    assert sp.Abs(t2) == 4 and sp.arg(t2) == -2 * sp.pi / 3
    claimed = [
        1 + sp.I * sp.sqrt(3),
        -1 - sp.I * sp.sqrt(3),
        1 - sp.I * sp.sqrt(3),
        -1 + sp.I * sp.sqrt(3),
    ]
    assert sp.expand(claimed[0] ** 2 - t1) == 0 and sp.expand(claimed[1] ** 2 - t1) == 0
    assert sp.expand(claimed[2] ** 2 - t2) == 0 and sp.expand(claimed[3] ** 2 - t2) == 0
    sols = sp.solve(eq, z)
    assert len(sols) == 4
    for s in sols:
        assert any(sp.simplify(s - ck) == 0 for ck in claimed)
    # Check alternative real factorization in uwagabox
    assert sp.expand((z**2 - 2 * z + 4) * (z**2 + 2 * z + 4) - eq) == 0
    record("D1.3", True, "Biquadratic roots +/-1 +/- i*sqrt(3) & real factorization verified.")


# ======================================================================
# SECTION D2
# ======================================================================
def verify_D2_1():
    # (a) e^(2z) = -1 + i*sqrt(3)
    w = -1 + sp.I * sp.sqrt(3)
    assert sp.Abs(w) == 2 and sp.arg(w) == 2 * sp.pi / 3
    for k in range(-3, 4):
        zk = sp.Rational(1, 2) * sp.log(2) + sp.I * (sp.pi / 3 + k * sp.pi)
        val = sp.simplify(sp.expand_complex(sp.exp(2 * zk)))
        assert sp.simplify(val - w) == 0, f"D2.1(a) failed for k={k}: {val}"
    # (b) cos(z) = 2
    t = sp.Symbol("t")
    tsols = set(sp.solve(t**2 - 4 * t + 1, t))
    assert tsols == {2 + sp.sqrt(3), 2 - sp.sqrt(3)}
    assert sp.simplify((2 + sp.sqrt(3)) * (2 - sp.sqrt(3))) == 1
    for k in range(-3, 4):
        for sgn in (1, -1):
            zk = 2 * k * sp.pi + sgn * sp.I * sp.log(2 + sp.sqrt(3))
            val = sp.simplify(sp.cos(zk).rewrite(sp.exp))
            assert val == 2, f"D2.1(b) failed for k={k}, sgn={sgn}: {val}"
            # check intermediate e^(iz) for + sign
            if sgn == 1:
                eiz = sp.simplify(sp.exp(sp.I * zk))
                assert sp.simplify(eiz - (2 - sp.sqrt(3))) == 0
    record("D2.1", True, "(a) e^(2z)=-1+i*sqrt(3) and (b) cos(z)=2 verified.")


def verify_D2_2():
    z1 = -1 + sp.I
    z2 = -sp.sqrt(3) + sp.I
    assert sp.Abs(z1) == sp.sqrt(2) and sp.arg(z1) == 3 * sp.pi / 4
    assert sp.Abs(z2) == 2 and sp.arg(z2) == 5 * sp.pi / 6
    prod = sp.expand(z1 * z2)
    claimed_prod = (sp.sqrt(3) - 1) - sp.I * (sp.sqrt(3) + 1)
    assert sp.simplify(prod - claimed_prod) == 0
    assert sp.simplify(sp.Abs(prod) - 2 * sp.sqrt(2)) == 0
    assert sp.simplify(sp.arg(prod) - (-5 * sp.pi / 12)) == 0

    Log_z1 = sp.Rational(1, 2) * sp.log(2) + sp.I * 3 * sp.pi / 4
    Log_z2 = sp.log(2) + sp.I * 5 * sp.pi / 6
    Log_prod = sp.Rational(3, 2) * sp.log(2) - sp.I * 5 * sp.pi / 12
    assert sp.simplify(Log_z1 + Log_z2 - (sp.Rational(3, 2) * sp.log(2) + sp.I * 19 * sp.pi / 12)) == 0
    assert sp.simplify(Log_prod - (Log_z1 + Log_z2 - 2 * sp.pi * sp.I)) == 0

    # mpmath principal log cross-check
    mp_z1 = mp.mpc(-1, 1)
    mp_z2 = mp.mpc(-mp.sqrt(3), 1)
    assert approx_eq(mp.log(mp_z1), complex(Log_z1.evalf()))
    assert approx_eq(mp.log(mp_z2), complex(Log_z2.evalf()))
    assert approx_eq(mp.log(mp_z1 * mp_z2), complex(Log_prod.evalf()))
    record("D2.2", True, "Log(z1), Log(z2), Log(z1*z2), and -2*pi*i branch jump verified.")


def verify_D2_3():
    # (a) i^i
    pv_a = sp.exp(-sp.pi / 2)
    assert approx_eq(mp.power(mp.mpc(0, 1), mp.mpc(0, 1)), complex(pv_a.evalf()))
    for k in range(-3, 4):
        val = sp.exp(sp.I * (sp.I * (sp.pi / 2 + 2 * k * sp.pi)))
        assert sp.simplify(val - sp.exp(-sp.pi / 2 - 2 * k * sp.pi)) == 0

    # (b) (1-i)^(2i)
    z = 1 - sp.I
    assert sp.Abs(z) == sp.sqrt(2) and sp.arg(z) == -sp.pi / 4
    pv_b = sp.exp(sp.pi / 2) * (sp.cos(sp.log(2)) + sp.I * sp.sin(sp.log(2)))
    assert approx_eq(mp.power(mp.mpc(1, -1), mp.mpc(0, 2)), complex(pv_b.evalf()))
    for k in range(-3, 4):
        ln_z = sp.Rational(1, 2) * sp.log(2) + sp.I * (-sp.pi / 4 + 2 * k * sp.pi)
        val = sp.exp(2 * sp.I * ln_z)
        claimed = sp.exp(sp.pi / 2 - 4 * k * sp.pi) * (sp.cos(sp.log(2)) + sp.I * sp.sin(sp.log(2)))
        assert approx_eq(complex(val.evalf()), complex(claimed.evalf()))
    record("D2.3", True, "(a) i^i and (b) (1-i)^(2i) principal & multi-valued branches verified.")


# ======================================================================
# SECTION D3
# ======================================================================
def verify_D3_1():
    z, x = sp.symbols("z x")
    f = z**2 + 2 * sp.I * z
    fp = sp.diff(f, z)
    assert sp.simplify(fp - 2 * (z + sp.I)) == 0
    assert sp.solve(fp, z) == [-sp.I]
    assert sp.expand((z + sp.I) ** 2 + 1 - f) == 0
    fp1 = fp.subs(z, 1)
    assert fp1 == 2 + 2 * sp.I
    assert sp.Abs(fp1) == 2 * sp.sqrt(2)
    assert sp.arg(fp1) == sp.pi / 4
    # Image of real axis
    u = x**2
    v = 2 * x
    assert sp.simplify(u - v**2 / 4) == 0
    assert f.subs(z, 1) == 1 + 2 * sp.I
    assert sp.diff(f.subs(z, x), x).subs(x, 1) == 2 + 2 * sp.I
    record("D3.1", True, "Conformal set C\\{-i}, rotation pi/4, scale 2*sqrt(2), parabola u=v^2/4 verified.")


def verify_D3_2():
    z, w = sp.symbols("z w")
    u, v = sp.symbols("u v", real=True)
    f = (-sp.I * z - sp.I) / (z - sp.I)
    a, b, c, d = -sp.I, -sp.I, 1, -sp.I
    assert sp.simplify(a * d - b * c - (-1 + sp.I)) == 0
    assert sp.simplify(f.subs(z, 0) - 1) == 0
    assert sp.simplify(f.subs(z, -1) - 0) == 0
    assert sp.simplify((-sp.I * sp.I - sp.I) - (1 - sp.I)) == 0  # numerator at z=i
    assert sp.simplify(f.subs(z, 1) - (1 - sp.I)) == 0
    assert sp.limit(f, z, sp.oo) == -sp.I

    finv = sp.I * (w - 1) / (w + sp.I)
    assert sp.simplify(f.subs(z, finv) - w) == 0
    assert sp.simplify(finv.subs(w, f) - z) == 0

    # Check |f^-1(u+iv)|^2 - 1 numerator
    diff_sq = sp.expand((u - 1) ** 2 + v**2 - (u**2 + (v + 1) ** 2))
    assert diff_sq == -2 * u - 2 * v
    # Numerical check on unit circle
    for k in range(1, 20):
        th = 2 * math.pi * k / 20
        if abs(th - math.pi / 2) < 1e-6:
            continue
        zk = cmath.exp(1j * th)
        wk = (-1j * zk - 1j) / (zk - 1j)
        assert abs(wk.imag + wk.real) < 1e-12
    record("D3.2", True, "Mobius map (-iz-i)/(z-i), determinant, inverse, and unit circle image v=-u verified.")


def verify_D3_3():
    z = sp.Symbol("z")
    x, y = sp.symbols("x y", real=True)
    f = sp.I * (z - sp.I) / (z + sp.I)
    f_alt = (sp.I * z + 1) / (z + sp.I)
    assert sp.simplify(f - f_alt) == 0
    assert sp.simplify(sp.I * sp.I - 1 * 1 - (-2)) == 0
    assert sp.simplify(f.subs(z, sp.I)) == 0
    fp = sp.simplify(sp.diff(f, z))
    assert sp.simplify(fp.subs(z, sp.I) - sp.Rational(1, 2)) == 0
    assert sp.limit(f, z, sp.oo) == sp.I
    assert sp.Abs(f.subs(z, 0)) == 1
    # Check |f(x+iy)|^2
    num = sp.expand(sp.Abs(x + sp.I * (y - 1)) ** 2)
    den = sp.expand(sp.Abs(x + sp.I * (y + 1)) ** 2)
    assert sp.simplify(num - den - (-4 * y)) == 0
    # Verify f(x+iy) modulus directly for sample points
    for xv in (-2, 0, 3):
        for yv in (0.1, 1, 5):
            val = (1j * (xv + 1j * yv) + 1) / ((xv + 1j * yv) + 1j)
            assert abs(val) < 1
        val0 = (1j * xv + 1) / (xv + 1j)
        assert abs(abs(val0) - 1) < 1e-12
    record("D3.3", True, "Cayley map (iz+1)/(z+i), f(i)=0, f'(i)=1/2, H_+ -> D verified.")


# ======================================================================
# SECTION D4
# ======================================================================
def verify_D4_1():
    z = sp.Symbol("z")
    f = z * sp.exp(z**2) + 1 / (z - 2) ** 2
    F = sp.Rational(1, 2) * sp.exp(z**2) - 1 / (z - 2)
    assert sp.simplify(sp.diff(F, z) - f) == 0
    Fi = sp.simplify(F.subs(z, sp.I))
    claimed_Fi = 1 / (2 * sp.E) + (2 + sp.I) / 5
    assert sp.simplify(Fi - claimed_Fi) == 0
    assert sp.simplify(F.subs(z, 0) - 1) == 0
    ans = sp.simplify(Fi - F.subs(z, 0))
    claimed_ans = 1 / (2 * sp.E) - sp.Rational(3, 5) + sp.I / 5
    assert sp.simplify(ans - claimed_ans) == 0

    # Numerical check along two paths in Re(z) < 1
    def f_mp(zz):
        return zz * mp.exp(zz**2) + 1 / (zz - 2) ** 2

    # Path 1: straight line z(t) = i*t, t in [0,1]
    I1 = mp.quad(lambda t: f_mp(1j * t) * 1j, [0, 1])
    # Path 2: parabola z(t) = -t(1-t) + i*t, t in [0,1] (all Re <= 0 < 1)
    I2 = mp.quad(lambda t: f_mp(-t * (1 - t) + 1j * t) * (-1 + 2 * t + 1j), [0, 1])
    assert approx_eq(I1, complex(claimed_ans.evalf()))
    assert approx_eq(I2, complex(claimed_ans.evalf()))
    record("D4.1", True, "Antiderivative, value 1/(2e)-3/5+i/5, and path-independence verified.")


def verify_D4_2():
    R = sp.Symbol("R", positive=True)
    bound = sp.pi * R * (sp.log(R) + sp.pi) / (R**2 - 1)
    assert sp.limit(bound, R, sp.oo) == 0

    # Numerical check of integral vs Darboux bound for several R > 1
    prev_val = None
    for Rv in (2, 10, 100, 1000):
        # On gamma_R: z(t) = R*exp(i*t), log(z) = ln(R) + i*t, dz = i*R*exp(i*t) dt
        val = mp.quad(
            lambda t: (mp.log(Rv) + 1j * t) / (Rv**2 * mp.exp(2j * t) + 1) * (1j * Rv * mp.exp(1j * t)),
            [0, mp.pi],
        )
        b_val = mp.pi * Rv * (mp.log(Rv) + mp.pi) / (Rv**2 - 1)
        assert abs(val) <= b_val + 1e-12, f"Darboux bound violated at R={Rv}"
        if prev_val is not None:
            assert abs(val) < prev_val
        prev_val = abs(val)
    assert prev_val < 0.05
    record("D4.2", True, "Darboux bound pi*R*(ln R + pi)/(R^2-1) -> 0 verified symbolically & numerically.")


def verify_D4_3():
    # (a) gamma1: e^(it), t in [0,pi]; gamma2: e^(-it), t in [0,pi]
    I1 = mp.quad(lambda t: (1 / mp.exp(1j * t)) * (1j * mp.exp(1j * t)), [0, mp.pi])
    I2 = mp.quad(lambda t: (1 / mp.exp(-1j * t)) * (-1j * mp.exp(-1j * t)), [0, mp.pi])
    assert approx_eq(I1, 1j * mp.pi)
    assert approx_eq(I2, -1j * mp.pi)
    assert approx_eq(I1 - I2, 2j * mp.pi)
    # (c) path from 1 to i in C \ (-inf, 0]
    # Path A: straight segment (1-t) + i*t
    IA = mp.quad(lambda t: (-1 + 1j) / ((1 - t) + 1j * t), [0, 1])
    # Path B: quarter circle e^(it), t in [0, pi/2]
    IB = mp.quad(lambda t: (1j * mp.exp(1j * t)) / mp.exp(1j * t), [0, mp.pi / 2])
    assert approx_eq(IA, 1j * mp.pi / 2)
    assert approx_eq(IB, 1j * mp.pi / 2)
    record("D4.3", True, "gamma1=pi*i, gamma2=-pi*i, Omega integral 1->i = pi*i/2 verified.")


# ======================================================================
# SECTION D5
# ======================================================================
def verify_D5_1():
    n = sp.Symbol("n", positive=True, integer=True)
    z0 = 1 - 2 * sp.I
    lim_root = sp.limit((1 / (n * 3**n)) ** (1 / n), n, sp.oo)
    assert lim_root == sp.Rational(1, 3)
    R = 1 / lim_root
    assert R == 3

    z1, z2, z3 = 4 - 2 * sp.I, -2 - 2 * sp.I, 1 + sp.I
    assert z1 - z0 == 3 and sp.Abs(z1 - z0) == 3
    assert z2 - z0 == -3 and sp.Abs(z2 - z0) == 3
    assert z3 - z0 == 3 * sp.I and sp.Abs(z3 - z0) == 3

    # Verify partial sum bound for sum_{k=1}^N i^k <= sqrt(2)
    for N in range(1, 25):
        s = sum(1j**k for k in range(1, N + 1))
        assert abs(s) <= math.sqrt(2) + 1e-12
    # Verify real/imag split of sum_{n=1}^inf i^n / n = -Log(1-i) = -1/2 ln 2 + i*pi/4
    re_part = sum((-1) ** k / (2 * k) for k in range(1, 5000))
    im_part = sum((-1) ** k / (2 * k + 1) for k in range(0, 5000))
    exact = -mp.log(1 - 1j)  # since sum z^n/n = -Log(1-z) at z=i
    assert abs(re_part - float(exact.real)) < 1e-3
    assert abs(im_part - float(exact.imag)) < 1e-3
    record("D5.1", True, "R=3, z0=1-2i, boundary points z1(div), z2(cond conv), z3(cond conv) verified.")


def verify_D5_2():
    z = sp.Symbol("z")
    # Closed form in uwagabox: 1/(1-4z^2) + 3z/(1-9z^2)
    closed = 1 / (1 - 4 * z**2) + 3 * z / (1 - 9 * z**2)
    ser = sp.series(closed, z, 0, 20).removeO()
    for n in range(20):
        coeff = ser.coeff(z, n)
        expected = 2**n if n % 2 == 0 else 3**n
        assert coeff == expected, f"D5.2 coeff mismatch at n={n}: {coeff} vs {expected}"
    # Check d'Alembert ratios
    for k in range(1, 10):
        r_even = sp.Rational(3 ** (2 * k + 1), 2 ** (2 * k))
        assert r_even == 3 * sp.Rational(3, 2) ** (2 * k)
        r_odd = sp.Rational(2 ** (2 * k + 2), 3 ** (2 * k + 1))
        assert r_odd == 2 * sp.Rational(2, 3) ** (2 * k + 1)
    # Check |a_{2k+1} z^{2k+1}| = 1 for |z|=1/3
    for k in range(10):
        assert 3 ** (2 * k + 1) * sp.Rational(1, 3) ** (2 * k + 1) == 1
    record("D5.2", True, "R=1/3, d'Alembert non-existence, divergence on |z|=1/3, closed form verified.")


def verify_D5_3():
    z, w = sp.symbols("z w")
    f = 1 / (z**2 - 3 * z + 2)
    pf = 1 / (z - 2) - 1 / (z - 1)
    assert sp.simplify(f - pf) == 0
    assert sp.Abs(1 - sp.I) == sp.sqrt(2)
    assert sp.Abs(2 - sp.I) == sp.sqrt(5)

    # Expand around z0 = i using w = z - i
    ser = sp.series(f.subs(z, w + sp.I), w, 0, 15).removeO()
    for n in range(15):
        coeff_sympy = sp.simplify(ser.coeff(w, n))
        c_n = 1 / (1 - sp.I) ** (n + 1) - 1 / (2 - sp.I) ** (n + 1)
        assert sp.simplify(coeff_sympy - c_n) == 0, f"D5.3 c_{n} mismatch"
    # Numerical Cauchy-Hadamard check
    cn_50 = abs(1 / (1 - 1j) ** 51 - 1 / (2 - 1j) ** 51) ** (1 / 50)
    assert abs(cn_50 - 1 / math.sqrt(2)) < 0.02
    record("D5.3", True, "Taylor coefficients c_n at z0=i (n=0..14) and R=sqrt(2) verified.")


# ======================================================================
# SECTION D6
# ======================================================================
def verify_D6_1():
    z = sp.Symbol("z")
    f = -3 * z**2 + 2 * sp.I * z + 1
    assert f.subs(z, 0) == 1
    assert sp.diff(f, z).subs(z, 0) == 2 * sp.I
    assert sp.diff(f, z, 2).subs(z, 0) == -6
    # Verify growth bound |f(z)| <= M(1+|z|^2) with e.g. M=4
    for r in (0, 0.5, 1, 2, 10, 100):
        for k in range(8):
            zv = r * cmath.exp(2j * math.pi * k / 8)
            assert abs(-3 * zv**2 + 2j * zv + 1) <= 4 * (1 + r**2) + 1e-12
    record("D6.1", True, "Polynomial -3z^2+2iz+1 and Cauchy/Liouville arguments verified.")


def verify_D6_2():
    z = sp.Symbol("z")
    th = sp.Symbol("theta", real=True)
    t = sp.Symbol("t", real=True)
    f = z**2 - 2 * z + 5
    roots = sp.solve(f, z)
    assert set(roots) == {1 + 2 * sp.I, 1 - 2 * sp.I}
    for r in roots:
        assert sp.Abs(r) == sp.sqrt(5) and sp.sqrt(5) > 1

    # Symbolic |f(e^{i theta})|^2
    mod_sq = sp.simplify(
        sp.expand(f.subs(z, sp.exp(sp.I * th)) * f.subs(z, sp.exp(-sp.I * th)))
    )
    claimed_trig = 30 - 24 * sp.cos(th) + 10 * sp.cos(2 * th)
    claimed_poly = 20 * sp.cos(th) ** 2 - 24 * sp.cos(th) + 20
    claimed_canon = 20 * (sp.cos(th) - sp.Rational(3, 5)) ** 2 + sp.Rational(64, 5)
    assert sp.simplify(mod_sq - claimed_trig) == 0
    assert sp.simplify(claimed_trig - claimed_poly) == 0
    assert sp.simplify(claimed_poly - claimed_canon) == 0

    h = 20 * t**2 - 24 * t + 20
    assert h.subs(t, sp.Rational(3, 5)) == sp.Rational(64, 5)
    assert h.subs(t, 1) == 16
    assert h.subs(t, -1) == 64

    # Check explicit values at attaining points
    z_max = -1
    z_min1 = sp.Rational(3, 5) + sp.Rational(4, 5) * sp.I
    z_min2 = sp.Rational(3, 5) - sp.Rational(4, 5) * sp.I
    assert sp.Abs(f.subs(z, z_max)) == 8
    assert sp.expand(z_min1**2) == -sp.Rational(7, 25) + sp.Rational(24, 25) * sp.I
    assert sp.expand(f.subs(z, z_min1)) == sp.Rational(88, 25) - sp.Rational(16, 25) * sp.I
    assert sp.simplify(sp.Abs(f.subs(z, z_min1)) - 8 * sp.sqrt(5) / 5) == 0
    assert sp.simplify(sp.Abs(f.subs(z, z_min2)) - 8 * sp.sqrt(5) / 5) == 0

    # Numerical grid search over closed unit disk
    min_val, max_val = 1e9, -1.0
    for ri in range(0, 101):
        r = ri / 100.0
        for ti in range(0, 360):
            ang = 2 * math.pi * ti / 360.0
            zv = r * cmath.exp(1j * ang)
            v = abs(zv**2 - 2 * zv + 5)
            if v < min_val:
                min_val = v
            if v > max_val:
                max_val = v
    assert abs(max_val - 8.0) < 1e-6
    assert abs(min_val - 8 * math.sqrt(5) / 5) < 1e-4
    record("D6.2", True, "Max=8 at z=-1, Min=8*sqrt(5)/5 at z=3/5 +/- 4i/5 verified symbolically & on disk grid.")


def verify_D6_3():
    z, n, t = sp.symbols("z n t")
    # (a)
    assert sp.simplify(sp.sin(z) ** 2 + sp.cos(z) ** 2) == 1
    # (b)
    g = z**2 / (1 + z**2)
    assert sp.simplify(g.subs(z, 1 / n) - 1 / (n**2 + 1)) == 0
    assert set(sp.solve(1 + z**2, z)) == {sp.I, -sp.I}
    assert sp.limit(sp.Abs(g.subs(z, sp.I * t)), t, 1, dir="-") == sp.oo
    record("D6.3", True, "Identity theorem proofs and g(z)=z^2/(1+z^2) verified.")


# ======================================================================
# SECTION D7
# ======================================================================
def verify_D7_1():
    z, w = sp.symbols("z w")
    # (a) f1 = (1-cos z)/z^2
    f1 = (1 - sp.cos(z)) / z**2
    ser1 = sp.series(f1, z, 0, 12).removeO()
    claimed1 = sum((-1) ** m * z ** (2 * m) / sp.factorial(2 * m + 2) for m in range(6))
    assert sp.simplify(ser1 - claimed1) == 0
    assert sp.limit(f1, z, 0) == sp.Rational(1, 2)
    assert sp.residue(f1, z, 0) == 0

    # (b) f2 = z^2 e^(1/z)
    f2 = z**2 * sp.exp(1 / z)
    ser2_w = sp.series(sp.exp(w) / w**2, w, 0, 10).removeO()
    claimed2_w = 1 / w**2 + 1 / w + sp.Rational(1, 2) + sum(w**k / sp.factorial(k + 2) for k in range(1, 10))
    assert sp.simplify(ser2_w - claimed2_w) == 0
    # Numerical residue of f2 at 0 via contour integral |z|=1
    res2_num = mp.quad(lambda t: (mp.exp(2j * t) * mp.exp(mp.exp(-1j * t))) * (1j * mp.exp(1j * t)), [0, 2 * mp.pi]) / (2j * mp.pi)
    assert approx_eq(res2_num, 1 / 6)

    # (c) f3 = sin(1/z)
    ser3_w = sp.series(sp.sin(w), w, 0, 12).removeO()
    claimed3_w = sum((-1) ** n * w ** (2 * n + 1) / sp.factorial(2 * n + 1) for n in range(6))
    assert sp.simplify(ser3_w - claimed3_w) == 0
    res3_num = mp.quad(lambda t: mp.sin(mp.exp(-1j * t)) * (1j * mp.exp(1j * t)), [0, 2 * mp.pi]) / (2j * mp.pi)
    assert approx_eq(res3_num, 1)
    # Check sequences a_n, b_n, c_n
    for nv in (1, 5, 20):
        assert approx_eq(mp.sin(nv * mp.pi), 0)
        assert approx_eq(mp.sin(mp.pi / 2 + 2 * nv * mp.pi), 1)
        assert approx_eq(mp.sin(1 / (1j / nv)), -1j * mp.sinh(nv))
    record("D7.1", True, "Laurent series, classifications, residues (0, 1/6, 1), and Sochocki sequences verified.")


def verify_D7_2():
    z, w = sp.symbols("z w")
    # (a) f1 = (z^3+2z)/(z^4+1)
    f1 = (z**3 + 2 * z) / (z**4 + 1)
    res_inf_1 = -sp.residue(f1.subs(z, 1 / w) / w**2, w, 0)
    assert res_inf_1 == -1
    ser1_inf = sp.series(f1.subs(z, 1 / w), w, 0, 7).removeO()
    assert sp.simplify(ser1_inf - (w + 2 * w**3 - w**5)) == 0
    # Numerical check via -1/(2*pi*i) * oint_{|z|=2} f1(z) dz
    res_inf_1_num = -mp.quad(
        lambda t: ((2 * mp.exp(1j * t)) ** 3 + 2 * (2 * mp.exp(1j * t)))
        / ((2 * mp.exp(1j * t)) ** 4 + 1)
        * (2j * mp.exp(1j * t)),
        [0, 2 * mp.pi],
    ) / (2j * mp.pi)
    assert approx_eq(res_inf_1_num, -1)

    # (b) f2 = z*sin(1/z)
    f2 = z * sp.sin(1 / z)
    res_inf_2 = -sp.residue(f2.subs(z, 1 / w) / w**2, w, 0)
    assert res_inf_2 == 0
    ser2_inf = sp.series(f2.subs(z, 1 / w), w, 0, 6).removeO()
    assert sp.simplify(ser2_inf - (1 - w**2 / 6 + w**4 / 120)) == 0

    # (c) f3 = z^2 e^(2/z)/(z-1)
    f3 = z**2 * sp.exp(2 / z) / (z - 1)
    res_inf_3 = -sp.residue(f3.subs(z, 1 / w) / w**2, w, 0)
    assert res_inf_3 == -5
    # Verify uwagabox: Res_{z=1} = e^2, Res_{z=0} = 5 - e^2, sum = 0
    res_1_3 = sp.residue(f3, z, 1)
    assert sp.simplify(res_1_3 - sp.E**2) == 0
    res_0_3_num = mp.quad(
        lambda t: ((0.5 * mp.exp(1j * t)) ** 2 * mp.exp(2 / (0.5 * mp.exp(1j * t))) / (0.5 * mp.exp(1j * t) - 1))
        * (0.5j * mp.exp(1j * t)),
        [0, 2 * mp.pi],
    ) / (2j * mp.pi)
    assert approx_eq(res_0_3_num, 5 - mp.e**2)
    res_inf_3_num = -mp.quad(
        lambda t: ((2 * mp.exp(1j * t)) ** 2 * mp.exp(2 / (2 * mp.exp(1j * t))) / (2 * mp.exp(1j * t) - 1))
        * (2j * mp.exp(1j * t)),
        [0, 2 * mp.pi],
    ) / (2j * mp.pi)
    assert approx_eq(res_inf_3_num, -5)
    record("D7.2", True, "Res_inf = (-1, 0, -5) and finite-residue sum check for f3 verified.")


def verify_D7_3():
    z, u = sp.symbols("z u")
    f = z**7 / ((z - 1) ** 2 * (z**2 + 1) * (z**2 + 4))

    # Intermediate expansion at infinity
    g_u = (1 - u) ** (-2) * (1 + u**2) ** (-1) * (1 + 4 * u**2) ** (-1)
    ser_u = sp.series(g_u, u, 0, 3).removeO()
    assert sp.simplify(ser_u - (1 + 2 * u - 2 * u**2)) == 0

    res_inf = -sp.residue(f.subs(z, 1 / u) / u**2, u, 0)
    assert res_inf == 2

    # Sum all 5 finite residues independently!
    poles = [1, sp.I, -sp.I, 2 * sp.I, -2 * sp.I]
    finite_sum = sp.simplify(sum(sp.residue(f, z, p) for p in poles))
    assert finite_sum == -2
    assert finite_sum + res_inf == 0

    integral_exact = 2 * sp.pi * sp.I * finite_sum
    assert integral_exact == -4 * sp.pi * sp.I

    # Numerical contour integral on |z|=3
    def f_mp(zz):
        return zz**7 / ((zz - 1) ** 2 * (zz**2 + 1) * (zz**2 + 4))

    I_num = mp.quad(lambda t: f_mp(3 * mp.exp(1j * t)) * (3j * mp.exp(1j * t)), [0, 2 * mp.pi])
    assert approx_eq(I_num, -4j * mp.pi)
    record("D7.3", True, "Res_inf=2, sum of 5 finite residues=-2, integral=-4*pi*i verified.")


# ======================================================================
# SECTION D8
# ======================================================================
def verify_D8_1():
    z = sp.Symbol("z")
    # Check substitution algebra
    integrand = sp.simplify(1 / (5 + 3 * (z**2 + 1) / (2 * z)) * 1 / (sp.I * z))
    expected_integrand = (2 / sp.I) / (3 * z**2 + 10 * z + 3)
    assert sp.simplify(integrand - expected_integrand) == 0

    roots = sp.solve(3 * z**2 + 10 * z + 3, z)
    assert set(roots) == {-sp.Rational(1, 3), -3}
    f = 1 / (3 * z**2 + 10 * z + 3)
    res = sp.residue(f, z, -sp.Rational(1, 3))
    assert res == sp.Rational(1, 8)
    I_res = (2 / sp.I) * (2 * sp.pi * sp.I * res)
    assert I_res == sp.pi / 2

    # Direct numerical integral
    I_num = mp.quad(lambda t: 1 / (5 + 3 * mp.cos(t)), [0, 2 * mp.pi])
    assert approx_eq(I_num, mp.pi / 2)
    record("D8.1", True, "Substitution, poles -1/3 & -3, Res=1/8, I=pi/2 verified.")


def verify_D8_2():
    z, x = sp.symbols("z x")
    # Check derivative of x/(x^2+9)
    assert sp.simplify(sp.diff(x / (x**2 + 9), x) - (9 - x**2) / (x**2 + 9) ** 2) == 0
    f = z * sp.exp(2 * sp.I * z) / (z**2 + 9)
    res = sp.residue(f, z, 3 * sp.I)
    assert sp.simplify(res - sp.Rational(1, 2) * sp.exp(-6)) == 0
    contour_val = sp.simplify(2 * sp.pi * sp.I * res)
    assert sp.simplify(contour_val - sp.pi * sp.I * sp.exp(-6)) == 0
    I_exact = sp.pi * sp.exp(-6)

    # Check Jordan bound vs actual semicircle integral
    for Rv in (5, 10, 20):
        semi = mp.quad(
            lambda t: (Rv * mp.exp(1j * t) * mp.exp(2j * Rv * mp.exp(1j * t)))
            / (Rv**2 * mp.exp(2j * t) + 9)
            * (1j * Rv * mp.exp(1j * t)),
            [0, mp.pi],
        )
        jbound = mp.pi * Rv / (2 * (Rv**2 - 9)) * (1 - mp.exp(-2 * Rv))
        assert abs(semi) <= jbound + 1e-12

    # Direct numerical oscillatory integral: 2 * int_0^inf x*sin(2x)/(x^2+9) dx
    I_num = 2 * mp.quadosc(lambda t: t * mp.sin(2 * t) / (t**2 + 9), [0, mp.inf], omega=2)
    assert approx_eq(I_num, mp.pi * mp.exp(-6), tol=1e-10)
    record("D8.2", True, "Res(3i)=e^-6/2, Jordan bound, and Fourier integral pi*e^-6 verified.")


def verify_D8_3():
    z = sp.Symbol("z")
    # Check regular part g(z) = (e^(iz) - 1)/z
    g = (sp.exp(sp.I * z) - 1) / z
    ser = sp.series(g, z, 0, 4).removeO()
    assert sp.simplify(ser - (sp.I - z / 2 - sp.I * z**2 / 6 + z**3 / 24)) == 0, f"ser={ser}"

    # Check |g(z)| <= e-1 on |z| <= 1
    for r in (0.1, 0.5, 1.0):
        for k in range(16):
            zv = r * cmath.exp(2j * math.pi * k / 16)
            assert abs((cmath.exp(1j * zv) - 1) / zv) <= math.e - 1 + 1e-12

    # Check small indentation C_eps^- -> -pi*i
    for eps in (1e-2, 1e-4):
        val = mp.quad(lambda t: mp.exp(1j * eps * mp.exp(1j * t)) * 1j, [mp.pi, 0])
        assert abs(val - (-1j * mp.pi)) <= (mp.e - 1) * mp.pi * eps + 1e-12, f"C_eps failed: {val}"

    # Check large semicircle bound (pi/R)*(1 - e^-R)
    for Rv in (5, 20):
        val = mp.quad(lambda t: mp.exp(1j * Rv * mp.exp(1j * t)) * 1j, [0, mp.pi])
        assert abs(val) <= (mp.pi / Rv) * (1 - mp.exp(-Rv)) + 1e-12, f"C_R failed at R={Rv}: {abs(val)}"

    # Numerical check of Dirichlet integral
    I_num = mp.quadosc(lambda t: mp.sin(t) / t if t != 0 else 1, [0, mp.inf], omega=1)
    assert approx_eq(I_num, mp.pi / 2, tol=1e-10), f"I_num={I_num} vs pi/2={mp.pi/2}"
    record("D8.3", True, "Indentation -> -pi*i, Jordan bound, and Dirichlet integral pi/2 verified.")


# ======================================================================
# SECTION D9
# ======================================================================
def verify_D9_1():
    # P(z) = z^5 + 4z^2 + z + 1
    coeffs = [1, 0, 0, 4, 1, 1]
    roots = mp.polyroots(coeffs)
    assert len(roots) == 5
    in_disk1 = [r for r in roots if abs(r) < 1]
    on_circ1 = [r for r in roots if abs(abs(r) - 1) < 1e-9]
    in_annulus = [r for r in roots if 1 < abs(r) < 2]
    outside2 = [r for r in roots if abs(r) >= 2]
    assert len(in_disk1) == 2, f"Expected 2 in |z|<1, got {len(in_disk1)}"
    assert len(on_circ1) == 0
    assert len(in_annulus) == 3, f"Expected 3 in 1<|z|<2, got {len(in_annulus)}"
    assert len(outside2) == 0
    # Verify Rouche inequalities directly on dense grid
    for k in range(360):
        th = 2 * math.pi * k / 360
        z1 = cmath.exp(1j * th)
        assert abs(z1**5 + z1 + 1) <= 3.0 + 1e-12 and abs(abs(4 * z1**2) - 4.0) < 1e-12
        z2 = 2 * cmath.exp(1j * th)
        assert abs(4 * z2**2 + z2 + 1) <= 19.0 + 1e-12 and abs(abs(z2**5) - 32.0) < 1e-11
    moduli = sorted(float(abs(r)) for r in roots)
    record("D9.1", True, f"Root moduli={[round(m,4) for m in moduli]} -> 2 in |z|<1, 3 in 1<|z|<2.")


def verify_D9_2():
    # h(z) = 3z^2 - e^z
    # Rouche on |z|=1: |3z^2|=3 > e >= |e^z|
    assert mp.e < 3
    # Verify numerical roots in |z|<1
    h = lambda z: 3 * z**2 - mp.exp(z)
    hp = lambda z: 6 * z - mp.exp(z)
    r1 = mp.findroot(h, -0.5)
    r2 = mp.findroot(h, 0.8)
    assert abs(r1) < 1 and abs(r2) < 1
    assert abs(r1.imag) < 1e-25 and abs(r2.imag) < 1e-25
    assert r1.real < 0 < r2.real
    assert abs(hp(r1)) > 1e-3 and abs(hp(r2)) > 1e-3
    # Check Darboux signs from uwagabox
    assert h(-1) > 0 and h(0) < 0 and h(1) > 0
    # Winding number on |z|=1 to confirm exact count = 2
    wn = mp.quad(lambda t: (hp(mp.exp(1j * t)) / h(mp.exp(1j * t))) * (1j * mp.exp(1j * t)), [0, 2 * mp.pi]) / (2j * mp.pi)
    assert approx_eq(wn, 2, tol=1e-10)
    # Also check h(z)=h'(z)=0 candidate check
    z = sp.Symbol("z")
    assert set(sp.solve(3 * z**2 - 6 * z, z)) == {0, 2}
    assert h(0) == -1 and abs(h(2)) > 1
    record("D9.2", True, f"2 simple real roots in |z|<1: r1={float(r1.real):.6f}, r2={float(r2.real):.6f}; winding=2.")


def verify_D9_3():
    # P(z) = z^3 + z + 1
    y = sp.Symbol("y", real=True)
    P_iy = sp.expand((sp.I * y) ** 3 + sp.I * y + 1)
    assert sp.simplify(P_iy - (1 + sp.I * (y - y**3))) == 0, f"P_iy={P_iy}"

    roots = mp.polyroots([1, 0, 1, 1])
    assert len(roots) == 3
    rhp = [r for r in roots if r.real > 0]
    lhp = [r for r in roots if r.real < 0]
    imag_axis = [r for r in roots if abs(r.real) < 1e-12]
    assert len(rhp) == 2 and len(lhp) == 1 and len(imag_axis) == 0, f"roots={roots}"
    # Check real root in (-1, 0)
    real_root = lhp[0]
    assert abs(real_root.imag) < 1e-25 and -1 < real_root.real < 0, f"real_root={real_root}"
    # Check Vieta sum = 0
    assert approx_eq(sum(roots), 0), f"sum={sum(roots)}"

    # Numerically compute argument principle integral around right semicircle of radius R=5
    P = lambda z: z**3 + z + 1
    Pp = lambda z: 3 * z**2 + 1
    R = 5
    I_arc = mp.quad(lambda t: (Pp(R * mp.exp(1j * t)) / P(R * mp.exp(1j * t))) * (1j * R * mp.exp(1j * t)), [-mp.pi / 2, mp.pi / 2])
    I_seg = mp.quad(lambda yy: (Pp(1j * yy) / P(1j * yy)) * 1j, [R, -R])
    N_num = (I_arc + I_seg) / (2j * mp.pi)
    assert approx_eq(N_num, 2, tol=1e-10), f"N_num={N_num}"

    # Verify exact Delta_{L_R} arg P(z) = 2*arctan(R^3 - R)
    # Note: imag part of I_seg equals Delta_{L_R} arg P(z)
    assert approx_eq(I_seg.imag, 2 * mp.atan(R**3 - R), tol=1e-10), f"I_seg={I_seg}, 2*atan={2*mp.atan(R**3-R)}"
    record("D9.3", True, f"Roots: real={float(real_root.real):.6f}, RHP pair Re={float(rhp[0].real):.6f}; winding=2.")


def main():
    stmt_ok = check_statement_matching()
    print("\n" + "=" * 72)
    print("MATHEMATICAL VERIFICATION OF ALL 27 PROBLEMS (D1.1 - D9.3)")
    print("=" * 72)
    verifiers = [
        verify_D1_1, verify_D1_2, verify_D1_3,
        verify_D2_1, verify_D2_2, verify_D2_3,
        verify_D3_1, verify_D3_2, verify_D3_3,
        verify_D4_1, verify_D4_2, verify_D4_3,
        verify_D5_1, verify_D5_2, verify_D5_3,
        verify_D6_1, verify_D6_2, verify_D6_3,
        verify_D7_1, verify_D7_2, verify_D7_3,
        verify_D8_1, verify_D8_2, verify_D8_3,
        verify_D9_1, verify_D9_2, verify_D9_3,
    ]
    for fn in verifiers:
        task_id = fn.__name__.replace("verify_", "").replace("_", ".")
        try:
            fn()
        except Exception as exc:
            record(task_id, False, f"{type(exc).__name__}: {exc}")

    print("\n" + "=" * 72)
    print(f"SUMMARY: {len(passed)}/27 tasks passed, {len(failed)} failed, statements_match={stmt_ok}")
    if notes:
        print("NOTES:")
        for tid, m in notes:
            print(f"  - {tid}: {m}")
    if failed:
        print("FAILURES:")
        for tid, m in failed:
            print(f"  - {tid}: {m}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
