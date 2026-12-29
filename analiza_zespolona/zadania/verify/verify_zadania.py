import re
import sys
from pathlib import Path
import sympy as sp
import mpmath as mp

mp.mp.dps = 35

LATEX_DIR = Path(__file__).resolve().parent.parent / "latex"
ZADANIA_PATH = str(LATEX_DIR / "zadania.tex")
ROZW_PATH = str(LATEX_DIR / "zdania_rozw.tex")

errors = []
warnings = []
passed_tasks = []


def record_error(task_id, msg):
    errors.append((task_id, msg))
    print(f"  [FAIL] {task_id}: {msg}")


def record_warning(task_id, msg):
    warnings.append((task_id, msg))
    print(f"  [WARN] {task_id}: {msg}")


def check(task_id, condition, msg):
    if not condition:
        record_error(task_id, msg)
    return bool(condition)


def extract_zadboxes(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    pattern = re.compile(r"\\begin\{zadbox\}\{([^}]+)\}(.*?)\\end\{zadbox\}", re.S)
    result = {}
    for m in pattern.finditer(text):
        title = m.group(1).strip()
        body = m.group(2).strip()
        start_line = text[:m.start()].count("\n") + 1
        end_line = text[:m.end()].count("\n") + 1
        result[title] = (body, start_line, end_line)
    return result


def verify_statement_matching():
    print("=== 0. Verifying problem statement matching between zadania.tex and zdania_rozw.tex ===")
    z_boxes = extract_zadboxes(ZADANIA_PATH)
    r_boxes = extract_zadboxes(ROZW_PATH)
    check("MATCH", len(z_boxes) == 40, f"zadania.tex has {len(z_boxes)} zadboxes, expected 40")
    check("MATCH", len(r_boxes) == 40, f"zdania_rozw.tex has {len(r_boxes)} zadboxes, expected 40")
    check("MATCH", list(z_boxes.keys()) == list(r_boxes.keys()),
          f"Keys differ: {set(z_boxes.keys()) ^ set(r_boxes.keys())}")
    mismatches = 0
    for key in z_boxes:
        if key not in r_boxes:
            continue
        zb, zl1, zl2 = z_boxes[key]
        rb, rl1, rl2 = r_boxes[key]
        if zb != rb:
            mismatches += 1
            record_error(key, f"Statement mismatch! zadania.tex L{zl1}-{zl2} vs zdania_rozw.tex L{rl1}-{rl2}:\n"
                              f"  zadania: {zb!r}\n  rozw:    {rb!r}")
    if mismatches == 0:
        print("  All 40 zadbox statements match byte-for-byte!")


def verify_section_1():
    print("\n=== Section 1: De Moivre powers (1.1 - 1.5) ===")
    I = sp.I
    pi = sp.pi
    sqrt = sp.sqrt

    # 1.1
    t = "1.1"
    z = -sqrt(3)/2 + I/2
    ok = True
    ok &= check(t, sp.simplify(sp.Abs(z) - 1) == 0, "r != 1")
    ok &= check(t, sp.simplify(sp.arg(z) - 5*pi/6) == 0, "arg != 5pi/6")
    val = sp.expand(z**20)
    ok &= check(t, sp.simplify(sp.re(val) - (-sp.Rational(1, 2))) == 0, f"Re={sp.re(val)}")
    ok &= check(t, sp.simplify(sp.im(val) - sqrt(3)/2) == 0, f"Im={sp.im(val)}")
    # Intermediate reduced angle
    ok &= check(t, sp.simplify(20*5*pi/6 - 50*pi/3) == 0, "20*5pi/6")
    ok &= check(t, sp.simplify(sp.cos(50*pi/3) - (-sp.Rational(1, 2))) == 0, "cos(50pi/3)")
    ok &= check(t, sp.simplify(sp.sin(50*pi/3) - sqrt(3)/2) == 0, "sin(50pi/3)")
    if ok: passed_tasks.append(t)

    # 1.2
    t = "1.2"
    z = -1 - I
    ok = True
    ok &= check(t, sp.simplify(sp.Abs(z) - sqrt(2)) == 0, "r != sqrt(2)")
    ok &= check(t, sp.simplify(sp.arg(z) - (-3*pi/4)) == 0, "arg != -3pi/4")
    ok &= check(t, sp.simplify(sqrt(2)**14 - 128) == 0, "r^14 != 128")
    ok &= check(t, sp.simplify(14*(-3*pi/4) - (-21*pi/2)) == 0, "n*phi")
    val = sp.expand(z**14)
    ok &= check(t, sp.simplify(sp.re(val) - 0) == 0, f"Re={sp.re(val)}")
    ok &= check(t, sp.simplify(sp.im(val) - (-128)) == 0, f"Im={sp.im(val)}")
    if ok: passed_tasks.append(t)

    # 1.3
    t = "1.3"
    z = sqrt(3) - I
    ok = True
    ok &= check(t, sp.simplify(sp.Abs(z) - 2) == 0, "r != 2")
    ok &= check(t, sp.simplify(sp.arg(z) - (-pi/6)) == 0, "arg != -pi/6")
    ok &= check(t, sp.simplify(2**(-9) - sp.Rational(1, 512)) == 0, "2^-9")
    ok &= check(t, sp.simplify((-9)*(-pi/6) - 3*pi/2) == 0, "n*phi")
    val = sp.simplify(z**(-9))
    ok &= check(t, sp.simplify(sp.re(val) - 0) == 0, f"Re={sp.re(val)}")
    ok &= check(t, sp.simplify(sp.im(val) - (-sp.Rational(1, 512))) == 0, f"Im={sp.im(val)}")
    if ok: passed_tasks.append(t)

    # 1.4
    t = "1.4"
    z1 = 1 + I
    z2 = 1 - I*sqrt(3)
    ok = True
    ok &= check(t, sp.simplify(sp.Abs(z1) - sqrt(2)) == 0 and sp.simplify(sp.arg(z1) - pi/4) == 0, "z1 polar")
    ok &= check(t, sp.simplify(sp.Abs(z2) - 2) == 0 and sp.simplify(sp.arg(z2) - (-pi/3)) == 0, "z2 polar")
    ok &= check(t, sp.simplify(3*pi - (-8*pi/3) - 17*pi/3) == 0, "angle diff")
    val = sp.simplify(z1**12 / z2**8)
    ok &= check(t, sp.simplify(sp.re(val) - sp.Rational(1, 8)) == 0, f"Re={sp.re(val)}")
    ok &= check(t, sp.simplify(sp.im(val) - (-sqrt(3)/8)) == 0, f"Im={sp.im(val)}")
    if ok: passed_tasks.append(t)

    # 1.5
    t = "1.5"
    z1 = -1 + I*sqrt(3)
    z2 = -sqrt(2) - I*sqrt(2)
    ok = True
    ok &= check(t, sp.simplify(sp.Abs(z1) - 2) == 0 and sp.simplify(sp.arg(z1) - 2*pi/3) == 0, "z1 polar")
    ok &= check(t, sp.simplify(sp.Abs(z2) - 2) == 0 and sp.simplify(sp.arg(z2) - (-3*pi/4)) == 0, "z2 polar")
    ok &= check(t, sp.simplify(14*pi/3 + 9*pi/2 - 55*pi/6) == 0, "angle diff")
    val = sp.simplify(z1**7 / z2**6)
    ok &= check(t, sp.simplify(sp.re(val) - (-sqrt(3))) == 0, f"Re={sp.re(val)}")
    ok &= check(t, sp.simplify(sp.im(val) - (-1)) == 0, f"Im={sp.im(val)}")
    if ok: passed_tasks.append(t)


def mobius_numeric_test(task_id, f_num, finv_num, in_E, in_img_C, pole=None, excluded_w=None):
    """Test 400 random-like deterministic points in C for forward & inverse membership."""
    ok = True
    # deterministic grid + spiral points
    pts = []
    for k in range(-10, 11):
        for m in range(-10, 11):
            pts.append(mp.mpc(k * 0.43 + 0.13, m * 0.47 - 0.09))
    for z in pts:
        if pole is not None and abs(z - pole) < 1e-9:
            continue
        w = f_num(z)
        if in_E(z):
            if not in_img_C(w):
                record_error(task_id, f"Numeric forward fail: z={z} in E, f(z)={w} NOT in claimed f(E)")
                ok = False
                break
        else:
            # Make sure z is not on boundary (within tolerance)
            pass
    for w in pts:
        if excluded_w is not None and abs(w - excluded_w) < 1e-9:
            continue
        z = finv_num(w)
        if in_img_C(w):
            if not in_E(z):
                record_error(task_id, f"Numeric inverse fail: w={w} in claimed f(E), f^-1(w)={z} NOT in E")
                ok = False
                break
    return ok


def verify_section_2():
    print("\n=== Section 2: Möbius transformations (2.1 - 2.5) ===")
    z, w = sp.symbols("z w")
    u, v = sp.symbols("u v", real=True)
    I = sp.I

    # 2.1
    t = "2.1"
    f = (z - 1) / (z + 1)
    finv = (1 + w) / (1 - w)
    ok = True
    ok &= check(t, sp.simplify(f.subs(z, finv) - w) == 0, "f(finv(w)) != w")
    expr = sp.simplify(finv.subs(w, u + I*v))
    re_expr = sp.simplify(sp.re(expr) - (1 - u**2 - v**2)/((1 - u)**2 + v**2))
    im_expr = sp.simplify(sp.im(expr) - 2*v/((1 - u)**2 + v**2))
    ok &= check(t, re_expr == 0 and im_expr == 0, f"Re/Im mismatch: {re_expr}, {im_expr}")
    # Test points
    ok &= check(t, f.subs(z, 0) == -1 and sp.simplify(f.subs(z, I) - I) == 0 and f.subs(z, 1) == 0, "test pts")
    ok &= mobius_numeric_test(t, lambda z: (z-1)/(z+1), lambda w: (1+w)/(1-w),
                              lambda z: z.real > 0, lambda w: abs(w) < 1, pole=-1, excluded_w=1)
    if ok: passed_tasks.append(t)

    # 2.2
    t = "2.2"
    f = (z + I) / (z - 2*I)
    finv = I*(2*w + 1) / (w - 1)
    ok = True
    ok &= check(t, sp.simplify(f.subs(z, finv) - w) == 0, "f(finv(w)) != w")
    expr = finv.subs(w, u + I*v)
    re_num = -2*v*(u - 1) + v*(2*u + 1)
    im_num = (2*u + 1)*(u - 1) + 2*v**2
    denom = (u - 1)**2 + v**2
    ok &= check(t, sp.simplify(sp.re(expr) - re_num/denom) == 0, "re(finv) mismatch")
    ok &= check(t, sp.simplify(sp.im(expr) - im_num/denom) == 0, "im(finv) mismatch")
    ok &= check(t, sp.simplify(im_num - 2*denom - (3*u - 3)) == 0, "inequality step mismatch")
    # Test points
    ok &= check(t, sp.simplify(f.subs(z, 1 + 2*I) - (1 + 3*I)) == 0, "f(1+2i)")
    ok &= check(t, sp.simplify(f.subs(z, 0) - (-sp.Rational(1, 2))) == 0, "f(0)")
    ok &= mobius_numeric_test(t, lambda z: (z+1j)/(z-2j), lambda w: 1j*(2*w+1)/(w-1),
                              lambda z: z.imag < 2, lambda w: w.real < 1, pole=2j, excluded_w=1)
    if ok: passed_tasks.append(t)

    # 2.3
    t = "2.3"
    f = z / (z - (1 + I))
    finv = (1 + I)*w / (w - 1)
    ok = True
    ok &= check(t, sp.simplify(f.subs(z, finv) - w) == 0, "f(finv(w)) != w")
    ok &= check(t, sp.simplify((1 - I)*finv - 2*w/(w - 1)) == 0, "(1-i)*finv")
    expr = (2*w/(w - 1)).subs(w, u + I*v)
    denom = (u - 1)**2 + v**2
    ok &= check(t, sp.simplify(sp.re(expr) - 2*(u*(u-1) + v**2)/denom) == 0, "re(2w/(w-1))")
    ok &= check(t, sp.simplify(sp.im(expr) - 2*(v*(u-1) - u*v)/denom) == 0, "im(2w/(w-1))")
    ok &= check(t, sp.simplify(2*(u**2 - u + v**2) - denom - (u**2 + v**2 - 1)) == 0, "ineq step")
    # Test points
    ok &= check(t, sp.simplify(f.subs(z, 1) - I) == 0, "f(1)")
    ok &= check(t, sp.simplify(f.subs(z, I) - (-I)) == 0, "f(i)")
    ok &= check(t, sp.simplify(f.subs(z, 2 + 2*I) - 2) == 0, "f(2+2i)")
    ok &= mobius_numeric_test(t, lambda z: z/(z-(1+1j)), lambda w: (1+1j)*w/(w-1),
                              lambda z: (z.real + z.imag > 1) and abs(z-(1+1j)) > 1e-12,
                              lambda w: abs(w) > 1, pole=1+1j, excluded_w=1)
    if ok: passed_tasks.append(t)

    # 2.4
    t = "2.4"
    f = (z + I) / (z - 2)
    finv = (2*w + I) / (w - 1)
    ok = True
    ok &= check(t, sp.simplify(f.subs(z, finv) - w) == 0, "f(finv(w)) != w")
    ok &= check(t, sp.simplify((finv - 1) - (w + 1 + I)/(w - 1)) == 0, "finv-1")
    lhs = (u + 1)**2 + (v + 1)**2
    rhs = (u - 1)**2 + v**2
    ok &= check(t, sp.simplify(lhs - rhs - (4*u + 2*v + 1)) == 0, "ineq diff")
    # Test points
    ok &= check(t, sp.simplify(f.subs(z, 0) - (-I/2)) == 0, "f(0)")
    ok &= check(t, sp.simplify(f.subs(z, 1 + I) - (1 - 3*I)/2) == 0, "f(1+i)")
    ok &= check(t, sp.simplify(f.subs(z, 1) - (-1 - I)) == 0, "f(1)")
    ok &= mobius_numeric_test(t, lambda z: (z+1j)/(z-2), lambda w: (2*w+1j)/(w-1),
                              lambda z: abs(z - 1) < 1, lambda w: 4*w.real + 2*w.imag < -1, pole=2, excluded_w=1)
    if ok: passed_tasks.append(t)

    # 2.5
    t = "2.5"
    f = (z + 2) / (z - 1)
    finv = (w + 2) / (w - 1)
    ok = True
    ok &= check(t, sp.simplify(f.subs(z, finv) - w) == 0, "f(finv(w)) != w")
    # (u+2)^2 + v^2 > 4((u-1)^2 + v^2) <=> 3u^2 - 12u + 3v^2 < 0 <=> (u-2)^2 + v^2 < 4
    diff = 4*((u - 1)**2 + v**2) - ((u + 2)**2 + v**2)
    ok &= check(t, sp.simplify(diff - 3*((u - 2)**2 + v**2 - 4)) == 0, "circle equation")
    # Test points
    ok &= check(t, sp.simplify(f.subs(z, 2) - 4) == 0, "f(2)")
    ok &= check(t, sp.simplify(f.subs(z, -2) - 0) == 0, "f(-2)")
    ok &= check(t, sp.simplify(f.subs(z, 2*I) - (2 - 6*I)/5) == 0, "f(2i)")
    ok &= check(t, sp.simplify(sp.Abs((2 - 6*I)/5 - 2) - 2) == 0, "|f(2i)-2|")
    ok &= check(t, sp.simplify(f.subs(z, 4) - 2) == 0, "f(4)")
    ok &= mobius_numeric_test(t, lambda z: (z+2)/(z-1), lambda w: (w+2)/(w-1),
                              lambda z: abs(z) > 2, lambda w: (abs(w - 2) < 2) and abs(w - 1) > 1e-12,
                              pole=1, excluded_w=1)
    if ok: passed_tasks.append(t)


def verify_section_3():
    print("\n=== Section 3: Cauchy-Riemann equations & holomorphicity (3.1 - 3.5) ===")
    x, y = sp.symbols("x y", real=True)
    I = sp.I
    z = x + I*y
    zb = x - I*y

    # 3.1
    t = "3.1"
    u = x**3 - 3*x*y**2 - 2*x + 1
    v = 3*x**2*y - y**3 - 2*y
    ok = True
    ux, uy = sp.diff(u, x), sp.diff(u, y)
    vx, vy = sp.diff(v, x), sp.diff(v, y)
    ok &= check(t, sp.simplify(ux - (3*x**2 - 3*y**2 - 2)) == 0, "ux")
    ok &= check(t, sp.simplify(uy - (-6*x*y)) == 0, "uy")
    ok &= check(t, sp.simplify(vx - 6*x*y) == 0, "vx")
    ok &= check(t, sp.simplify(vy - (3*x**2 - 3*y**2 - 2)) == 0, "vy")
    ok &= check(t, sp.simplify(ux - vy) == 0 and sp.simplify(uy + vx) == 0, "CR")
    ok &= check(t, sp.expand((u + I*v) - (z**3 - 2*z + 1)) == 0, "explicit f(z)")
    ok &= check(t, sp.expand((ux + I*vx) - (3*z**2 - 2)) == 0, "f'(z)")
    if ok: passed_tasks.append(t)

    # 3.2
    t = "3.2"
    u = sp.exp(2*x)*sp.cos(2*y) - y
    v = sp.exp(2*x)*sp.sin(2*y) + x
    ok = True
    ux, uy = sp.diff(u, x), sp.diff(u, y)
    vx, vy = sp.diff(v, x), sp.diff(v, y)
    ok &= check(t, sp.simplify(ux - 2*sp.exp(2*x)*sp.cos(2*y)) == 0, "ux")
    ok &= check(t, sp.simplify(uy - (-2*sp.exp(2*x)*sp.sin(2*y) - 1)) == 0, "uy")
    ok &= check(t, sp.simplify(vx - (2*sp.exp(2*x)*sp.sin(2*y) + 1)) == 0, "vx")
    ok &= check(t, sp.simplify(vy - 2*sp.exp(2*x)*sp.cos(2*y)) == 0, "vy")
    ok &= check(t, sp.simplify(ux - vy) == 0 and sp.simplify(uy + vx) == 0, "CR")
    f_explicit = sp.exp(2*z) + I*z
    ok &= check(t, sp.simplify(sp.expand_complex(f_explicit) - (u + I*v)) == 0, "explicit f(z)")
    if ok: passed_tasks.append(t)

    # 3.3
    t = "3.3"
    u = x**2 - y**2 - 2*x
    v = -2*x*y + 2*y
    ok = True
    ux, uy = sp.diff(u, x), sp.diff(u, y)
    vx, vy = sp.diff(v, x), sp.diff(v, y)
    ok &= check(t, sp.simplify(ux - (2*x - 2)) == 0, "ux")
    ok &= check(t, sp.simplify(uy - (-2*y)) == 0, "uy")
    ok &= check(t, sp.simplify(vx - (-2*y)) == 0, "vx")
    ok &= check(t, sp.simplify(vy - (-2*x + 2)) == 0, "vy")
    sol = sp.solve([ux - vy, uy + vx], (x, y))
    ok &= check(t, sol == {x: 1, y: 0}, f"CR sol={sol}")
    ok &= check(t, (ux + I*vx).subs({x: 1, y: 0}) == 0, "f'(1) != 0")
    ok &= check(t, sp.expand((u + I*v) - (zb**2 - 2*zb)) == 0, "explicit zb^2 - 2zb")
    if ok: passed_tasks.append(t)

    # 3.4
    t = "3.4"
    u = x**2 + y**2 + 2*x
    v = 2*x*y + 2*y
    ok = True
    ux, uy = sp.diff(u, x), sp.diff(u, y)
    vx, vy = sp.diff(v, x), sp.diff(v, y)
    ok &= check(t, sp.simplify(ux - (2*x + 2)) == 0 and sp.simplify(uy - 2*y) == 0, "ux, uy")
    ok &= check(t, sp.simplify(vx - 2*y) == 0 and sp.simplify(vy - (2*x + 2)) == 0, "vx, vy")
    ok &= check(t, sp.simplify(ux - vy) == 0, "ux - vy != 0")
    ok &= check(t, sp.simplify((uy + vx) - 4*y) == 0, "uy + vx != 4y")
    ok &= check(t, sp.simplify((ux + I*vx).subs(y, 0) - (2*x + 2)) == 0, "f'(x)")
    if ok: passed_tasks.append(t)

    # 3.5
    t = "3.5"
    u = sp.exp(x)*sp.cos(y)
    v = -sp.exp(x)*sp.sin(y)
    ok = True
    ux, uy = sp.diff(u, x), sp.diff(u, y)
    vx, vy = sp.diff(v, x), sp.diff(v, y)
    ok &= check(t, sp.simplify((ux - vy) - 2*sp.exp(x)*sp.cos(y)) == 0, "ux - vy")
    ok &= check(t, sp.simplify((uy + vx) - (-2*sp.exp(x)*sp.sin(y))) == 0, "uy + vx")
    ok &= check(t, sp.simplify((ux - vy)**2 + (uy + vx)**2 - 4*sp.exp(2*x)) == 0, "sum of squares > 0")
    ok &= check(t, sp.simplify(sp.expand_complex(sp.exp(zb)) - (u + I*v)) == 0, "e^{conj(z)}")
    if ok: passed_tasks.append(t)


def verify_section_4():
    print("\n=== Section 4: Harmonic conjugates (4.1 - 4.4) ===")
    x, y = sp.symbols("x y", real=True)
    C = sp.symbols("C", real=True)
    I = sp.I
    z = x + I*y

    # 4.1
    t = "4.1"
    u = x**4 - 6*x**2*y**2 + y**4 - 3*x**2 + 3*y**2 + 2*x
    v = 4*x**3*y - 4*x*y**3 - 6*x*y + 2*y + C
    ok = True
    ok &= check(t, sp.simplify(sp.diff(u, x) - (4*x**3 - 12*x*y**2 - 6*x + 2)) == 0, "ux")
    ok &= check(t, sp.simplify(sp.diff(u, y) - (-12*x**2*y + 4*y**3 + 6*y)) == 0, "uy")
    ok &= check(t, sp.simplify(sp.diff(u, x, 2) - (12*x**2 - 12*y**2 - 6)) == 0, "uxx")
    ok &= check(t, sp.simplify(sp.diff(u, y, 2) - (-12*x**2 + 12*y**2 + 6)) == 0, "uyy")
    ok &= check(t, sp.simplify(sp.diff(u, x, 2) + sp.diff(u, y, 2)) == 0, "lapl u")
    ok &= check(t, sp.simplify(sp.diff(u, x) - sp.diff(v, y)) == 0, "CR1")
    ok &= check(t, sp.simplify(sp.diff(u, y) + sp.diff(v, x)) == 0, "CR2")
    ok &= check(t, sp.expand((u + I*v) - (z**4 - 3*z**2 + 2*z + I*C)) == 0, "explicit f(z)")
    if ok: passed_tasks.append(t)

    # 4.2
    t = "4.2"
    v = 3*x**2*y - y**3 + 2*x*y - y
    u = x**3 - 3*x*y**2 + x**2 - y**2 - x + 2
    ok = True
    ok &= check(t, sp.simplify(sp.diff(v, x) - (6*x*y + 2*y)) == 0, "vx")
    ok &= check(t, sp.simplify(sp.diff(v, y) - (3*x**2 - 3*y**2 + 2*x - 1)) == 0, "vy")
    ok &= check(t, sp.simplify(sp.diff(v, x, 2) - 6*y) == 0, "vxx")
    ok &= check(t, sp.simplify(sp.diff(v, y, 2) - (-6*y)) == 0, "vyy")
    ok &= check(t, sp.simplify(sp.diff(v, x, 2) + sp.diff(v, y, 2)) == 0, "lapl v")
    ok &= check(t, sp.simplify(sp.diff(u, x) - sp.diff(v, y)) == 0, "CR1")
    ok &= check(t, sp.simplify(sp.diff(u, y) + sp.diff(v, x)) == 0, "CR2")
    ok &= check(t, (u + I*v).subs({x: 1, y: 0}) == 3, "f(1) != 3")
    ok &= check(t, sp.expand((u + I*v) - (z**3 + z**2 - z + 2)) == 0, "explicit f(z)")
    if ok: passed_tasks.append(t)

    # 4.3
    t = "4.3"
    u = sp.exp(x)*(x*sp.cos(y) - y*sp.sin(y))
    v = sp.exp(x)*(x*sp.sin(y) + y*sp.cos(y)) + 1
    ok = True
    ok &= check(t, sp.simplify(sp.diff(u, x) - sp.exp(x)*((x+1)*sp.cos(y) - y*sp.sin(y))) == 0, "ux")
    ok &= check(t, sp.simplify(sp.diff(u, y) - (-sp.exp(x)*((x+1)*sp.sin(y) + y*sp.cos(y)))) == 0, "uy")
    ok &= check(t, sp.simplify(sp.diff(u, x, 2) - sp.exp(x)*((x+2)*sp.cos(y) - y*sp.sin(y))) == 0, "uxx")
    ok &= check(t, sp.simplify(sp.diff(u, y, 2) - (-sp.exp(x)*((x+2)*sp.cos(y) - y*sp.sin(y)))) == 0, "uyy")
    ok &= check(t, sp.simplify(sp.diff(u, x, 2) + sp.diff(u, y, 2)) == 0, "lapl u")
    ok &= check(t, sp.simplify(sp.diff(u, x) - sp.diff(v, y)) == 0, "CR1")
    ok &= check(t, sp.simplify(sp.diff(u, y) + sp.diff(v, x)) == 0, "CR2")
    ok &= check(t, (u + I*v).subs({x: 0, y: 0}) == I, "f(0) != i")
    ok &= check(t, sp.simplify(sp.expand_complex(z*sp.exp(z) + I) - (u + I*v)) == 0, "explicit f(z)")
    if ok: passed_tasks.append(t)

    # 4.4
    t = "4.4"
    xp = sp.symbols("xp", positive=True)
    u = xp/(xp**2 + y**2) + sp.Rational(1, 2)*sp.log(xp**2 + y**2)
    v = -y/(xp**2 + y**2) + sp.atan(y/xp) + C
    ok = True
    ux = sp.diff(u, xp)
    uy = sp.diff(u, y)
    uxx = sp.diff(u, xp, 2)
    uyy = sp.diff(u, y, 2)
    ok &= check(t, sp.simplify(ux - ((y**2 - xp**2)/(xp**2 + y**2)**2 + xp/(xp**2 + y**2))) == 0, "ux")
    ok &= check(t, sp.simplify(uy - (-2*xp*y/(xp**2 + y**2)**2 + y/(xp**2 + y**2))) == 0, "uy")
    ok &= check(t, sp.simplify(uxx - ((2*xp**3 - 6*xp*y**2)/(xp**2 + y**2)**3 + (y**2 - xp**2)/(xp**2 + y**2)**2)) == 0, "uxx")
    ok &= check(t, sp.simplify(uyy - ((-2*xp**3 + 6*xp*y**2)/(xp**2 + y**2)**3 + (xp**2 - y**2)/(xp**2 + y**2)**2)) == 0, "uyy")
    ok &= check(t, sp.simplify(uxx + uyy) == 0, "lapl u")
    ok &= check(t, sp.simplify(sp.diff(v, y) - ux) == 0, "CR1")
    ok &= check(t, sp.simplify(sp.diff(v, xp) + uy) == 0, "CR2")
    # Numeric check of 1/z + Log(z) on right half-plane
    for xstr, ystr in [("0.5", "0.3"), ("2.0", "-3.5"), ("0.1", "-0.05"), ("4.0", "0.0")]:
        xval, yval = mp.mpf(xstr), mp.mpf(ystr)
        zv = mp.mpc(xval, yval)
        f_closed = 1/zv + mp.log(zv)
        u_num = xval/(xval**2 + yval**2) + mp.mpf("0.5")*mp.log(xval**2 + yval**2)
        v_num = -yval/(xval**2 + yval**2) + mp.atan(yval/xval)
        ok &= check(t, abs(f_closed - mp.mpc(u_num, v_num)) < mp.mpf("1e-30"),
                    f"4.4 closed form mismatch at {zv}: diff={abs(f_closed - mp.mpc(u_num, v_num))}")
    if ok: passed_tasks.append(t)


def verify_section_5():
    print("\n=== Section 5: Contour integrals from parameterization (5.1 - 5.5) ===")
    t_sym = sp.symbols("t", real=True)
    I = sp.I
    pi = sp.pi

    # 5.1
    t = "5.1"
    zt = (1 + 2*t_sym) + I*(-1 + 4*t_sym)
    zpt = sp.diff(zt, t_sym)
    ok = True
    ok &= check(t, zt.subs(t_sym, 0) == 1 - I and zt.subs(t_sym, 1) == 3 + 3*I, "endpoints")
    integrand = (2*(1 + 2*t_sym) + I*(-1 + 4*t_sym)) * zpt
    val = sp.integrate(integrand, (t_sym, 0, 1))
    ok &= check(t, sp.simplify(val - (4 + 18*I)) == 0, f"val={val}")
    # mpmath check
    num = mp.quad(lambda s: (2*(1 + 2*s) + 1j*(-1 + 4*s))*(2 + 4j), [0, 1])
    ok &= check(t, abs(num - (4 + 18j)) < 1e-25, f"num={num}")
    if ok: passed_tasks.append(t)

    # 5.2
    t = "5.2"
    I1 = sp.integrate(t_sym**2 * 1, (t_sym, 0, 2))
    I2 = sp.integrate((4 + t_sym**2) * I, (t_sym, 0, 2))
    ok = True
    ok &= check(t, I1 == sp.Rational(8, 3), f"I1={I1}")
    ok &= check(t, I2 == sp.Rational(32, 3)*I, f"I2={I2}")
    ok &= check(t, sp.simplify(I1 + I2 - (sp.Rational(8, 3) + sp.Rational(32, 3)*I)) == 0, "sum")
    num = mp.quad(lambda s: abs(s)**2 * 1, [0, 2]) + mp.quad(lambda s: abs(2 + 1j*s)**2 * 1j, [0, 2])
    ok &= check(t, abs(num - (mp.mpf(8)/3 + 1j*mp.mpf(32)/3)) < 1e-25, f"num={num}")
    if ok: passed_tasks.append(t)

    # 5.3
    t = "5.3"
    zt = 2*sp.exp(I*t_sym)
    zpt = sp.diff(zt, t_sym)
    zbt = 2*sp.exp(-I*t_sym)
    ok = True
    ok &= check(t, zt.subs(t_sym, 0) == 2 and zt.subs(t_sym, pi) == -2, "endpoints")
    val = sp.integrate(zbt**2 * zpt, (t_sym, 0, pi))
    ok &= check(t, sp.simplify(val - 16) == 0, f"val={val}")
    num = mp.quad(lambda s: mp.conj(2*mp.exp(1j*s))**2 * (2j*mp.exp(1j*s)), [0, mp.pi])
    ok &= check(t, abs(num - 16) < 1e-25, f"num={num}")
    if ok: passed_tasks.append(t)

    # 5.4
    t = "5.4"
    zt = 1 + 3*sp.exp(I*t_sym)
    zpt = sp.diff(zt, t_sym)
    imz = 3*sp.sin(t_sym)
    ok = True
    val = sp.integrate(imz * zpt, (t_sym, 0, 2*pi))
    ok &= check(t, sp.simplify(val - (-9*pi)) == 0, f"val={val}")
    num = mp.quad(lambda s: mp.im(1 + 3*mp.exp(1j*s)) * (3j*mp.exp(1j*s)), [0, 2*mp.pi])
    ok &= check(t, abs(num - (-9*mp.pi)) < 1e-25, f"num={num}")
    if ok: passed_tasks.append(t)

    # 5.5
    t = "5.5"
    # CW orientation: z(t) = 2*e^{-it}
    zt = 2*sp.exp(-I*t_sym)
    zpt = sp.diff(zt, t_sym)
    zbt = 2*sp.exp(I*t_sym)
    ok = True
    ok &= check(t, sp.simplify(zt * zbt**2 * zpt - (-16*I)) == 0, "integrand != -16i")
    val = sp.integrate(zt * zbt**2 * zpt, (t_sym, 0, 2*pi))
    ok &= check(t, sp.simplify(val - (-32*pi*I)) == 0, f"val={val}")
    num = mp.quad(lambda s: (2*mp.exp(-1j*s)) * mp.conj(2*mp.exp(-1j*s))**2 * (-2j*mp.exp(-1j*s)), [0, 2*mp.pi])
    ok &= check(t, abs(num - (-32j*mp.pi)) < 1e-25, f"num={num}")
    if ok: passed_tasks.append(t)


def contour_integral_circle_mp(f_mp, center, radius, ccw=True):
    sign = 1 if ccw else -1
    def integrand(s):
        z = center + radius * mp.exp(sign * 1j * s)
        dz = sign * 1j * radius * mp.exp(sign * 1j * s)
        return f_mp(z) * dz
    return mp.quad(integrand, [0, 2*mp.pi])


def verify_section_6():
    print("\n=== Section 6: Cauchy integral formula & derivatives (6.1 - 6.4) ===")
    z = sp.symbols("z")
    I = sp.I
    pi = sp.pi

    # 6.1
    t = "6.1"
    f = sp.exp(2*z) / (z**2 - 4)
    g = sp.exp(2*z) / (z + 2)
    ok = True
    ok &= check(t, abs(2 - 2) < 1 and abs(-2 - 2) > 1, "singularity positions")
    ans = 2*pi*I * g.subs(z, 2)
    claimed = pi*I*sp.exp(4)/2
    ok &= check(t, sp.simplify(ans - claimed) == 0, f"ans={ans}, claimed={claimed}")
    num = contour_integral_circle_mp(lambda w: mp.exp(2*w)/(w**2 - 4), 2, 1, ccw=True)
    ok &= check(t, abs(num - mp.pi*1j*mp.exp(4)/2) < 1e-24, f"num={num}")
    if ok: passed_tasks.append(t)

    # 6.2
    t = "6.2"
    g = sp.sin(pi*z) / (z + 1)
    gp = sp.diff(g, z)
    ok = True
    ok &= check(t, abs(1 - 1) < 1 and abs(-1 - 1) > 1, "singularity positions")
    ok &= check(t, sp.simplify(gp.subs(z, 1) - (-pi/2)) == 0, f"g'(1)={gp.subs(z, 1)}")
    # CW orientation => minus sign
    ans = -2*pi*I * gp.subs(z, 1)
    claimed = pi**2 * I
    ok &= check(t, sp.simplify(ans - claimed) == 0, f"ans={ans}, claimed={claimed}")
    num = contour_integral_circle_mp(lambda w: mp.sin(mp.pi*w)/((w - 1)**2 * (w + 1)), 1, 1, ccw=False)
    ok &= check(t, abs(num - mp.pi**2 * 1j) < 1e-24, f"num={num}")
    if ok: passed_tasks.append(t)

    # 6.3
    t = "6.3"
    g = sp.exp(I*z) / (z + 2*I)
    gpp = sp.diff(g, z, 2)
    ok = True
    ok &= check(t, abs(1j - 1j) < 2 and abs(-2j - 1j) > 2, "singularity positions")
    ok &= check(t, sp.simplify(gpp.subs(z, I) - 17*I/(27*sp.E)) == 0, f"g''(i)={sp.simplify(gpp.subs(z, I))}")
    ans = (2*pi*I / 2) * gpp.subs(z, I)
    claimed = -17*pi / (27*sp.E)
    ok &= check(t, sp.simplify(ans - claimed) == 0, f"ans={ans}, claimed={claimed}")
    num = contour_integral_circle_mp(lambda w: mp.exp(1j*w)/((w - 1j)**3 * (w + 2j)), 1j, 2, ccw=True)
    ok &= check(t, abs(num - (-17*mp.pi/(27*mp.e))) < 1e-24, f"num={num}")
    if ok: passed_tasks.append(t)

    # 6.4
    t = "6.4"
    ok = True
    ok &= check(t, abs(1j) < 2 and abs(-1j) < 2, "singularity positions")
    ok &= check(t, sp.simplify(1/((z - I)*(z + I)) - (1/(2*I))*(1/(z - I) - 1/(z + I))) == 0, "PF")
    ans = (1/(2*I)) * (2*pi*I*sp.exp(pi*I/2) - 2*pi*I*sp.exp(-pi*I/2))
    claimed = 2*pi*I
    ok &= check(t, sp.simplify(ans - claimed) == 0, f"ans={ans}, claimed={claimed}")
    num = contour_integral_circle_mp(lambda w: mp.exp(mp.pi*w/2)/((w - 1j)*(w + 1j)), 0, 2, ccw=True)
    ok &= check(t, abs(num - 2j*mp.pi) < 1e-24, f"num={num}")
    if ok: passed_tasks.append(t)


def verify_section_7():
    print("\n=== Section 7: Laurent series expansions (7.1 - 7.4) ===")
    z, w = sp.symbols("z w")

    # 7.1: f(z) = (5z-1)/((z-1)(z+4)), 1 < |z| < 4
    t = "7.1"
    f = (5*z - 1) / ((z - 1)*(z + 4))
    ok = True
    ok &= check(t, sp.simplify(f - (sp.Rational(4, 5)/(z - 1) + sp.Rational(21, 5)/(z + 4))) == 0, "PF")
    for zv in [mp.mpc(1.8, 0.9), mp.mpc(-2.1, 1.3), mp.mpc(0.5, -2.2)]:
        exact = (5*zv - 1)/((zv - 1)*(zv + 4))
        s1 = mp.nsum(lambda k: mp.mpf(4)/5 * zv**(-k), [1, mp.inf])
        s2 = mp.nsum(lambda n: mp.mpf(21)*((-1)**n)/(5 * mp.power(4, n+1)) * zv**n, [0, mp.inf])
        ok &= check(t, abs(exact - (s1 + s2)) < 1e-25, f"series mismatch at {zv}: err={abs(exact-(s1+s2))}")
    if ok: passed_tasks.append(t)

    # 7.2: f(z) = (2z+3)/((z+1)(z-3)), |z| > 3
    t = "7.2"
    f = (2*z + 3) / ((z + 1)*(z - 3))
    ok = True
    ok &= check(t, sp.simplify(f - (-sp.Rational(1, 4)/(z + 1) + sp.Rational(9, 4)/(z - 3))) == 0, "PF")
    for zv in [mp.mpc(4.5, 1.2), mp.mpc(-5.0, -2.0), mp.mpc(0.1, 6.0)]:
        exact = (2*zv + 3)/((zv + 1)*(zv - 3))
        s = mp.nsum(lambda k: (mp.power(3, k+1) + (-1)**k)/4 * zv**(-k), [1, mp.inf])
        ok &= check(t, abs(exact - s) < 1e-25, f"series mismatch at {zv}: err={abs(exact-s)}")
    if ok: passed_tasks.append(t)

    # 7.3: f(z) = 1/((z-2)(z+3)), 1 < |z-1| < 4
    t = "7.3"
    f = 1 / ((z - 2)*(z + 3))
    fw = f.subs(z, w + 1)
    ok = True
    ok &= check(t, sp.simplify(fw - (sp.Rational(1, 5)/(w - 1) - sp.Rational(1, 5)/(w + 4))) == 0, "PF")
    for wv in [mp.mpc(1.7, 0.8), mp.mpc(-2.0, 1.5), mp.mpc(0.3, -2.5)]:
        zv = wv + 1
        exact = 1/((zv - 2)*(zv + 3))
        s1 = mp.nsum(lambda k: mp.mpf(1)/5 * (zv - 1)**(-k), [1, mp.inf])
        s2 = mp.nsum(lambda n: ((-1)**n)/(5 * mp.power(4, n+1)) * (zv - 1)**n, [0, mp.inf])
        ok &= check(t, abs(exact - (s1 - s2)) < 1e-25, f"series mismatch at {zv}: err={abs(exact-(s1-s2))}")
    if ok: passed_tasks.append(t)

    # 7.4: f(z) = z/((z+2)^2 (z-3)), 0 < |z+2| < 5
    t = "7.4"
    f = z / ((z + 2)**2 * (z - 3))
    fw = f.subs(z, w - 2)
    ok = True
    ok &= check(t, sp.simplify(fw - (sp.Rational(2, 5)/w**2 - sp.Rational(3, 25)/w + sp.Rational(3, 25)/(w - 5))) == 0, "PF")
    for wv in [mp.mpc(0.5, 0.7), mp.mpc(-2.2, 1.1), mp.mpc(1.5, -2.0)]:
        zv = wv - 2
        exact = zv / ((zv + 2)**2 * (zv - 3))
        s = (mp.mpf(2)/5)*(zv+2)**(-2) - (mp.mpf(3)/25)*(zv+2)**(-1) - mp.nsum(lambda n: mp.mpf(3)/mp.power(5, n+3) * (zv+2)**n, [0, mp.inf])
        ok &= check(t, abs(exact - s) < 1e-25, f"series mismatch at {zv}: err={abs(exact-s)}")
    if ok: passed_tasks.append(t)


def numerical_residue(f_mp, z0, eps=0.05):
    val = contour_integral_circle_mp(f_mp, z0, eps, ccw=True)
    return val / (2j * mp.pi)


def verify_section_8():
    print("\n=== Section 8: Singularities, classification, residues (8.1 - 8.4) ===")
    z = sp.symbols("z")
    pi = sp.pi

    # 8.1
    t = "8.1"
    f = sp.sin(pi*z) / (z * (z - 1)**2 * (2*z - 1))
    ok = True
    # z1 = 0: removable, lim = -pi, res = 0
    lim0 = sp.limit(f, z, 0)
    res0 = sp.residue(f, z, 0)
    ok &= check(t, sp.simplify(lim0 - (-pi)) == 0, f"lim0={lim0}")
    ok &= check(t, res0 == 0, f"res0={res0}")
    # z2 = 1: simple pole, res = -pi
    s1 = sp.series(f, z, 1, 1).removeO()
    res1 = sp.residue(f, z, 1)
    ok &= check(t, sp.simplify(res1 - (-pi)) == 0, f"res1={res1}")
    ok &= check(t, sp.limit((z - 1)*f, z, 1) == -pi, "simple pole at 1")
    # z3 = 1/2: simple pole, res = 4
    res_half = sp.residue(f, z, sp.Rational(1, 2))
    ok &= check(t, sp.simplify(res_half - 4) == 0, f"res_half={res_half}")
    ok &= check(t, sp.limit((z - sp.Rational(1, 2))*f, z, sp.Rational(1, 2)) == 4, "simple pole at 1/2")
    # Numerical cross-check
    f_mp = lambda w: mp.sin(mp.pi*w) / (w * (w - 1)**2 * (2*w - 1))
    ok &= check(t, abs(numerical_residue(f_mp, 0, 0.1) - 0) < 1e-24, "num res 0")
    ok &= check(t, abs(numerical_residue(f_mp, 1, 0.1) - (-mp.pi)) < 1e-24, "num res 1")
    ok &= check(t, abs(numerical_residue(f_mp, 0.5, 0.1) - 4) < 1e-24, "num res 1/2")
    if ok: passed_tasks.append(t)

    # 8.2
    t = "8.2"
    f = sp.exp(z)*(1 - sp.cos(z)) / z**4
    ok = True
    ser = sp.series(f, z, 0, 1).removeO()
    expected_ser = sp.Rational(1, 2)/z**2 + sp.Rational(1, 2)/z + sp.Rational(5, 24)
    ok &= check(t, sp.simplify(ser - expected_ser) == 0, f"series={ser}")
    res0 = sp.residue(f, z, 0)
    ok &= check(t, res0 == sp.Rational(1, 2), f"res0={res0}")
    f_mp = lambda w: mp.exp(w)*(1 - mp.cos(w)) / w**4
    ok &= check(t, abs(numerical_residue(f_mp, 0, 0.2) - mp.mpf("0.5")) < 1e-24, "num res 0")
    if ok: passed_tasks.append(t)

    # 8.3
    t = "8.3"
    f = sp.exp(z) / ((z - 1)**3 * (z + 1))
    ok = True
    res_m1 = sp.residue(f, z, -1)
    res_p1 = sp.residue(f, z, 1)
    ok &= check(t, sp.simplify(res_m1 - (-1/(8*sp.E))) == 0, f"res(-1)={res_m1}")
    ok &= check(t, sp.simplify(res_p1 - sp.E/8) == 0, f"res(1)={res_p1}")
    # Check intermediate g''(1) = e/4
    g = sp.exp(z)/(z + 1)
    ok &= check(t, sp.simplify(sp.diff(g, z, 2).subs(z, 1) - sp.E/4) == 0, "g''(1)")
    f_mp = lambda w: mp.exp(w) / ((w - 1)**3 * (w + 1))
    ok &= check(t, abs(numerical_residue(f_mp, -1, 0.2) - (-1/(8*mp.e))) < 1e-24, "num res -1")
    ok &= check(t, abs(numerical_residue(f_mp, 1, 0.2) - (mp.e/8)) < 1e-24, "num res 1")
    if ok: passed_tasks.append(t)

    # 8.4
    t = "8.4"
    f = (z**2 + 3*z)*sp.sin(1/z)
    ok = True
    # Check Laurent coefficients via substitution u = 1/z
    u = sp.symbols("u")
    fu = (1/u**2 + 3/u)*sp.sin(u)
    ser_u = sp.series(fu, u, 0, 6).removeO()
    # u^{-1} + 3 - u/6 - 3*u^2/6 + u^3/120 + 3*u^4/120 - ...
    expected_u = 1/u + 3 - sp.Rational(1, 6)*u - sp.Rational(3, 6)*u**2 + sp.Rational(1, 120)*u**3 + sp.Rational(3, 120)*u**4 - sp.Rational(1, 5040)*u**5
    ok &= check(t, sp.simplify(ser_u - expected_u) == 0, f"Laurent mismatch: {ser_u}")
    res0 = sp.Poly(ser_u * u, u).nth(2)  # coeff of u^1 in ser_u (i.e. z^-1)
    ok &= check(t, res0 == -sp.Rational(1, 6), f"res0={res0}")
    f_mp = lambda w: (w**2 + 3*w)*mp.sin(1/w)
    ok &= check(t, abs(numerical_residue(f_mp, 0, 0.5) - (-mp.mpf(1)/6)) < 1e-24, "num res 0")
    if ok: passed_tasks.append(t)


def verify_section_9():
    print("\n=== Section 9: Improper integrals via residues (9.1 - 9.4) ===")
    z, x = sp.symbols("z x")
    I = sp.I
    pi = sp.pi

    # 9.1
    t = "9.1"
    f = z**2 / ((z**2 + 1)*(z**2 + 9))
    ok = True
    r1 = sp.residue(f, z, I)
    r2 = sp.residue(f, z, 3*I)
    ok &= check(t, sp.simplify(r1 - I/16) == 0, f"res(i)={r1}")
    ok &= check(t, sp.simplify(r2 - (-3*I/16)) == 0, f"res(3i)={r2}")
    ans = sp.simplify(2*pi*I*(r1 + r2))
    ok &= check(t, sp.simplify(ans - pi/4) == 0, f"ans={ans}")
    sym_int = sp.integrate(f.subs(z, x), (x, -sp.oo, sp.oo))
    ok &= check(t, sp.simplify(sym_int - pi/4) == 0, f"sym_int={sym_int}")
    num = mp.quad(lambda s: s**2 / ((s**2 + 1)*(s**2 + 9)), [-mp.inf, mp.inf])
    ok &= check(t, abs(num - mp.pi/4) < 1e-20, f"num={num}")
    if ok: passed_tasks.append(t)

    # 9.2
    t = "9.2"
    f = (z**2 + 1) / (z**2 + 4)**2
    ok = True
    g = (z**2 + 1) / (z + 2*I)**2
    gp = sp.simplify(sp.diff(g, z))
    ok &= check(t, sp.simplify(gp - (4*I*z - 2)/(z + 2*I)**3) == 0, f"g'(z)={gp}")
    r1 = sp.residue(f, z, 2*I)
    ok &= check(t, sp.simplify(r1 - (-5*I/32)) == 0, f"res(2i)={r1}")
    ans = sp.simplify(2*pi*I*r1)
    ok &= check(t, sp.simplify(ans - 5*pi/16) == 0, f"ans={ans}")
    sym_int = sp.integrate(f.subs(z, x), (x, -sp.oo, sp.oo))
    ok &= check(t, sp.simplify(sym_int - 5*pi/16) == 0, f"sym_int={sym_int}")
    num = mp.quad(lambda s: (s**2 + 1) / (s**2 + 4)**2, [-mp.inf, mp.inf])
    ok &= check(t, abs(num - 5*mp.pi/16) < 1e-20, f"num={num}")
    if ok: passed_tasks.append(t)

    # 9.3
    t = "9.3"
    f = 1 / ((z**2 - 2*z + 2)*(z**2 + 1))
    ok = True
    r1 = sp.residue(f, z, I)
    r2 = sp.residue(f, z, 1 + I)
    ok &= check(t, sp.simplify(r1 - (2 - I)/10) == 0, f"res(i)={r1}")
    ok &= check(t, sp.simplify(r2 - (-2 - I)/10) == 0, f"res(1+i)={r2}")
    ok &= check(t, sp.simplify(r1 + r2 - (-I/5)) == 0, "sum res")
    ans = sp.simplify(2*pi*I*(r1 + r2))
    ok &= check(t, sp.simplify(ans - 2*pi/5) == 0, f"ans={ans}")
    # Check Darboux bound positivity for R > 3: R^2 - 2R - 2 > 0 at R = 3 is 9 - 6 - 2 = 1 > 0!
    ok &= check(t, (3**2 - 2*3 - 2) > 0, "Darboux positivity for R > 3")
    sym_int = sp.integrate(f.subs(z, x), (x, -sp.oo, sp.oo))
    ok &= check(t, sp.simplify(sym_int - 2*pi/5) == 0, f"sym_int={sym_int}")
    num = mp.quad(lambda s: 1 / ((s**2 - 2*s + 2)*(s**2 + 1)), [-mp.inf, mp.inf])
    ok &= check(t, abs(num - 2*mp.pi/5) < 1e-20, f"num={num}")
    if ok: passed_tasks.append(t)

    # 9.4
    t = "9.4"
    f = (z + 2) / ((z - 1 + 2*I)**2 * (z**2 + 1))
    ok = True
    # Roots of denominator
    roots = sp.solve((z - 1 + 2*I)**2 * (z**2 + 1), z)
    ok &= check(t, set(roots) == {1 - 2*I, I, -I}, f"roots={roots}")
    r_i = sp.residue(f, z, I)
    ok &= check(t, sp.simplify(r_i - (2 + 11*I)/100) == 0, f"res(i)={sp.simplify(r_i)}")
    ans = sp.simplify(2*pi*I*r_i)
    claimed = -11*pi/50 + pi*I/25
    ok &= check(t, sp.simplify(ans - claimed) == 0, f"ans={ans}, claimed={claimed}")
    # Also check sum of lower-half-plane residues equals -res(i) (since deg diff = 3 >= 2, sum of all residues = 0)
    r_m_i = sp.residue(f, z, -I)
    r_1m2i = sp.residue(f, z, 1 - 2*I)
    ok &= check(t, sp.simplify(r_i + r_m_i + r_1m2i) == 0, "sum of all residues != 0")
    # Numerical integral on (-inf, inf)
    def f_mp(s):
        return (s + 2) / ((s - 1 + 2j)**2 * (s**2 + 1))
    num_re = mp.quad(lambda s: mp.re(f_mp(s)), [-mp.inf, mp.inf])
    num_im = mp.quad(lambda s: mp.im(f_mp(s)), [-mp.inf, mp.inf])
    num = mp.mpc(num_re, num_im)
    claimed_mp = mp.mpc(-11*mp.pi/50, mp.pi/25)
    ok &= check(t, abs(num - claimed_mp) < 1e-20, f"num={num}, claimed={claimed_mp}")
    if ok: passed_tasks.append(t)


if __name__ == "__main__":
    verify_statement_matching()
    verify_section_1()
    verify_section_2()
    verify_section_3()
    verify_section_4()
    verify_section_5()
    verify_section_6()
    verify_section_7()
    verify_section_8()
    verify_section_9()

    print("\n" + "=" * 60)
    print(f"SUMMARY: {len(passed_tasks)}/40 tasks passed, {len(errors)} errors, {len(warnings)} warnings")
    if errors:
        print("ERRORS:")
        for tid, msg in errors:
            print(f"  - [{tid}] {msg}")
    sys.exit(0 if not errors else 1)
