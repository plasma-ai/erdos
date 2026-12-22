"""Verify the two normalized quintic area estimates. No external data needed."""

from fractions import Fraction
from itertools import product
from os import environ
from pathlib import Path
from subprocess import PIPE, run
from sys import argv
from tempfile import TemporaryDirectory


def require(condition, error):
    if not condition:
        raise ValueError(error)


def atan_bounds(n):
    lower = sum(Fraction((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(24))
    return lower, lower + Fraction(1, 49*n**49)


def ceiling(num, den):
    return -(-num // den)


def make_sines():
    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    lo, hi = 16*a - 4*d, 16*b - 4*c
    require(Fraction(333, 106) < lo < hi < Fraction(355, 113), "pi")
    require(hi*hi < Fraction(79, 8) < 10, "pi squared")

    # At a first-quadrant mesh point, bound sin(x) below by its degree-31
    # Taylor polynomial and above by its degree-33 polynomial.
    unit = 1 << 108
    quarter = [(0, 0)]
    for k in range(1, 2048):
        x = (unit*k*lo.numerator) // (4096*lo.denominator)
        y = ceiling(unit*k*hi.numerator, 4096*hi.denominator)
        low = high = 0
        t, u = x, y
        for j in range(17):
            if j % 2:
                low -= u
                high -= t
            else:
                low += t
                high += u
            if j == 15:
                left = low
            den = unit*unit*(2*j+2)*(2*j+3)
            t, u = t*x*x//den, ceiling(u*y*y, den)
        quarter.append((left, high))
    quarter.append((unit, unit))

    result = []
    for k in range(8192):
        j = k % 4096
        l, r = quarter[min(j, 4096-j)]
        if k >= 4096:
            l, r = -r, -l
        row = []
        for bits in (24, 46):
            den = unit >> bits
            a, b = l//den, ceiling(r, den)
            require(0 <= b-a <= 1 and -(1 << bits) <= a <= b <= (1 << bits),
                    ("sine width", k, bits))
            row.extend((a, b))
        result.append(tuple(row))
    return result


# The table values are targets of comparisons only.
EXPECTED = {
    ("A", 0): (4096, 3766, 7302),
    ("A", 1): (2640, 2640, 31959),
    ("B", 0): (4096, 923, 8693),
    ("B", 1): (25384, 25356, 34784),
    ("B", 2): (224, 224, 36625),
}


def rows(path):
    return [tuple(map(int, line.split())) for line in path.read_text().splitlines()]


def borderline(case, p, sine):
    # Separate scalar computation on the first mesh. Heights and shape
    # variables are integers in units of 1/256. No floating-point operations.
    first = case == "A"
    height = 320 if first else 384
    step = 11 if first else 66
    den = 81 * 256**6 * (1 << 46)**4
    q, a, b = p

    def limits(j):
        t = Fraction(min(j+1, 8)*step, 256)
        f, g = (Fraction(1), t) if first else (t, Fraction(1))
        w = g*g + 4*f**3/27
        limits = []
        for i in range(129):
            r = Fraction(min(abs(i-64)+1, 64)*height, 64*256)
            v = Fraction(max(abs(i-64)-1, 0)*height, 64*256)
            theta = 196*w + 162*f*g*r + 64*f*f*r*r + 196*g*r**3 + 16*f*r**4
            alpha = 16*w + 8*f*g*r + 16*f*f*r*r/3 + 16*g*r**3
            beta = 4*g*g + 2*f*g*r + 4*g*r**3
            shape = 2 if first else 2*r*r + 8*f/9
            hess = max(0, 48*f*r*r + 24*g*r + 2*f*f - 120*v**4)
            budget = (Fraction(79, 8)*(theta/256**2 + (alpha+beta)/32**2)
                      + shape*Fraction(step, 256)**2 + hess*Fraction(height, 64*256)**2)/8
            limits.append(int(den * (budget + Fraction(1, 1 << 25))))
        return limits

    def sin(k):
        return sine[k % 8192][2]

    good = [[True]*129 for _ in range(257)]
    for j in (q, q+1):
        f, g = (256, j*step) if first else (j*step, 256)
        cutoff = limits(j)
        for a1, b1 in product((a, a+1), (b, b+1)):
            for k in range(257):
                phase = 80*k + 128*a1
                real = 48*k + 128*a1
                offset = 32*k + 128*(a1+b1)
                y, x = sin(phase), sin(phase+2048)
                u, v = f*sin(real+2048), f*sin(real)
                c = g*sin(offset)
                for i in range(129):
                    h = (i-64)*height//64
                    B = 3*h*x
                    C = 256*v - 3*h*h*y
                    D = 256**2*c + 256*h*u - h**3*x
                    # Ordinary expanded discriminant, multiplied by -3.
                    num = -3*(B*B*C*C - 4*y*C**3 - 4*B**3*D - 27*y*y*D*D + 18*y*B*C*D)
                    if num <= cutoff[i]:
                        good[k][i] = False
    return sum(good[k][i] and good[k+1][i] and good[k][i+1] and good[k+1][i+1]
               for k in range(256) for i in range(128))


def verify(output, original, sine):
    levels = {key: {} for key in EXPECTED}
    for line in output.splitlines():
        case, *data = line.split()
        depth, q, a, b, grid, audit, cubic = map(int, data)
        level = levels[case, depth]
        require((q, a, b) not in level, ("duplicate", line))
        level[q, a, b] = (grid, audit, cubic)

    for case in ("A", "B"):
        radius = Fraction(5, 4) if case == "A" else Fraction(3, 2)
        target = Fraction(7, 4) if case == "A" else Fraction(5, 2)
        needed = set(product(range(8), range(16), range(32)))
        # Assign each accepted box its volume in units of finest parameter
        # cells. Check each unit exactly once, separately from the tree.
        covered = set()
        for depth in range(2 if case == "A" else 3):
            counts = levels[case, depth]
            require(needed == counts.keys(), ("wrong domain", case, depth))
            size = 256*128 if depth == 0 else 512*256
            scale = 4 >> depth
            accepted = {}
            needed = set()
            unit_area = Fraction(333, 106)*2*radius/size
            for p, values in counts.items():
                require(all(0 <= v <= size for v in values), ("count", p))
                if unit_area*values[0] <= target:
                    needed.update(tuple(2*i+j for i, j in zip(p, offset))
                                  for offset in product(range(2), repeat=3))
                    continue
                require(all(unit_area*v > target for v in values), ("area", case, depth, p, values))
                accepted[p] = values
                for u in product(*(range(i*scale, (i+1)*scale) for i in p)):
                    require(u not in covered, ("overlap", u))
                    covered.add(u)
            least = tuple(min(col) for col in zip(*accepted.values()))
            info = (len(counts), len(accepted), least[0])
            require(info == EXPECTED[case, depth], ("Table 9", case, depth, info))
            print(case, depth, "tested", len(counts), "accepted", len(accepted),
                  "minima (grid, audit, cubic)", least,
                  "area lower bounds", *(str(unit_area*n) for n in least))
            if depth == 0:
                for n in (least[0], least[0]-1):
                    p = min(p for p, v in counts.items() if v[0] == n)
                    require((p in accepted) == (n == least[0]), ("cutoff", case, p))
                    exact = borderline(case, p, sine)
                    require(exact == counts[p][1], ("scalar recheck", case, p))
                    print("Boundary", p, "grid count", n, "exact audit count", exact)
            if original:
                folder = original / "quintic_universal_phase_certificate"
                base = f"{case}_{depth}_"
                for suffix, records, index in (("counts", counts, 0), ("audit", accepted, 1)):
                    expected = [(*p, v[index]) for p, v in sorted(records.items())]
                    require(expected == rows(folder / (base+suffix+".txt.txt")), (case, depth, suffix))
                for suffix, records in (("leaf_input", accepted), ("input", counts)):
                    if depth or suffix == "leaf_input":
                        require(sorted(records) == rows(folder / (base+suffix+".txt.txt")),
                                (case, depth, suffix))
        require(not needed and len(covered) == 32*64*128, ("incomplete", case))


def main():
    require(len(argv) in (1, 2), "usage: check.py [directory containing inert quintic data]")
    original = Path(argv[1]) if len(argv) == 2 else None
    sine = make_sines()
    if original:
        for name, bits, j in (("dyadic", 24, 0), ("independent", 46, 2)):
            target = [(4096, bits)] + [r[j:j+2] for r in sine]
            require(rows(original / ("quintic_sine_"+name+".txt.txt")) == target, name)
    print("Certified 8192 sine pairs at each precision", flush=True)
    folder = Path(__file__).resolve().parent
    data = "".join(f"{l} {h} {a}\n" for l, h, a, _ in sine)
    with TemporaryDirectory(dir=folder) as tmp:
        binary = Path(tmp) / "area"
        run(["/usr/bin/clang++", "-std=c++20", "-O3", "-ftrapv", "-fno-fast-math",
             "-ffp-contract=off", "-Wall", "-Wextra", str(folder / "area.cpp"), "-o", str(binary)],
            check=True, env={**environ, "TMPDIR": tmp})
        result = run([str(binary)], input=data, text=True, stdout=PIPE, check=True)
    verify(result.stdout, original, sine)
    if original:
        print("Both sine files and all listed counts, audits and parameter files match.")
    print("Both closed domains covered.")


if __name__ == "__main__":
    main()
