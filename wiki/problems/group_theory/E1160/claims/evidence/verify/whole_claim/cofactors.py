"""Independent exact small-cofactor bounds, sections 5-6."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, isqrt, prod
from pathlib import Path
from sys import argv

if not __debug__:
    raise SystemExit('Run without -O so every assertion is checked')


def memo(f):
    return lru_cache(None)(f)


def D(d):
    return d*(d+1)//2


def J(d):
    return d*(d-1)//2


def log(n):
    assert n > 0
    return (n-1).bit_length()


GL = [1]
for i in range(1,265):
    GL.append(GL[-1]*((1<<i)-1)<<(i-1))


@memo
def gauss(n,k,b=1):
    if not 0 <= k <= n:
        return 0
    if k == 0:
        return 1
    return gauss(n,k-1,b)*((1<<(b*(n+1-k)))-1)//((1<<(b*k))-1)


def supply(m,d):
    return (gauss(D(d),m-d)+GL[d]-1)//GL[d]


@memo
def power(m):
    return max((m-d)*(D(d)-m+d)-d*d+1 for d in range(1,m+1) if m-d <= D(d))


@memo
def endpoint(m):
    return sum(supply(m,d) for d in range(1,m+1))


def form_count(d):
    return (d+1)//2+2*(d//2)


def roots(d,t,index=0):
    if not t:
        return 1
    shapes = form_count(d)
    bound = min(gauss(D(d),t),shapes*gauss(D(d)-1,t-1))
    if not index:
        return bound
    M = min(2**D(d),1+shapes*index*((1<<t)-1))
    if M < 1<<t:
        return 0
    if M == 2**D(d):
        return bound
    v = prod(M-(1<<i) for i in range(1,t))
    count = prod((1<<t)-(1<<i) for i in range(1,t))
    return min(bound,v*shapes//count)


def line(d,i):
    return D(d)+min(i*d,J(i))


@memo
def ordinary_lift(d,w,t):
    s = min(d,t)
    return sum(min(line(d,t+i),D(d)+min(t*s,J(t))+i*s) for i in range(w-t))


@memo
def binary(d,w):
    if w == 0 or d == 1:
        return 1
    value = form_count(d) if w == 1 else min(
        ((1<<line(d,w-1))-1)*binary(d,w-1),
        sum(roots(d,t)<<ordinary_lift(d,w,t) for t in range(1,min(w,D(d))+1)))
    if d+w < 10:
        value = min(value,[1,1,2,5,14,51,267,2328,56092,10494213][d+w])
    if (d,w) == (7,2):
        value = min(value,1139)
    return value


def kappa(s,t):
    return min(2*s*t//3,J(t))


@memo
def loss(d,t):
    r = (1+isqrt(8*t+9))//2
    assert D(r-1) < t+2 <= D(r)
    m = d-2*r+2
    return r,max(0,J(m)-t-2) if m >= 0 else 0


def marked(d,w,t,s):
    r,c = loss(d,t)
    return w*D(d)+2-t*t+(w-t)*kappa(s,t)+s*J(w-t)-c*max(0,s-r)


@memo
def marked_top(d,w,t):
    # For fixed residue s mod 3 the expression is affine between kinks.
    lo = (1+isqrt(8*t-1))//2
    hi = min(d,t)
    assert D(lo-1) < t <= D(lo) and lo <= hi
    r,c = loss(d,t)
    points = {lo,hi,r,3*J(t)//(2*t)}
    candidates = {x+j for x in points for j in range(-3,4) if lo <= x+j <= hi}
    return max(marked(d,w,t,s) for s in candidates)


def prime_part(p,d):
    x = GL[d]
    while x % p == 0:
        x //= p
    return GL[d]//x


def prime_data():
    for p,f in [(3,2),(5,4),(7,3),(11,10),(13,12)]:
        assert [i for i in range(1,f+1) if (2**i-1)%p == 0] == [f]
        assert (2**f-1)%(p*p) and p**(5*p) < 2**(6*f*(p-1))
        for d in range(65):
            i = v = d//f
            while i:
                i //= p
                v += i
            assert prime_part(p,d) == p**v


def affine(d):
    yield 2**d,0,1
    for k in range(1,d+1):
        yield 1<<(k-1),1<<(k-1),GL[k]


def signs(d,w,paid):
    answer = 0
    for t in range(int(w>0),min(w,D(d))+1):
        # The joint unpaid test after clearing denominators is A*I < B*S(I).
        A = 2*paid*gauss(D(d)-t,2)
        B = 3*GL[d]*gauss(w+2,2)
        index = GL[d]
        for h,b,n in affine(d):
            mult = A*n-B*b
            if mult > 0:
                index = min(index,(B*n*h-1)//mult)
        if index:
            orbit = min((h*n+b*index)//n for h,b,n in affine(d))
            answer += (orbit*roots(d,t,index if A else 0))<<ordinary_lift(d,w,t)
    return min(answer,binary(d,w)<<d)


def charge3(d,w,r):
    u = d-2*r
    return (1+u//2)<<(d+w+max(u,r)*w)


@memo
def equivariant(e):
    split = depth = 0
    words = [1,1]
    while len(words) <= e:
        words.append(sum(words[-2:]))
    for d in range(2,e+1):
        w = e-d
        for r in range(1,d//2+1):
            fixed = D(d-2*r)+r*r
            moving = (D(d)-fixed)//2
            assert fixed+2*moving == D(d)
            count = 0
            for t in range(int(w>0),min(D(d),w)+1):
                s,b = min(d,t),w-t
                error = t+kappa(s,t)
                for v in range(max(0,(t-fixed+1)//2),1+min(moving,t//2)):
                    z = t-2*v
                    choices = gauss(fixed,z)*gauss(moving,v,2)*words[b]
                    exponent = sum(max(fixed-z+error+s*i,moving-v+(error+s*i)//2)
                                   for i in range(b))
                    count += choices<<exponent
            split += count
            depth += charge3(d,w,r)*count
    return split,depth


def early():
    worst = (0,0)
    for a in range(10,64):
        lower = endpoint(a+2)
        absolute = equivariant(a)[0]+equivariant(a-1)[1]
        total = 3*absolute
        share = 0
        for d in range(1,a+1):
            full = 3*signs(d,a-d,False)
            part = 2*supply(a+2,d)+3*signs(d,a-d,True)
            if part < full:
                share = 2
            total += min(full,part)
        use = max(F(share,3),F(total,3*lower))
        assert use <= F(97,100),a
        worst = max(worst,(use,a))
        compare_replay(3,a,use)
    print("Early ternary worst",worst)


def bridge():
    worst = (-10**9,)
    for e in range(63,259):
        goal = power(e+3)
        labels = sum(max(1,min(d,t)) for d in range(2,e+1)
                     for t in range(int(d<e),min(e-d,D(d))+1))
        limit = goal-2-log(labels)
        diff = -goal
        for d in range(2,e+1):
            w = e-d
            direct = (e*e+3)//4+e+(11*d+4)//5
            fixed = log(sum(charge3(d,w,r) for r in range(1,d//2+1)))
            if not w:
                diff = max(diff,direct-limit)
                continue
            for t in range(1,min(w,D(d))+1):
                mass = 3*(D(d)-w-t)-11-d*d
                index = d*d
                if D(d)-t >= 3:
                    index = min(index,direct+3-mass)
                    if index < 0 or mass >= fixed+3:
                        continue
                s,b = min(d,t),w-t
                root = 2+min(t*(D(d)-t),t*log(2*d+1)+(t-1)*index)
                exp = direct+root+b*(D(d)+kappa(s,t))+s*J(b)
                if exp > limit:
                    exp = min(exp,fixed+marked_top(d,w,t)-max(0,2*d-3-t)*b)
                diff = max(diff,exp-limit)
        assert diff <= 0,(e,diff)
        worst = max(worst,(diff,e+1))
        compare_replay(3,e+1,F(3,8)+F(1,1<<(2-diff)))
    print("Ternary bridge worst",worst)


tower = [[0]*(260-d) for d in range(260)]
for d in range(1,260):
    for i in range(259-d):
        tower[d][i+1] = tower[d][i]+line(d,i)


@memo
def U(q,h,r):
    return sum(comb(q*h//r,i) for i in range(1+h//r))


def bits(t,u):
    if not t:
        return 0
    return min(u+(t-1)*J(u),t*J(u))


def source(q,e,d,types,hall):
    w = e-d
    total = (2**d+16**d if q==9 else 8**d) if hall else 0
    for tag in set(types):
        simple = tag == -1
        t = 2 if simple else tag
        r = 4 if simple else (2 if q in (9,15) else 3)
        value = 0
        for h in range(d+1):
            if h < r and (h != 0 or not simple):
                continue
            lift = w*d if simple else w*t*max(d-h,h//r)
            value += U(q,h,r)<<(bits(t,d-h)+bits(t,h)+lift)
        total += (value*types.count(tag))<<(e*D(t))
    return total


def scaled(x,shift):
    if shift >= 0:
        return x << shift
    return ((x-1)>>(-shift))+1


def sums(seq):
    # A sum is upper bounded by rounding each term up in a common unit.
    k = max(0,max(seq)-48)
    return sum(1<<max(0,u-k) for u in seq),k


def rank(q,e,d,v,types,hall,reserve,unit,budget):
    w = e-d
    mu = min(w,D(d))
    # First try one of the uniform source estimates from page 14.
    upper = ((2*d*w+J(d)+3*e) if (2 in types or -1 in types) else d*w+e)+4*d+log(e+1)+2
    if v*(D(d)-mu-v-w) >= upper+d*d+reserve+2:
        return 0
    if upper+tower[d][w] <= unit:
        return 1
    S = source(q,e,d,types,hall)
    assert S <= 1<<upper
    if not S:
        return 0
    # Classify individual first-layer dimensions as relatively paid or unpaid.
    need = log(GL[d]*S)+reserve+2
    first = max(0,D(d)-v-w-(need+v-1)//v+1)
    if first > mu:
        return 0
    whole = scaled(S,tower[d][w]-unit)
    if not w or whole <= budget:
        return whole
    if q in (9,15):
        first = 1
    layers = range(max(1,first),mu+1)
    rough = []
    for t in layers:
        s = min(t,d)
        rough.append(w*D(d)-t*t+2+(w-t)*kappa(s,t)+s*J(w-t)+log(s))
    mult,k = sums(rough)
    best = min(whole,scaled(mult*S,k-unit))
    if best <= budget:
        return best
    # First bound a layer by its maximum times the number of possible s.
    by_layer = [marked_top(d,w,t)+log(min(d,t)) for t in layers]
    mult,k = sums(by_layer)
    if k+log(mult*S) <= unit:
        return 1
    exact = [marked(d,w,t,s) for t in layers for s in range(1,min(t,d)+1) if D(s)>=t]
    mult,k = sums(exact)
    return min(best,scaled(mult*S,k-unit))


def run(q):
    odd = q in (9,15)
    c = log(q)
    if q == 9:
        types = {0:[0,0],1:[1,1,1],2:[1,2],3:[1,2,2],4:[2]}
    elif q == 15:
        types = {0:[0],1:[1,1,1],2:[1,1,2,-1],3:[2,-1]}
    else:
        nu = ((q-1)&(1-q)).bit_length()-1
        types = {j:[1] for j in range(1,nu+1)}
    reserve = log(2*len(types)) if odd else 5
    worst = (0,0)
    number = 0
    for a in range(8,260):
        if q<<a <= 2000:
            continue
        number += 1
        unit = max(0,power(a+c)-90) if a >= 64 else 0
        lower = (endpoint(a+c) if (odd and a==8) or (not odd and a<25)
                 else 1<<(power(a+c)-unit))
        action = 0
        if not odd and a < 64:
            for d in range(1,a+1):
                W = (1<<min(a,d*nu))+prime_part(q,d)-1
                if gauss(D(d)-a+d,c) < 4*W*GL[d]*gauss(a-d+c,c):
                    action += binary(d,a-d)*W
        budget = lower//((2*len(types) if odd else 8)*(a+1))
        absolute = 0
        for j in types:
            e = a-j
            for d in range(1 if odd else 3,e+1):
                absolute += rank(q,e,d,c+j,types[j],j==0,reserve,unit,budget)
        if odd:
            assert 2*absolute <= lower,(q,a)
            used = F(2*absolute,lower)
        else:
            used = F(1,4)+F(len(types),32)+F(action+absolute,lower)
            assert used <= 1,(q,a)
            compare_replay(q,a,used)
        worst = max(worst,(used,a))
    x,a = worst
    print(q,number,"worst numerator rounded up per million",-((-x.numerator*10**6)//x.denominator),"at",a,flush=True)


def compare_replay(p,a,value):
    if p == 3 and 12 <= a <= 16:
        result = value
    else:
        result = F(-(-(10**6*value.numerator)//value.denominator),10**6)
    assert replay[p,a] == result,(p,a,result,replay[p,a])


replay = {}
assets = Path(__file__).resolve().parents[2] / 'assets/whole_claim'
for row in (assets / 'primes.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    p,first,last,value = row.split()
    p = int(p)
    assert int(first) <= int(last)
    for a in range(int(first),int(last)+1):
        assert (p,a) not in replay
        replay[p,a] = F(value)
if Path('supplement').is_dir():
    raw = {}
    for row in Path("supplement/arithmetic-replay.txt").read_text().splitlines():
        cells = row.split("\t")
        if len(cells)==10 and cells[0].isdigit():
            p,a,n = map(int,cells[:3])
            assert n == p<<a and (p,a) not in raw
            raw[p,a] = F(cells[-1])
    assert raw == replay
assert set(replay)=={(p,a) for p in (3,5,7,11,13) for a in range(260) if p<<a > 2000}
prime_data()
assert len(argv) > 1
for part in argv[1:]:
    if part == "early":
        early()
    elif part == "bridge":
        bridge()
    else:
        run(int(part))
