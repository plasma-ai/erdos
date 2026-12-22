"""Finite arithmetic for sections 2-4 and continuous bounds in sections 4 and 5."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial, isqrt

if not __debug__:
    raise SystemExit('Run without -O so every assertion is checked')


def D(d):
    return d*(d+1)//2


def J(d):
    return D(d-1)


def endpoint(m):
    total = 0
    gl = 1
    for d in range(1,m+1):
        gl *= (2**d-1) << (d-1)
        w = m-d
        if w <= D(d):
            spaces = 1
            for i in range(1,w+1):
                spaces,rem = divmod(spaces*((1<<(D(d)-w+i))-1),(1<<i)-1)
                assert rem == 0
            total += (spaces-1)//gl+1
    return total


@lru_cache(None)
def K(n):
    return (n**32-1).bit_length()


def cap(c,p):
    i = 0
    while p**(i+1) < 1<<c:
        i += 1
    return i


@lru_cache(None)
def seed(a,c):
    h = min(cap(c,15),a//2)
    u = cap(c,3)
    if h == 0:
        return 0
    x = h*K(2*c)
    return ((u+1)*K(h+1) + x + 64)*128 + (x+32)**2


T = [[0]*(a+1) for a in range(256)]
for d in range(256):
    for a in range(d+1,256):
        i = a-d-1
        T[a][d] = T[a-1][d] + D(d) + min(J(i),i*d)
B = list(map(max,T))
goals = {m:endpoint(m) for m in range(10,21)}
assert all(x <= y for x,y in zip([1,2,5,15,52,231,1543,20169,1090235,408641062],
                                  [2,5,14,51,267,2328,56092,10494213,goals[10],goals[11]]))
limit = 1<<18
least = list(range(limit))
for i in range(2,512):
    if least[i] == i:
        for j in range(i*i,limit,i):
            least[j] = min(least[j],i)


def factors(n):
    while n > 1:
        p = least[n]
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        yield p,e


labels = [0,1]
exceptions = []
passed = skipped = 0
for n in range(2,limit):
    a = (n & -n).bit_length()-1
    q = n >> a
    fac = list(factors(q))
    r = 0
    if n >= 60 and a >= 2 and len(fac) >= 2:
        r = 1<<((seed(a,max(5,q.bit_length()))+4095)//4096)
    charge = 1 << B[a]
    for p,e in [(2,a)]+fac:
        other = n//(p**e)
        if p != 2:
            charge *= p**(e*(e*e//4)//2)
        h = other
        for k in reversed(range(1,e+1)):
            r += labels[h]*(k+1)*(1 if p == 2 and k == 1 else other//k)
            h *= p
    labels.append(r)
    if n <= 2000:
        continue
    if q < 17:
        skipped += 1
        continue
    goal = goals[n.bit_length()]
    if n == 21504:
        assert F(charge*r,goal) == F(343769857467130473597315480676967907328,
                                      151093852377756658720486116804526325525844710057)
    if charge*r <= goal:
        passed += 1
        continue
    exceptions.append(n)
    assert a == 0 and fac == [(3,fac[0][1])]
    v = fac[0][1]
    assert 1 + sum((d//2+1)*3**(d+(v-d-1)*D(d)+d*J(v-d)) for d in range(1,v)) < goal
assert (passed,skipped,exceptions) == (260084,56,[2187,6561,59049])
print("First interval",passed,skipped,exceptions,"endpoints",goals[10],goals[11])


def odd(q):
    words = 1
    total = b = 0
    for p,e in reversed(list(factors(q))):
        total += (b*e+e*(e*e//4)//2)*K(p)
        words *= comb(b+e,e)
        b += e
    return F(K(words)+total,32)


assert [F(c**3,20)-max(odd(q) for q in range((1<<(c-1))+1,1<<c,2))
        for c in range(5,9)] == [F(47,32),F(177,40),F(22,5),F(271,160)]
for c in (19,20):
    u = cap(c,3)
    assert 2*u+F(K(factorial(u)),32)+c*max(u,F(u*u,8)) <= goals[c].bit_length()-1


def Q(m):
    return F(2*m*m*(m-6),27)


@lru_cache(None)
def lower(m):
    powers = [w*(D(m-w)-w)-(m-w)**2 for w in range(m) if w <= D(m-w)]
    return max(Q(m),max(powers),goals[19].bit_length()-1 if m == 19 else 0)


def V(a,c):
    u = cap(c,3)
    return F(c**3,20)+a*u+2*(a+u)+F(K(comb(a+u,u)),32)+F(seed(a,c),4096)


assert V(0,21) < Q(21)
assert B[14]+V(14,5) == F(1399801,4096) < lower(19) == 356


def inventory(c,j):
    return F(K(j+1),32)+max(B[i]+V(i,c) for i in range(j+1))


def source(c,a,d,js):
    largest = 0
    for j,t,e in js:
        if j > a or t > d:
            continue
        k = a-j
        g = min(d+e,k)
        value = k*g+j*d+t*(d-t)+(c+1)*g+(g+1)//2
        if t and k:
            value += (t-1)*(k-1)
        largest = max(largest,value)
    return largest


def marked(d,w,room):
    top = min(w,D(d))
    room = (room - w*D(d)+d*d-4 - F(K((top+1)*(min(top,d)+1)),32))//1
    for t in range(top+1):
        b = w-t
        # Ignore the saving first. The remaining terms increase in s.
        def cost(s):
            return b*min(J(t),2*t*s//3)+J(b)*s-t*t
        if cost(min(t,d)) <= room:
            continue
        r = 0
        while D(r) < t+2:
            r += 1
        penalty = max(0,J(d-2*r+2)-t-2) if 2*r-2 <= d else 0
        for s in range(min(t,d)+1):
            if D(s) >= t:
                assert cost(s)-max(0,s-r)*penalty <= room,(d,w,t,s,room)


counts = Counter()
margins = []
for c in range(5,64):
    if c > 5:
        assert inventory(c,2*c-1) <= F(3*c**3,2)
    jmax = c if c in (5,6) else 2*c-1
    N = 6 if c == 5 else inventory(c,jmax)
    js = [(0,0,0)]
    for j in range(1,jmax+1):
        for t in range(1,min(3 if c==5 else j,j)+1):
            js.append((j,t,J(t)+min(J(j-t),t*(j-t))))
    for a in range(max(1,19-c),256):
        goal = lower(a+c)
        v = V(a,c)
        if goal >= v+B[a]:
            counts[0] += 1
            margins.append((goal-v-B[a],c,a))
            continue
        R = a.bit_length()
        for d in range(1,a+1):
            if goal >= T[a][d]+v+R:
                counts[1] += 1
                continue
            out = source(c,a,d,js)+N+R
            if c*D(d)-2*c*(a-d)-c*c-2 >= out:
                counts[2] += 1
                continue
            marked(d,a-d,goal-out)
            counts[3] += 1
print("Middle",counts,min(margins))
assert counts == {0:13752,1:151190,2:26337,3:45214}
assert min(margins) == (F(24583,4096),5,52)


def polynomial(c,a):
    r = F(3*a,5)
    cost = F(3*c**3,2)
    if c >= 9:
        C = a*a + F(a*a,100)+(c+2)*a+cost
        deriv = F(a,5)
        M = C+F(a*a,24)
    else:
        t,e = (3,4) if c == 5 else (2*c-1,J(2*c-1))
        deriv = a+t+c+2
        C = a*(e+t-1)+deriv*r+(c+2)*e+cost
        M = C-a*r+F(3*a*a,8)
    return (c*(r+F(5,2))-deriv,c*r*(r+5)/2-2*c*a-c*c-C-3,Q(a+c)-F(2*a**3,27)-a-5-M)


for width in range(5,65):
    for i in range(4 if width == 64 else 1):
        for j in range(4):
            values = [0]*3
            for u,v in ((u,v) for u in range(i+1) for v in range(j+1)):
                a = 256+v+4*u
                for k,x in enumerate(polynomial(width+u,a)):
                    values[k] += (-1)**(u+v+i+j)*comb(i,u)*comb(j,v)*x
            assert min(values) >= 0 and (i+j or min(values)>0)


def cover(growth):
    queue = [(F(0),F(3,5),F(0),F(1),0)]
    best,number,deep = 1,0,0
    while queue:
        x,X,y,Y0,n = queue.pop()
        Y = min(Y0,1-x)
        if y > Y:
            continue
        b = 1-x-y
        m = min(X,Y)
        if growth:
            bound = 0
            for j in range(4):
                z,Z = F(j,256),min(Y,F(j+1,256))
                if z > Z:
                    continue
                quad = X*(X+Z)/2
                slope = max(0,min(quad-y*z,Z*(F(33,8)-3*x+2*Y+8*Z)))
                full = (Y-z)*slope+(F(1,8)+2*Z)*Z*Z+b*(quad+Y*(Y-z)/2+m*max(0,b-z)/2)
                bound = max(bound,(F(13,4)+2*Z)*Z*Z+min(X*(1-x)/2,full))
            gap = F(2,27)-bound
        else:
            z = F(1,256)
            scaled = (2*Y*z+9*z*z/4)*2**36
            r = isqrt(scaled//1)
            R = F(r+(r*r<scaled),2**18)+z/2
            B0 = max(0,max(0,x-2*(R-z))**2-z*(X+2*Y)-4*z*z)
            def h(g):
                return max(g*min(m,R),g*m-B0*max(0,m-R))
            gap = F(4,27)-X*X*(1-X)-min(h(b*(b+4*y/3)),b*Y*Y+h(b*b))
        if gap > 0:
            best,number,deep = min(best,gap),number+1,max(deep,n)
            continue
        assert n < 16
        for i in range(2):
            for j in range(2):
                p,q = (X-x)/2,(Y0-y)/2
                queue.append((x+i*p,x+(i+1)*p,y+j*q,y+(j+1)*q,n+1))
    return number,deep,best


results = cover(False),cover(True)
print("Continuous",results)
assert results == ((566,11,F(6687193,28991029248000)), (4284,10,F(7183,22649241600)))
