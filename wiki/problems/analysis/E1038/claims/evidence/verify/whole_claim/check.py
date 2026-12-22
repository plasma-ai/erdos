"""Independent integer interval proof for the numerical inputs to Problem 1038."""
from math import isqrt

S = 10**64


def reduced_log(a, b):
    # 1 <= a/b <= 2. Lower endpoints for the 70 terms of 2 atanh(t).
    if not b <= a <= 2*b:
        raise ArithmeticError("log reduction")
    t = (a-b)*S // (a+b)
    square = t*t // S
    power = t
    total = 0
    for k in range(70):
        total += power // (2*k+1)
        power = power*square // S
    # Power errors < 4 units, division adds < 1. Series tail < 1 unit.
    return 2*total, 2*total + 701


LOG_TWO = reduced_log(2, 1)


def point_log(x):
    if x <= 0:
        raise ArithmeticError("nonpositive log argument")
    k = x.bit_length() - S.bit_length()
    a, b = x << max(-k, 0), S << max(k, 0)
    if a < b:
        a *= 2
        k -= 1
    lo, hi = reduced_log(a, b)
    u, v = LOG_TWO
    return lo + min(k*u, k*v), hi + max(k*u, k*v)


class I:
    """Endpoints are integers in units of 1/S."""
    __slots__ = "l", "h"

    def __init__(self, l, h=None):
        self.l, self.h = l, l if h is None else h
        if self.l > self.h:
            raise ArithmeticError("empty interval")

    def __repr__(self):
        return f"[{self.l},{self.h}]/10^64"

    def __neg__(self):
        return I(-self.h, -self.l)

    def __add__(self, y):
        if type(y) is int:
            return I(self.l + S*y, self.h + S*y)
        if type(y) is I:
            return I(self.l + y.l, self.h + y.h)
        return NotImplemented

    __radd__ = __add__

    def __sub__(self, y):
        return self + (-y)

    def __rsub__(self, y):
        return -self + y

    def __mul__(self, y):
        if type(y) is int:
            return I(self.l*y, self.h*y) if y >= 0 else (-self)*(-y)
        if type(y) is I:
            prods = self.l*y.l, self.h*y.l, self.l*y.h, self.h*y.h
            return I(min(prods)//S, -(-max(prods)//S))
        return NotImplemented

    __rmul__ = __mul__

    def inv(self):
        if self.l <= 0 <= self.h:
            raise ArithmeticError("reciprocal includes zero")
        return I(S*S//self.h, -(-S*S//self.l))

    def __truediv__(self, y):
        if type(y) is int and y > 0:
            return I(self.l//y, -(-self.h//y))
        if type(y) is I:
            return self*y.inv()
        return NotImplemented

    def __rtruediv__(self, y):
        return y*self.inv()

    def sqrt(self):
        return I(isqrt(S*self.l), isqrt(S*self.h)+1)

    def log(self):
        return I(point_log(self.l)[0], point_log(self.h)[1])

    def size(self):
        return max(-self.l, self.h)


def require(*values):
    if any(t.l <= 0 for t in values):
        raise ArithmeticError(values)


def wide(x, radius):
    return x+I(-radius, radius)


def milli(n):
    return I(n*(S//1000))


def lam(x):
    return ((1+x)/(1-x)).log()


def mass(q):
    return (2/(1-q*q)).log()/lam(q)


def coordinate(q, y):
    return 1-2*(1-q*q)/(1-y*y)


def contact():
    q0, u0, v0 = [I(t*(S//10**35)) for t in (
        94985834582347031848349802544031979,
        89396612207545611611103128550805002,
        96455509699582140639698562612728156)]
    e, dq = S//10**30, S//10**31
    q, u, v = (wide(t, e) for t in (q0, u0, v0))
    p = mass(q)
    alpha = 2*q*q-1
    r, z = coordinate(q, u), coordinate(q, v)
    D = r-z
    limit = D-milli(1708)
    require(u, q-u, v-q, 1-v, p, q-p, r, limit-r, milli(1836)-D,
            milli(127)-limit, alpha-limit, alpha+I(2*S).sqrt()-D,
            2*(1-alpha)-limit, 2*alpha-1-limit, 25-12*(2+limit/2),
            1+alpha-2*(D-1))
    print("A.9 box, q u v p alpha r z D", q, u, v, p, alpha, r, z, D)

    def force(q, y, s):
        return lam(y)-mass(q)*((q+y)/(s*(q-y))).log()

    def slope(q, y):
        return 2/(1-y*y)-2*mass(q)*q/(q*q-y*y)

    q = wide(q0, dq)
    eps = I(e)
    faces = (force(q, u0-eps, 1), -force(q, u0+eps, 1),
             -force(q, v0-eps, -1), force(q, v0+eps, -1))
    require(*faces, -slope(q, u), slope(q, v))
    print("A.13 and A.14 signed margins", *(t.l for t in faces))

    def enclose(q):
        # The mean value theorem bounds each root from the central residual.
        a = u0-force(q, u0, 1)/slope(q, u)
        b = v0-force(q, v0, -1)/slope(q, v)
        x, y = coordinate(q, a), coordinate(q, b)
        c = (x*a*lam(a)-y*b*lam(b)-(x-y)*(2/(1-q*q)).log())/(b*lam(b)-a*lam(a))
        # t / X'(t) = -(1-t^2)^2 / (4(1-q^2))
        k = ((x+c)*slope(q, a)*(1-a*a)*(1-a*a)
             -(y+c)*slope(q, b)*(1-b*b)*(1-b*b))/(4*(1-q*q))
        return k, x-y

    for delta in (dq, S//10**35):
        left, right = enclose(q0-I(delta))[0], enclose(q0+I(delta))[0]
        require(left, -right)
        print("kappa at offset", delta, left, right)
    small = enclose(wide(q0, S//10**35))[1]
    print("D from narrow IVT", small)
    printed = I(1834430475762661711090753635125*(S//10**30))
    require(printed-small, small-printed+I(S//(2*10**30)))
    return alpha, D


def forcing():
    # Write s=-ell. The legal s interval is contained in
    # [1.414, min(1.708,1.836-b)].
    limit, shift, weight = milli(1836), milli(1071), milli(1395)
    maxb = milli(422)
    require(I(2*S)-milli(1414)*milli(1414), limit-milli(1708),
            shift-2*maxb, weight-maxb)

    def gamma(s, b):
        return (-(s-1).log()-(weight-b)*(1+b).log()-I(S//10000))/(1+shift-b).log()

    # If |x-(1.071-b)|>1 then x,b<.071. Bound this case on its own.
    short = I(0, milli(71).h)
    g = gamma(I(milli(1414).l, milli(1708).h), short)
    corner = -milli(1779).log()-(weight-short)*milli(71).log()-g*shift.log()
    require(g, corner)
    print("negative third log, lower bound", corner.l)

    # Otherwise the potential decreases in s. Eliminate that coordinate.
    count, depth, gl, ul = 0, 0, S, S
    jobs = [(I(0, maxb.h), I(0, S), 0)]
    while jobs:
        b, x, n = jobs.pop()
        s = I(min(milli(1708).l, limit.l-b.h), min(milli(1708).h, limit.h-b.l))
        g = gamma(s, b)
        U = (-I(x.h+s.h).log()-(weight-b)*I((x-b).size()).log()
             -g*I(min(S, (x-shift+b).size())).log())
        if g.l > 0 and U.l > 0:
            count += 1
            depth = max(depth, n)
            gl, ul = min(gl, g.l), min(ul, U.l)
            continue
        if n >= 48:
            raise ArithmeticError("forcing", b, x, g, U)
        if (b.h-b.l)*2 >= x.h-x.l:
            m = (b.l+b.h)//2
            jobs.extend([(I(b.l, m), x, n+1), (I(m, b.h), x, n+1)])
        else:
            m = (x.l+x.h)//2
            jobs.extend([(b, I(x.l, m), n+1), (b, I(m, x.h), n+1)])
    print("forcing leaves, depth, gamma and U minima", count, depth, gl, ul)


# Bivariate Taylor series on a polydisk twice as wide as the real cell.
# Keep every coefficient through order N, plus an upper bound on the
# sum of absolute coefficients of higher total degree, in units of 1/S.
N = 5
ZERO = (0, 0)


def scalar(t):
    return I(S*t) if type(t) is int else t


def ceildiv(a, b):
    if b <= 0:
        raise ArithmeticError("nonpositive divisor")
    return -(-a//b)


class Series:
    __slots__ = "c", "tail"

    def __init__(self, c, tail=0):
        self.c, self.tail = c, tail

    def __neg__(self):
        return Series({ij:-x for ij, x in self.c.items()}, self.tail)

    def __add__(self, y):
        if type(y) is not Series:
            y = Series({ZERO:scalar(y)})
        c = self.c.copy()
        for ij, x in y.c.items():
            c[ij] = x+c[ij] if ij in c else x
        return Series(c, self.tail+y.tail)

    __radd__ = __add__

    def __sub__(self, y):
        return self + (-y)

    def __rsub__(self, y):
        return -self + y

    def __mul__(self, y):
        if type(y) is not Series:
            a = scalar(y)
            return Series({ij:x*a for ij, x in self.c.items()},
                          ceildiv(self.tail*a.size(), S))
        c = {}
        lost = self.tail*y.norm() + y.tail*(self.norm()-self.tail)
        for (i, j), a in self.c.items():
            for (k, l), b in y.c.items():
                if i+j+k+l > N:
                    lost += a.size()*b.size()
                else:
                    ij = i+k, j+l
                    c[ij] = c[ij]+a*b if ij in c else a*b
        return Series(c, ceildiv(lost, S))

    __rmul__ = __mul__

    def __truediv__(self, y):
        return self*(y.inv() if type(y) is Series else scalar(y).inv())

    def __rtruediv__(self, y):
        return self.inv()*y

    def norm(self):
        return self.tail + sum(x.size() for x in self.c.values())

    def compose(self, coeff, radius, majorant):
        # |a_i| <= majorant/radius^i for i>N, input center removed.
        nonconstant = Series({ij:x for ij, x in self.c.items() if ij != ZERO}, self.tail)
        size = nonconstant.norm()
        if size >= radius:
            raise ArithmeticError("series outside convergence disk")
        result = Series({ZERO:coeff[N]})
        for k in range(N-1, -1, -1):
            result = result*nonconstant + coeff[k]
        result.tail += ceildiv(majorant*size**(N+1), radius**N*(radius-size))
        return result

    def inv(self):
        a = self.c[ZERO]
        require(a)
        coeff = [a.inv()]
        for _ in range(N):
            coeff.append(-coeff[-1]/a)
        return self.compose(coeff, a.l, coeff[0].size())

    def sqrt(self):
        a = self.c[ZERO]
        require(a)
        coeff = [a.sqrt()]
        for k in range(1, N+1):
            coeff.append(coeff[-1]*(3-2*k)/(2*k)/a)
        return self.compose(coeff, a.l, coeff[0].size())

    def log(self):
        a = self.c[ZERO]
        require(a)
        coeff = [a.log()]
        t = I(-S)
        for k in range(1, N+1):
            t = -t/a
            coeff.append(t/k)
        return self.compose(coeff, a.l, S)

    def phi(self):
        # Expansion of sum t^n/(2n+1) about a, majorized by 1/(1-t).
        a = self.c[ZERO]
        if a.l < 0 or a.h > S//2:
            raise ArithmeticError("Phi center")
        coeff = [I(0)]*(N+1)
        power = I(S)
        for j in range(112):
            choose = 1
            for k in range(N+1):
                coeff[k] += power*choose/(2*(j+k)+1)
                choose = choose*(j+k+1)//(k+1)
            power *= a
        # Remaining binomial terms at j>=112 decrease at least geometrically
        # by 3/4. Bound the first one using binom(112+k,k) <= (112+k)^k.
        for k in range(N+1):
            coeff[k] += I(0, ceildiv(4*S*(112+k)**k, 2**112))
        return self.compose(coeff, S-a.h, (1/(1-a)).size())

    def value(self, dr=0, dh=0):
        # Bound partials in normalized disk variables on |x|,|y|<=1/2.
        d = dr+dh
        center = self.c.get((dr, dh), I(0))*(2 if d == 2 else 1)
        error = 0
        for (i, j), a in self.c.items():
            if i < dr or j < dh or i+j <= d:
                continue
            f = i if dr == 1 else i*(i-1) if dr == 2 else 1
            g = j if dh == 1 else 1
            error += ceildiv(a.size()*f*g, 2**(i+j-d))
        multiplier = (1, N+1, N*(N+1))[d]
        error += ceildiv(self.tail*multiplier, 2**(N+1-d))
        return wide(center, error)


def variable(box, index):
    if box.l == box.h:
        return Series({ZERO: box})
    center = I((box.l+box.h)//2)
    radius = 2*max(box.h-center.l, center.l-box.l)
    return Series({ZERO:center, index:I(radius)})


def evaluate(alpha, D, rbox, hbox):
    r = variable(rbox, (1, 0))
    h = variable(hbox, (0, 1))
    z, beta = r+h-D, 1+h/2
    dist = D-h
    d = (1-alpha-h/2)/2
    a = alpha+h

    def W(p):
        return a+d-p+((a-p)*(beta-p)).sqrt()

    w0 = W(-1)

    def left(p, s):
        correction = d*d/(W(p)*w0)
        logratio = (2*s*(1+p)/w0).log()-2*(1-correction).log()
        return (alpha-p)*logratio/((a-p)*(beta-p)).sqrt()

    U, V = left(z, -1), left(r, 1)
    Lz = -(w0/2).log()-V
    Lslope = (U-V)/dist
    L1 = Lz + (z+1)*Lslope

    def right(p):
        root = ((alpha-p)*(1-h/2-p)).sqrt()
        return root*((alpha+d-p+root)/d).log()/(beta-p)

    A, B = right(z), right(r)
    terminal = 2*h*(h/(beta-alpha)).phi()/(beta-r)
    Rz = -(d/2).log()-B-terminal
    slope = (A-B)/dist-terminal/(beta-z)
    gap = Rz/slope
    Q = Lz-gap*Lslope
    return slope, gap, L1, Q


def endpoints(alpha, D):
    def verify(line):
        base = I(0, milli(127).h)
        jobs = [(base, I(0) if line else base, 0)]
        count = maxdepth = 0
        minima = None
        while jobs:
            r, h, depth = jobs.pop()
            try:
                slope, gap, l, q = evaluate(alpha, D, r, h)
                rr = I(2*ceildiv(r.h-r.l, 2))
                if line:
                    checks = [slope.value(), q.value(dr=2)/(rr*rr)]
                else:
                    hr = I(2*ceildiv(h.h-h.l, 2))
                    lr = l.value(dr=1)/rr
                    checks = [slope.value(), gap.value(), q.value(dh=1)/hr,
                              -lr, l.value(dh=1)/hr-lr]
                require(*checks)
            except ArithmeticError:
                if depth >= 24:
                    print("uncovered", r, h)
                    raise
                if r.h-r.l >= h.h-h.l:
                    m = (r.h+r.l)//2
                    jobs.extend([(I(r.l, m), h, depth+1), (I(m, r.h), h, depth+1)])
                else:
                    m = (h.h+h.l)//2
                    jobs.extend([(r, I(h.l, m), depth+1), (r, I(m, h.h), depth+1)])
                continue
            count += 1
            maxdepth = max(maxdepth, depth)
            bounds = [v.l for v in checks]
            minima = bounds if minima is None else list(map(min, minima, bounds))
        print("line" if line else "square", count, maxdepth, minima)

    boundary = D-milli(1708)
    value = evaluate(alpha, D, boundary, I(0))[2].value()
    require(value)
    print("boundary", value)
    verify(True)
    verify(False)


if __name__ == "__main__":
    alpha, D = contact()
    forcing()
    endpoints(alpha, D)
