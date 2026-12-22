"""Degree five, Eq. (13.6) only. Homogeneous enclosures with integer coordinates."""
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Assertions are required")


def times(a,b):
    l,h = a
    u,v = b
    vals = l*u,l*v,h*u,h*v
    return min(vals),max(vals)


def plus(a,b):
    return a[0]+b[0],a[1]+b[1]


def minus(a,b):
    return a[0]-b[1],a[1]-b[0]


def add(a,b):
    return plus(a[0],b[0]),plus(a[1],b[1])


def sub(a,b):
    return minus(a[0],b[0]),minus(a[1],b[1])


def mul(a,b):
    return (minus(times(a[0],b[0]),times(a[1],b[1])),
            plus(times(a[0],b[1]),times(a[1],b[0])))


def scale(a,n):
    return tuple((l*n,h*n) for l,h in a)


def low(a):
    return sum(max(l,0,-h)**2 for l,h in a)


def high(a):
    return sum(max(-l,h)**2 for l,h in a)


def real(n):
    return (n,n),(0,0)


pairs = [(i,j,*sorted(set(range(4))-{i,j})) for i,j in combinations(range(4),2)]


def test(a,b,c,d,N):
    if a>c+1 or a+c>N:
        return True
    U = (a,a+1),(b,b+1)
    V = (c,c+1),(d,d+1)
    pts = real(0),real(N),U,V
    if any(low(sub(pts[i],pts[j]))>N*N for i,j,_,_ in pairs):
        return True
    S,T = sub(add(U,V),real(N)),sub(V,U)
    T2 = mul(T,T)
    f = low(add(add(real(2*N*N),scale(T2,2)),mul(S,S)))
    g = low(mul(S,sub(real(N*N),T2)))
    lhs = 28**20*f**5*48**4
    rhs = 17**20*16**10
    alt = 40**30*g**5*48**6
    den = 17**30*32**10
    def passed(z):
        return lhs>rhs*z**2 or alt>den*z**3
    if passed((20*N**5)**2):
        return True
    chords = []
    for i,j,k,l in pairs:
        u,v = pts[i],pts[j]
        m = add(u,v)
        q = sub(v,u)
        t = mul(q,q)
        r = mul(sub(m,scale(pts[k],2)),sub(m,scale(pts[l],2)))
        w = mul(mul(q,t),add(scale(r,5),t))
        for x in chords:
            lo,hi = minus(times(x[0],w[1]),times(w[0],x[1]))
            if lo>0 or hi<0:
                return True
        chords.append(w)
    return passed(max(map(high,chords)))


offsets = list(product((0,1),repeat=4))
boxes = [(0,0,0,-1),(0,0,0,0)]
N = 1
while boxes:
    assert N<=4096
    left = [p for p in boxes if not test(*p,N)]
    print("quintic shape denominator",N,"visited",len(boxes),"unresolved",len(left),flush=True)
    N *= 2
    boxes = [tuple(2*j+k for j,k in zip(p,e)) for p in left for e in offsets]
