"""Quartic line loss by lower polynomials on half-rays and Bernstein subdivision."""
from fractions import Fraction as Q
from math import factorial, isqrt
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Assertions are required")

D = 10**9
one = D,D
pl, ph = Q('3.14159265358'), Q('3.14159265360')


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def neg(a):
    return -a[1],-a[0]


def mul(a,b):
    x,y = a
    u,v = b
    p = x*u,x*v,y*u,y*v
    return min(p)//D,-(-max(p)//D)


def ratio(a,p,q=1):
    return a[0]*p//q,-(-a[1]*p//q)


def root(a):
    return isqrt(a[0]*D),isqrt(a[1]*D)+1


def coeff(t,case):
    s = add(one,neg(mul(t,t)))
    u = root(add(add(ratio(root(add(one,add(s,mul(s,s)))),2),ratio(one,2)),s))
    if case<2:
        x,y = add(t,u if case==0 else neg(u)),(0,0)
    else:
        v = mul(root(ratio(one,3)),s)
        x,y = neg(t),(v[0]*D//u[1],-(-v[1]*D//u[0]))
    mod = root(add(mul(x,x),mul(y,y)))
    assert mod[0]>0
    inv = D*D//mod[1],-(-D*D//mod[0])
    eps = mul(x,inv),neg(mul(y,inv))
    re,im = add(mul(x,x),neg(mul(y,y))),ratio(mul(x,y),2)
    # Padded enclosures for U/2, epsilon*U/2 and epsilon*V/4.
    z = neg(add(one,ratio(re,1,3))),ratio(im,1,3)
    j = neg(add(eps[0],ratio(mul(x,mod),1,3))),neg(add(eps[1],ratio(mul(y,mod),1,3)))
    c = ratio(mul(mod,add(ratio(one,9),neg(re))),2,27),neg(ratio(mul(mod,im),2,27))
    return mod[1],eps,j,c,z


def positive(b,size):
    # Coefficients in the degree-six Bernstein basis. Each child
    # is multiplied by 64, which keeps signs and avoids division.
    if min(b)>=0 and max(b)>0:
        return size
    if max(b)<=0 or size==1:
        return 0
    a,b,c,d,e,f,g = b
    ab,bc,cd,de,ef,fg = a+b,b+c,c+d,d+e,e+f,f+g
    ac,bd,ce,df,eg = ab+bc,bc+cd,cd+de,de+ef,ef+fg
    ad,be,cf,dg = ac+bd,bd+ce,ce+df,df+eg
    ae,bf,cg = ad+be,be+cf,cf+dg
    af,bg = ae+bf,bf+cg
    mid = af+bg
    return (positive((64*a,32*ab,16*ac,8*ad,4*ae,2*af,mid),size//2)
            +positive((mid,2*bg,4*cg,8*dg,16*eg,32*fg,64*g),size//2))


def ray(a,b,c,d,e):
    # h=4t on 0<=t<=1, 60 times the Bernstein coefficients.
    a,b,c,d,e = 60*a,40*b,64*c,192*d,1024*e
    v = (a,a+b,a+2*b+c,a+3*b+3*c+d,a+4*b+6*c+4*d+e,
         a+5*b+10*c+10*d+5*e,a+6*b+15*c+20*d+15*e-60*4**7*D)
    return positive(v,1024)


@lru_cache(None)
def mesh(N):
    @lru_cache(None)
    def sin(k):
        k %= 2*N
        if k>N:
            return neg(sin(k-N))
        k = min(k,N-k)
        x = k*pl/N
        y = sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(9))
        return y*D//1-2,y*D//1+2

    def value(i,k):
        box = [sin(j) for j in range(i,i+k+1)]
        return min(x[0] for x in box),max(x[1] for x in box)
    return [[(value(j*k+N//2,k),value(j*k,k)) for k in (4,2,1)] for j in range(N)]


def rotate(z,w):
    return (add(mul(z[0],w[0]),neg(mul(z[1],w[1]))),
            add(mul(z[0],w[1]),mul(z[1],w[0])))


def check(case,left,right,depth):
    m,eps,j,c,z = coeff((left,right),case)
    N = 256 if depth<=7 else 1024
    count = 0
    for r4,r2,r1 in mesh(N):
        X,Y = rotate(eps,r4)
        J = rotate(j,r2)[1]
        C = rotate(c,r1)[1]
        U,V = rotate(z,r2)
        YC = mul(Y,C)
        a = add(mul(YC,YC),ratio(mul(Y,mul(J,mul(J,J))),4,27))[0]
        b = ratio(mul(YC,V),2)
        f = add(mul(V,V),neg(ratio(mul(J,J),4,3)))[0]
        d = ratio(mul(X,C),4)
        e = 4*U[0]
        count += ray(a,b[0],f,d[0],e)+ray(a,-b[1],f,-d[1],e)
    area = 4*pl*count/(N*1024)
    if area**4*3*D > Q(29,20)**4*8*m:
        return [depth]
    assert depth<11, (case,left,right,depth,area,m)
    mid = (left+right)//2
    return check(case,left,mid,depth+1)+check(case,mid,right,depth+1)


for case in (2,1,0):
    leaves = []
    for j in range(128):
        leaves += check(case,j*D//128,(j+1)*D//128,7)
    print("quartic branch",case,"leaves",len(leaves),"depth",max(leaves),flush=True)
