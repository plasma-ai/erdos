"""Certify the cubic area bounds. See report.md for the mathematical derivation."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import subprocess
import sys


HERE = Path(__file__).resolve().parent
TABLE = {
    "6A": [181,182,184,185,187,188,189,191,192,193,194,195,196,198,198,199,
           200,201,202,203,204,205,206,207,208,208,209,210,211,212,212,213],
    "6B": [201,201,201,203,207,211,216,221,226,231,235,240,244,249,254,259,
           263,267,271,275,279,283,286,290,275,275,275,275,275,275,314,318],
    "7A": [101,107,122,134,145,154,162,169,176,182,188,194,199,204,208,212,
           213,214,215,216,217,218,219,220,221,222,223,224,225,221,221,221],
    "7B": [201,201,201,201,201,201,201,201,212,224,235,245,255,265,274,281,
           285,288,292,296,300,303,286,286,286,290,262,262,286,300,300,300],
}
SIZES = {"6A": (1378,21139,4840,0), "6B": (1087,21885,17112,3072),
         "7A": (1155,20823,21640,0), "7B": (1024,20960,28359,4552)}
GRIDS = [(256,128), (512,256), (1024,256), (1024,512)]


def require(ok, problem):
    if not ok:
        raise ValueError(problem)


def atan_bounds(m):
    a = sum(F((-1)**j, (2*j+1)*m**(2*j+1)) for j in range(30))
    return a, a + F(1, 61*m**61)


def sine_table(data):
    u, v = atan_bounds(5)
    p, q = atan_bounds(239)
    lo, hi = 16*u - 4*q, 16*v - 4*p
    require(lo > F(333,106) and hi**2 < F(79,8), "pi")
    # Round pi out to a fixed grid to keep exact Taylor polynomials small.
    scale = 1 << 84
    lo, hi = F(int(lo*scale), scale), F(int(hi*scale)+1, scale)
    half = []
    for j in range(2049):
        if j in (0, 2048):
            half.append((F(j//2048), F(j//2048)))
            continue
        a, b = lo*j/4096, hi*j/4096
        s = t = term = a
        for k in range(1, 15):
            term = -term*a*a / (2*k*(2*k+1))
            s, t = t, t+term
        # Last two partial sums straddle sin(a), |sin(b')-sin(a)| <= b-a.
        half.append((s-(b-a), t+(b-a)))
    intervals = []
    for j in range(8192):
        a, b = half[2048-abs(j%4096-2048)]
        intervals.append((a,b) if j < 4096 else (-b,-a))
    for prec, name in [(24,"dyadic"), (46,"independent")]:
        edges = []
        for a,b in intervals:
            l = (a*(1 << prec))//1
            h = -((-b*(1 << prec))//1)
            require(0 <= h-l <= 1, ("sine",a,b))
            edges.append((l,h))
        if prec == 24:
            edges24 = edges
        if data:
            lines = (data / f"quintic_sine_{name}.txt.txt").read_text().splitlines()
            actual = [tuple(map(int, line.split())) for line in lines]
            require(actual == [(4096,prec)] + edges, ("sine file",name))
    lows = [l for l,h in edges]
    require(edges24 == [(l >> 22, (l >> 22) + (i % 2048 != 0))
                         for i,l in enumerate(lows)], "sine conversion")
    return lows


def read_boxes(data):
    # One bit for every box still present, in lexicographic order at each depth.
    # The final level has no choices. An absent child, overlap or duplicate fails.
    saved = HERE / "cover.txt"
    if not data:
        records = iter(saved.read_text().splitlines())
    encoded = []
    levels = []
    for key, sizes in SIZES.items():
        if data:
            root = data / ("cubic_terminal_" + key[0])
            goals = json.loads((root / f"{key[1]}_goals.json.txt").read_text())
            require({j:F(v)*100 for j,v in goals.items()} ==
                    {str(i):v for i,v in enumerate(TABLE[key])}, ("goals",key))
        live = list(product(range(8),range(16),range(32)))
        for d, count in enumerate(sizes):
            if not live:
                require(count == 0, ("missing",key,d))
                continue
            if data:
                lines = (root / f"{key[1]}{d}.txt.txt").read_text().splitlines()
                leaves = {tuple(map(int, line.split())) for line in lines}
                require(len(lines) == len(leaves) and leaves <= set(live), ("tree",key,d))
                bits = ''.join("1" if l in leaves else "0" for l in live)
                if d < 3:
                    encoded.append(f"{key} {d} {int(bits,2):x}")
            elif d < 3:
                k, level, mask = next(records).split()
                require((k, int(level)) == (key,d), ("order",k,level))
                bits = f"{int(mask,16):0{len(live)}b}"
                require(len(bits) == len(live) and set(bits) <= {"0","1"}, "cover size")
            else:
                bits = "1"*len(live)
            terminal = [l for l,b in zip(live,bits) if b=="1"]
            require(len(terminal) == count, ("count",key,d))
            levels.append((key,d,terminal))
            live = sorted((2*i+a,2*j+b,2*k+c)
                          for (i,j,k),bit in zip(live,bits) if bit=="0"
                          for a,b,c in product((0,1), repeat=3))
        require(not live, ("incomplete",key))
    if data:
        content = '\n'.join(encoded)+'\n'
        if not saved.exists():
            saved.write_text(content)
        require(saved.read_text() == content, "archive mismatch")
    else:
        require(next(records,None) is None, "extra records")
    return levels


def lattice_limit(n, f, g, chart, r, v, dy, dh, t, size):
    # All quantities with denominator at most 2^24 on this dyadic grid
    # are exact. Only the upper allowance is needed.
    unit = 1 << 24

    def up(a):
        return F(-((-a*unit)//1),unit)

    r3, r4 = up(r**3), up(r**4)
    w = g*g + up(4*up(f**3)/27)
    fg, fr, gr = up(f*g*r), up(f*f*r*r), up(g*r3)
    th = ((4*n-6)**2*(w+gr) + 2*(2*n-1)**2*fg
          + (64 if n==6 else 96)*fr + 16*up(f*r4))
    al = 16*(w+gr) + 8*fg + up(16*fr/3)
    be = 4*g*g + 2*fg + 4*gr
    yy = 2 if chart=="A" else 2*r*r + up(8*f/9)
    hh = max(0, 48*up(f*r*r) + 24*g*r + 2*f*f + 120*up(-v**4))
    cost = (up(10*th/(8*t**2)) + up(10*al/(8*(4*size)**2))
            + up(10*be/(8*(4*size)**2)) + up(up(yy*dy**2)/8)
            + up(up(hh*dh**2)/8))
    return int(cost*unit)


def limits(bits, n, chart, d, y):
    t,h = GRIDS[d]
    size = 8 << d
    dy = (F(5,16) if chart=="A" else F(9,4))/size
    radius = F(5 if chart=="A" else 7,4)
    dh = 2*radius/h
    ymax = min(y+1,size)*dy
    f,g = (F(1),ymax) if chart=="A" else (ymax,F(1))
    w = g*g + 4*f**3/27
    for j in range(h//2+1):
        z = j*dh
        r,v = min(radius,z+dh), max(0,z-dh)
        if bits == 24:
            yield lattice_limit(n,f,g,chart,r,v,dy,dh,t,size)
            continue
        th = ((4*n-6)**2 * (w + g*r**3) + 2*(2*n-1)**2*f*g*r
              + (64 if n==6 else 96)*f*f*r*r + 16*f*r**4)
        al = 16*(w + g*r**3) + 8*f*g*r + F(16,3)*f*f*r*r
        be = 4*g*g + 2*f*g*r + 4*g*r**3
        yy = 2 if chart=="A" else 2*r*r + 8*f/9
        hh = max(0, 48*f*r*r + 24*g*r + 2*f*f - 120*v**4)
        cost = (F(79,8)*(th/t**2 + al/(4*size)**2 + be/(4*size)**2)
                + yy*dy**2 + hh*dh**2)/8
        threshold = 27*(cost + 4*z**6 + F(1,2**19)) * (1 << 50)
        yield -((-threshold)//1)


def check(counter, data):
    levels = read_boxes(data)
    sins = sine_table(data)
    for bits in (50,24):
        for key,d,boxes in levels:
            n, chart = int(key[0]), key[1]
            s = 8 << d
            t,h = GRIDS[d]
            r4 = 5 if chart=="A" else 7
            given = [f"{bits} {n} {r4} {s} {t} {h} {len(boxes)}", ' '.join(map(str,sins))]
            for y in range(s+1):
                given.append(' '.join(map(str,limits(bits,n,chart,d,y))))
            for i,j,k in boxes:
                given.append(f"{i} {j} {k}")
            out = subprocess.run([counter], input='\n'.join(given)+'\n',
                                 text=True, stdout=subprocess.PIPE, check=True)
            counts = list(map(int,out.stdout.split()))
            require(len(counts)==len(boxes), "missing counts")
            worst = None
            for (i,j,k),b in zip(boxes,counts):
                require(0 <= b <= t*h, "area count")
                goal = max(v for m,v in enumerate(TABLE[key])
                           if m*s < 32*(i+1) and (m+1)*s > 32*i)
                slack = F(r4*333*b,212*t*h) - F(goal,100)
                require(slack >= 0, ("area",bits,key,d,i,j,k,b,goal,slack))
                worst = min(worst or (slack,i,j,k,b,goal), (slack,i,j,k,b,goal))
            a,i,j,k,b,goal = worst
            print(bits,key,d,len(boxes),i,j,k,b,goal,a,flush=True)
    print("Certified all", sum(len(boxes) for key,d,boxes in levels), "boxes")


if __name__ == "__main__":
    require(len(sys.argv) in (2,3), "usage: check.py counter [verification-data-directory]")
    check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]) if len(sys.argv)==3 else None)
