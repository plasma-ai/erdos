"""Recover trial contours by a minimum over hundredths, then compare."""
from ast import parse, literal_eval, Assign
from decimal import Decimal as D, getcontext
from itertools import groupby
from math import comb, factorial
from pathlib import Path
import sys

getcontext().prec = 48
nu = D(1000)/433
pi = D('3.14159265358979323846264338327950288419716939938')


def slopes(caps):
    i = 0
    while i+1 < len(caps):
        slope, end = max(((caps[j]-caps[i])/(j-i), j) for j in range(i+1,len(caps)))
        yield from [slope]*(end-i)
        i = end


def cell(m, a, b, previous):
    u = m-1
    trials = set(map(D,range(u))) | {D(1)/4, D(1)/2} | {D(j*u)/4 for j in range(1,4)}
    shrink = min((u-m*a*t/(1+t))/(u-t) for t in trials)
    mean = min(b,(nu-a)/u,(nu*shrink+b)/u)
    caps = [D(0)]
    for j in range(1,m):
        x = min(j*b,nu-a)
        if j<u:
            x = min(x,1+D(2*j)/(u-j)-a)
        if m>=5:
            x = min(x,1+j*(nu+1)/u-a)
        caps.append(x)
    differences = list(slopes(caps))
    powers = [D(0),D(0)]+[sum(x**j for x in differences) for j in range(2,m+1)]
    series = [D(1)]
    for j in range(1,m+1):
        series.append(sum(powers[h]*series[j-h] for h in range(1,j+1))/j)
    coeff = [D(1),D(0)]
    for j in range(2,m+1):
        first = sum(previous[i]*(shrink**i if i else 1)*(b/u)**(j-i)*
                    abs(comb(u-i,j-i)-(u*comb(u-i,j-i-1) if i<j else 0))
                    for i in range(min(j,u)+1))
        second = series[j]+sum((i-1)*b**i*series[j-i]/factorial(i) for i in range(2,j+1))
        coeff.append(min(first,second,comb(m,j)*min(b,nu/m)**j,
                         comb(u,j)*mean**j+b*comb(u,j-1)*mean**(j-1)))
    return coeff


def grid():
    cells = {2:[(D(1),[D(1),D(0),D(1)])]}
    for m in range(3,6):
        previous = list(map(max,zip(*(v for _,v in cells[m-1]))))
        cells[m] = [(D(i)/128,cell(m,D(i)/128,D(i+1)/128,previous)) for i in range(128)]
    return cells


def choose(n, k, rows):
    m = n-k
    v = pi/(2*k)
    sin = sum((-1)**i*v**(2*i+1)/factorial(2*i+1) for i in range(22))
    cos = sum((-1)**i*v**(2*i)/factorial(2*i) for i in range(22))
    for a,e in rows:
        sigma = min(1,nu/(m*a)) if a else 1
        w = (D(1+sigma)**m).sqrt()
        if a:
            w = min(w, sum(x/a**j for j,x in enumerate(e)))
        candidates = []
        for h in range(105,191):
            t = D(h)/100
            eta = 1/t**2
            alpha = min(1/(1-eta**2),1+sigma*eta**2/(1-eta))
            z = ((1-eta**2)**m).sqrt()
            if a:
                terms = [x*(eta/a)**j for j,x in enumerate(e) if j>=2]
                z = max(z,1-sum(terms))
                alpha = min(alpha,1+sum(j*x for j,x in enumerate(terms,2))/(m*z))
            rho = (2*alpha)**k*w/(t**(2*n)*z)
            if rho<1:
                cost = t*(v/sin-1+(alpha/2).sqrt()*(1-v*cos/sin)*rho/(2*n-1))
                candidates.append((cost,h))
        yield min(candidates)[1]


def recover():
    cells = grid()
    return {(n,k):[(h,len(list(g))) for h,g in groupby(choose(n,k,cells[n-k]))]
            for n in (6,7) for k in range(2,n-1)}


if __name__ == "__main__":
    trials = recover()
    source = parse((Path(sys.argv[1])/"descent/check.py").read_text())
    [data] = [literal_eval(v.value) for v in source.body if isinstance(v,Assign)
              and getattr(v.targets[0],"id","")=="CONTOUR"]
    for key,values in trials.items():
        def expand(runs):
            return [h for h,z in runs for _ in range(z)]
        diffs = [(j,x,y) for j,(x,y) in enumerate(zip(expand(values),expand(data[key]),strict=True)) if x!=y]
        print(key,len(diffs),diffs[:8],values)
    if data != trials:
        raise SystemExit(1)
