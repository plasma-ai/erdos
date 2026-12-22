"""Other finite checks for the written argument. No author code is loaded."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, gcd, factorial
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError('Assertions required')
base=Path(__file__).parent/'Erdos-931'

def boundary():
    slacks=[]
    for row in (base/'Erdos-931-strict-degree-bound.md').read_text().splitlines():
        if row.startswith('|') and row[1].isdigit():
            k,D,*abc=row[1:-1].split('|')
            k,D=int(k),int(D)
            A,B,R=[list(map(int,x.split(','))) for x in abc]
            assert k==len(slacks)+4 and len(A)==len(B)==len(R)==(k+1)//2
            assert min(A)>0 and min(B)>=0 and min(R)>=0 and max(B[1:])>0 and D>0
            assert max(R)<=11*min(A)
            s=0
            for i in range(k):
                a=min(i,k-1-i)
                s+=(k-1)*(R[a]-B[a])-k*A[a]
                for j in range(k):
                    b=min(j,k-1-j)
                    u,v=comb(k-1,i),comb(k-1,j)
                    for q in range(1,11):
                        assert R[a]<=q*A[b]+B[a]*Q(u,v*q)**2+D*(u==q*v)
            slacks.append(s-2*D*(k-1))
    assert slacks==[0,0,6,4,4,3,2,5,2]
    # Deliberately omit the equality bonus in the monotonicity step.
    A=[1,2,Q(13,4),Q(9,2),Q(23,4)]
    B=[0,Q(1,4),Q(1,4),Q(1,4),Q(20,81)]
    R=[2,Q(13,4),Q(9,2),Q(23,4),Q(23,4)]
    for a in range(5):
        assert A[a]+B[a]+1>=R[a] and 2*A[a]>=R[a]
        for b in range(a):
            for q in range(1,6):
                assert R[a]<=A[b]*q+B[a]*Q(comb(12,a),q*comb(12,b))**2
    print('boundary',slacks)

def rank(M):
    # Exact elimination over Z, reducing by the content. Each vector is a row.
    basis={}
    for v in M:
        for p in sorted(basis):
            t=v[p]
            if t:
                b=basis[p]
                v=[b[p]*x-t*y for x,y in zip(v,b)]
                g=gcd(*v)
                if g:
                    v=[x//g for x in v]
        if any(v):
            basis[next(i for i,z in enumerate(v) if z)]=v
    return len(basis)

def cubic():
    special={(7,7):(1,2,2,3,15),(7,8):(1,4,0,5,15),(7,9):(1,4,0,5,15),
             (8,8):(1,3,2,4,15),(9,9):(0,0,6,9,24)}
    counts=[0,0]
    for k in range(7,17):
        A=k-1
        W=[(-1)**i*comb(A,i) for i in range(k)]
        def vec(r,a,b):
            return [(2*i-A)**a*(2*j-A)**b*W[i]**r*W[j]**(3-r) for i,j in product(range(k),repeat=2)]
        for q in range(k,2*k-3):
            groups=defaultdict(list)
            for a,b,r in product(range(k),range(k),range(4)):
                s=(k-3-a-b)*q+(2-r)*A-1-b
                if s>0:
                    groups[(a+A*r)%2,(b+A*(3-r))%2].append((s,r,a,b))
            if any(len({z[0] for z in lst})>((k+1-u)//2)*((k+1-v)//2)
                   for (u,v),lst in groups.items()):
                counts[0]+=1
            else:
                r,a,b,s,n=special[k,q]
                assert (s,r,a,b) in groups[0,0]
                M=[vec(*t) for gap,*t in groups[0,0] if gap>s]
                assert rank(M)==n==rank([vec(r,a,b)]+M)
                counts[1]+=1
    assert counts==[80,5]
    print('equal cubic',counts)

def equal(k,w,beta,N,winning):
    records=[list(map(int,line.split())) for line in (base/f'Equal{k}-weight{w}.txt').read_text().splitlines()]
    winners=[]
    assert len(records)==N
    D=(-2)**(k-1)*factorial(k-1)
    for c,d,e,a,b,C in records:
        assert c+d+3*e==w and min(c,d,e,a,b)>=0 and C
        I=(k-1)*(c+e)-k-a
        J=(k-1)*(d+e)-k-b
        assert I+J>=0 and (k-1)*I+k*J>=beta
        if (I,J)==(-beta,beta):
            winners.append((c,d,e,a,b))
    assert winners==[winning]
    # Strip P(f)P(g) and use f-xi, g-eta themselves as independent formal
    # variables of the same respective weights. Clear all residue denominators.
    for r,s in product(range(k),repeat=2):
        R=(-1)**r*comb(k-1,r)
        S=(-1)**s*comb(k-1,s)
        X=2*r-k+1
        Y=2*s-k+1
        groups=defaultdict(lambda:defaultdict(int))
        for c,d,e,a,b,C in records:
            z=C*R**(c+e)*S**(d+e)*D**e
            for i in range(min(w-2,a+1)):
                x=z*comb(a,i)*X**(a-i)
                if x:
                    for j in range(min(w-2-i,b+1)):
                        groups[i+1,j+1][c,d,e]+=x*comb(b,j)*Y**(b-j)
        for (i,j),group in groups.items():
            for p,q in product(range(1,w),repeat=2):
                cut=w-p*i-q*j
                if cut<=0:
                    continue
                residual=defaultdict(int)
                for (c,d,e),z in group.items():
                    if not z:
                        continue
                    for h in range(e+1):
                        for a in range(min(cut-e-h,d+1)):
                            residual[a+e-h,h]+=z*comb(e,h)*comb(d,a)*p**(c+e)*q**(d-a)
                assert not any(residual.values()),(k,r,s,p,q,i,j)
    print('equal',k,N,winners)

def intervals():
    allsets=defaultdict(list)
    for k,l,n,d,op,m,e,*_ in json.loads((base/'rank-intervals.json').read_text()):
        allsets[k,l].append((Q(n,d),Q(m,e),op,0))
    for a,lo,hi,op,pt,*_ in json.loads((base/'small-identities.json').read_text()):
        allsets[tuple(a[:2])].append((Q(*lo),Q(*hi),op,pt))
    assert len(allsets)==410
    # Sweep a union whose left endpoint is covered. Track if its right
    # endpoint is included before attaching the next interval.
    count=0
    for (k,l),seg in allsets.items():
        low,high=Q(k-1,l),Q(k,l-1)
        assert k>l>=3
        right,closed=low,low==1
        for a,b,op,pt in sorted(seg,key=lambda z:(z[0],z[2],z[1])):
            assert low<=a<=b<=high and (a==b)==bool(pt)
            assert op in (0,1) and pt in (0,1) and not (op and pt)
            assert a<right or (a==right and (closed or not op)),(k,l,a,b)
            if b>right:
                right,closed=b,bool(pt)
            elif b==right and pt:
                closed=True
            count+=pt
        assert right==high
    print('interval pairs',len(allsets),'singletons',count)

def large():
    for l in range(31,108):
        assert 2*(l-24)*233>=l*(12+3*l)
    for l in range(3,31):
        K={3:197,4:128,5:89,6:84,7:80,8:85,9:87}.get(l,234)
        L=Q((l-1)*(K-1),K)
        H=Q(l)
        # To evade all strict linear inequalities theta must belong to
        # the intersection of the complementary closed half-lines.
        lower,upper=L,H
        for (w,x),v in product([(3,1),(4,2),(5,3),(5,2)],range(2)):
            y=1
            c=2*w-x-y-1
            E=0
            for i,j in product(range(w),repeat=2):
                mult=sum(max(0,w-(i+x)*e-(j+y)*d)
                         for e,d in product(range(1,w),repeat=2) if gcd(e,d)==1)
                E+=min(mult,w+1)*sum(z%2==(v+j)%2 for z in range(l))
            layers=[]
            for r in range(w+1):
                a=r-x
                b=(w-r-y)*(l-1)-y
                for t in range((v+(l-1)*(w-r))%2,2*w*l,2):
                    if max(a*L,a*H)+b>t:
                        layers.append((a,b-t))
            cuts=sorted({L,H}|{Q(i,j) for j in range(1,w+1)
                              for i in range((l-2)*j,l*j+1) if L<Q(i,j)<H})
            for lo,hi in zip(cuts,cuts[1:]):
                theta=(lo+hi)/2
                m,n=-K*E,0
                for i,(a,b) in enumerate(sorted(layers,key=lambda z:z[0]*theta+z[1],reverse=True)):
                    m+=(K-1)*a-x-c*i
                    n+=(K-1)*b
                    if m>0:
                        upper=min(upper,Q(-n,m))
                    elif m<0:
                        lower=max(lower,Q(-n,m))
                    elif n>0:
                        upper=L-1
        assert lower>upper,(l,lower,upper)
    print('large lengths checked')

boundary()
cubic()
for row in [(4,10,2,916,(2,2,2,10,6)),(5,6,1,176,(3,3,0,8,6)),(6,5,1,143,(1,4,0,0,13))]:
    equal(*row)
intervals()
large()
