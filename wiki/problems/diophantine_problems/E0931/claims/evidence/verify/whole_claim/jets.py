"""Check all jet records including powers, marked expansions and leading terms."""
from collections import defaultdict, Counter
from functools import lru_cache
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod, gcd, isqrt
from pathlib import Path
import json
import sys

assert __debug__
if not __debug__:
    raise RuntimeError('Assertions required')
if hasattr(sys,'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)
base = Path(__file__).parent/'Erdos-931'
load = lambda n: json.loads((base/n).read_text())
small = load('small-jets.json')
stats = Counter()

# Use exponent vectors. G_i is specialized to (-1)^(i-1) Z (q+T_i).
def symbols(string,o):
    a = tuple(int(i) for i in string.split(',') if i)
    assert all(1<=i<=o for i in a)
    return tuple(a.count(i) for i in range(1,o+1))

@lru_cache(None)
def tables(w,o,triple):
    data = load(f'jets-{w}-{o}.json') if triple else small[f'{w}-{o}']
    result = []
    for raw in data:
        deg = set()
        seen = set()
        diffs = defaultdict(int)
        near = defaultdict(int)
        far = defaultdict(int)
        for left,right,z in raw:
            assert type(z) is int
            a,b = symbols(left,o),symbols(right,o)
            exp = a+b
            assert exp not in seen
            seen.add(exp)
            u,v = sum(a),sum(b)
            deg.add((u,v))
            weight = sum((i%o+1)*x for i,x in enumerate(exp))
            assert weight == w
            for i,power in enumerate(exp):
                for shift in range(1,i%o+1):
                    if power:
                        ex = list(exp)
                        ex[i] -= 1
                        ex[i-shift] += 1
                        diffs[shift,tuple(ex)] += z*power*(1+i%o)
            # Direct binomial coefficients, including multiplicities.
            for h in product(*(range(m+1) for m in b)):
                near[h] += z*(-1)**(w-u-v)*prod(comb(m,n) for m,n in zip(b,h))
            den = prod(factorial(i%o)**m for i,m in enumerate(exp))
            power = sum((i+1)*b[i] for i in range(o))
            assert factorial(w)%den==0
            far[power] += z*(factorial(w)//den)
        assert len(deg)==1 and not any(diffs.values())
        u,v = deg.pop()
        near = [(h,sum((i+1)*n for i,n in enumerate(h)),v-sum(h),z) for h,z in near.items() if z]
        result.append((u,v,near,dict(far)))
        stats['polynomials'] += 1
    return result

def marked(n,x,s,triple):
    if triple:
        # Coordinate f^2 (center) or f^2-1 (both signs). Powers in f^2.
        assert x>=1 and s>=1
        return [(0,-2,s,2),(1,1,x,1)]
    return [(2*i+1-n,(-1)**i*comb(n-1,i),x if 2*i+1!=n else s,1) for i in range(n)]

@lru_cache(None)
def taylor(mark,a,w):
    z,r,h,step = mark
    assert h>=1
    return [(h+step*i,comb(a,i)*z**(a-i)) for i in range(a+1)
            if h+step*i<w and (z or i==a)]

def local(w,places,terms,polys):
    # Work from the two sets of Taylor orders, not a scan of local degrees.
    for first,second in product(*places):
        X,R,g,_ = first
        Y,S,h,_ = second
        groups = defaultdict(lambda:defaultdict(int))
        for idx,a,b,z in terms:
            u,v,*_ = polys[idx]
            mul = z*R**u*S**v
            for i,j in product(taylor(first,a,w),taylor(second,b,w)):
                if i[0]+j[0]<w:
                    groups[i[0],j[0]][idx] += i[1]*j[1]*mul
        for (a,b),group in groups.items():
            # Coefficients as polynomials in p and q for a fixed monomial in T.
            powers = defaultdict(lambda:defaultdict(int))
            for idx,z in group.items():
                if z:
                    u,v,near,_ = polys[idx]
                    for h,weight,l,c in near:
                        if weight<w-a-b:
                            powers[h,weight][u,l] += z*c
            for (h,d),coeff in powers.items():
                coeff = [(i,j,c) for (i,j),c in coeff.items() if c]
                if not coeff:
                    continue
                for q in range(1,w):
                    if q*b+a+d>=w:
                        break
                    fixed = defaultdict(int)
                    for i,j,c in coeff:
                        fixed[i] += c*q**j
                    for p in range(1,w):
                        if p*a+b*q+d>=w:
                            break
                        assert sum(c*p**i for i,c in fixed.items())==0,(X,Y,a,b,h,p,q)
                        stats['vanish'] += 1
        stats['level pairs'] += 1

def clear(P):
    m = gcd(*P)
    assert m
    return [x//m for x in P]

def at(P,x):
    return sum(c*x.numerator**i*x.denominator**(len(P)-1-i) for i,c in enumerate(P))

def exclude(P,L,H,prime):
    # Exact Mobius transform in homogeneous coordinates of the endpoints.
    if not prime:
        n = len(P)-1
        coeff = [0]*(n+1)
        for i,c in enumerate(P):
            for j in range(i+1):
                for h in range(n-i+1):
                    coeff[j+h] += (c*comb(i,j)*L.numerator**(i-j)*H.numerator**j
                                   *comb(n-i,h)*L.denominator**(n-i-h)*H.denominator**h)
        if any(coeff) and min(coeff)*max(coeff)>=0:
            stats['sign'] += 1
            return
    P = clear(P)
    while not P[-1]:
        P.pop()
    while not P[0]:
        P.pop(0)
    # Divide primitive integral polynomials by known external roots exactly,
    # starting from the constant term.
    for den in range(1,20):
        for num in range(-2*den,3*den+1):
            if not num or gcd(den,num)!=1:
                continue
            x = Q(num,den)
            if L<x<H:
                continue
            while not at(P,x):
                out = []
                prev = 0
                for c in P[:-1]:
                    prev,rem = divmod(prev*den-c,num)
                    assert rem==0
                    out.append(prev)
                assert P[-1]==den*prev
                P = out
    P = clear(P)
    if len(P)==1:
        assert not prime
        stats['constant'] += 1
        return
    for m in ([prime] if prime else range(2,3000)):
        if P[-1]%m and all(m%i for i in range(2,isqrt(m)+1)):
            # Homogeneous primitive pairs reduce either to infinity or to X in F_m.
            if all(at(P,x)%m for x in range(m)):
                stats['residual mod '+str(m)] += 1
                return
    raise ValueError('no root certificate')

def check(params,L,H,ends,target,terms,prime=None):
    k,l,w,o,x,y,s,t = params
    triple = prime is not None
    assert 1<=L<=H and (L<H or ends==[L])
    assert min(x,y)>0 and k>=l>=3
    T = tables(w,o,triple)
    I,J = target
    assert I+J*L>=0 and I+J*H>=0 and 2*I+J*(L+H)>0
    assert all(I+J*r>0 for r in ends)
    lead = defaultdict(lambda:[0]*(w+1))
    for idx,a,b,z in terms:
        assert 0<=idx<len(T) and a>=0 and b>=0 and type(z) is int and z
        u,v,_,far = T[idx]
        if triple:
            i,j = 2*(u-a-x)-s,2*(v-b-y)-t
        else:
            A,B = k-1,l-1
            i = A*u-(k-k%2)*x-s*(k%2)-a
            j = B*v-(l-l%2)*y-t*(l%2)-b
        assert min(i-I+(j-J)*L,i-I+(j-J)*H)>=0
        if (i,j)!=target and all(i-I+(j-J)*r!=0 for r in ends):
            continue
        for d,c in far.items():
            if triple:
                f = (-1)**(u+v)
            else:
                f = (((-2)**A*factorial(A))**u*((-2)**B*factorial(B))**v
                     *(-A)**(w-d-u)*(-B)**(d-v))
            lead[i,j][d] += z*c*f
    assert target in lead
    for r in ends:
        assert [a for a,b in lead.items() if a[0]+a[1]*r==I+J*r and at(b,r)]==[target]
        stats['ends'] += 1
    if L<H:
        exclude(lead[target],L,H,prime)
    local(w,(marked(k,x,s,triple),marked(l,y,t,triple)),terms,T)
    stats['terms'] += len(terms)

for name,w0,o0,L,H,prime,n in [
        ('low',19,5,Q(1),Q(5,4),7,4267),
        ('middle',18,4,Q(5,4),Q(4,3),19,3956),
        ('high',17,4,Q(4,3),Q(3,2),19,2626)]:
    with (base/f'triple-{name}.txt').open() as inp:
        w,o,s,t,x,y = map(int,inp.readline().split())
        terms = [(d,a,b,z) for a,b,d,z in (map(int,r.split()) for r in inp)]
    assert (w,o,len(terms))==(w0,o0,n)
    check([3,3,w,o,x,y,s,t],L,H,[L,H] if name=='middle' else [],(-1,1),terms,prime)
    print(name,dict(stats),flush=True)
stats.clear()
records = load('small-identities.json')
assert len(records)==144 and len({tuple(a[:2]) for a,*_ in records})==21
assert {f'{a[2]}-{a[3]}' for a,*_ in records}==set(small)
for params,lo,hi,op,pt,I,J,terms in records:
    L,H = Q(*lo),Q(*hi)
    assert op in (0,1) and pt in (0,1) and pt==(L==H)
    check(params,L,H,[] if op else [L],(I,J),terms)
print('small',dict(stats))
