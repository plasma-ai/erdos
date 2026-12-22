from math import gcd, lcm
import re
import sys
from pathlib import Path

labels = list(map(int, """
2 3 3 5 5 7 5 7 11 11 13 13 17 13 17 19 19 19 23 23
23 29 29 29 31 31 31 37 31 41 43 41 43 37 43 31 43 47 53 47
43 61 41 41 61 47 47 41 73 79 43 47 61 47 71 83 73 67 61 53
53 67 59 103 107 103 109 113 79 103 103 107 83 67 83 67 113 83 79 71
73 103 89 103 101 79 101 107 97 83 101 101 103 89 103 101 89 89 101 97
97 97 97 97 97 97 97 191 197 163 191 109 131 199 179 173 199 127 199 151
211 193 193 197 181 167 197 173 193 179 173 163 137 137 167 197 197 157 157 149
131 163 199 211 151 151 149 193 199 197 197 173 149 173 199 167 163 163 173 173
157 163 191 199 193 163 173 197 179 167 181 163 199 193 197 167 181 191 199 173
193 181 193 191 197 179 191 197 191 199 191 197 199 197 197 199 193 193 191 199
197 197 197 199 197 197 199 199 199 347 241
""".split()))
splits = """
1 4029639598 25970038185
1 597400199 51940076370
2 3432239399 51940076370
2 30432359 51940076370
3 177892183 11130016365
3 6149035241 311640458220
5 5536939 903305676
5 29881539 3312120812
6 37106416381 5713408400700
6 25678291319 5713408400700
9 3520187831 34280450404200
9 1970727917 623280916440
9 34256599957 17140225202100
11 117890228609 51420675606300
11 34208283533 25710337803150
16 213831204731 174324746984752
16 3197967125333 5752716650496816
18 142776482538959 143817916262420400
18 2286634159870117 5321262901709554800
24 10658441105846658564953 17935134484658062065193800
24 796497000815658011939 3587026896931612413038760
""".strip().splitlines()

def check(ok, name):
    if not ok:
        raise ValueError(name)

def den(r):
    return (r+1)*(2*r+1)

rows = {r: [] for r in range(1,201)}
for t in splits:
    r, a, b = map(int, t.split())
    rows[r].append((a,b))
weights = [(r,a,b) for r in rows for a,b in (rows[r] or [(1,den(r))])]
check(len(labels)==len(weights)==211, "length")
data = [(r,q,a,b) for q,(r,a,b) in zip(labels,weights)]

if len(sys.argv)>1:
    t = Path(sys.argv[1]).read_text().split("ALLOCATION = [\n")[1].split("]")[0]
    found = []
    for line in t.splitlines():
        m = re.fullmatch(r"    \((\d+), (\d+), (\d+), (\d+)\),", line)
        check(m is not None, "format")
        found.append(tuple(map(int, m.groups())))
    check(found==data, "transcription")

nums = set(range(2,402))
for f in range(2,21):
    nums.difference_update(range(f*f,402,f))
P = sorted(nums)
check(len(P)==79 and P[-1]==401, "sieve")
A,B = 4029639598,25970038185
D = lcm(B,*[den(r) for r in range(1,401)],
        *[p-1 for p in P],*[b for r,q,a,b in data])
N = A*(D//B)
T = sum(D//den(r) for r in range(1,14))
H = sum(D//(p-1) for p in P if p<=23)
check(T*5736673800==2014819799*D and H*7920==17927*D, "cut")
check(T*B==H*A and 3*B<25*A<25*B, "constant")
print("digits", A*10**26//B)

def test(data):
    check(len({(r,q) for r,q,a,b in data})==len(data)==211, "size")
    x = {}
    for r,q,a,b in data:
        check(1<=r<=200 and r<q<=2*r+1 and q in nums, "support")
        check(a>0 and b>0 and D%b==0, "rational")
        x[r,q] = a*(D//b)
    for r in rows:
        check(sum(x.get((r,p),0) for p in P)==D//den(r), "row")
    room = {p:N-(p-1)*sum(x.get((r,p),0) for r in rows) for p in P}
    check(min(room.values())>=0, "capacity")
    check([p for p in P if room[p]==0]==[2,3,5,7,11,13,17,19,23,29,31,43], "active")
    for r in range(201,401):
        p = min(nums-set(range(2,r+1)))
        check(r<p<2*r, "tail label")
        room[p] -= (p-1)*(D//den(r))
    check(min(room.values())>=0, "overlap")
    return room

S = test(data)
J = [p for p in P if p>201]
p = min(J,key=S.get)
g = gcd(S[p],D)
print("overlap",len(J),p,S[p]//g,D//g)
check(51940076370*sum(a*(D//b) for r,q,a,b in data if q==3 and r==1)==597400199*D, "first")
check(51940076370*sum(a*(D//b) for r,q,a,b in data if q==3 and r==2)==3432239399*D, "second")
over = [(r,211 if 105<=r<=120 else q,a,b) for r,q,a,b in data]
for bad,reason in [(over,"overlap"),(data[:-1],"size"),(data[1:]+[data[1]],"size"),
                   ([(1,4,1,6)]+data[1:],"support"),
                   ([(1,2,0,6)]+data[1:],"rational"),
                   ([(1,2,1,6)]+data[1:],"row"),
                   ([(1,2,1,12),(1,3,1,12)]+data[2:],"capacity")]:
    try:
        test(bad)
    except ValueError as e:
        check(str(e)==reason, "unexpected rejection")
    else:
        raise ValueError("missed rejection")
# Each listed descent is legal for its actual cell.
Q = [(4**(j+1),3**j) for j in range(1,7)]
cores = [q for q in range(6,23) if q & (q-1)]
dst = [5,6,7,9,9,10,11,12,12,14,15,15,15,17,18]
check(len(cores)==len(dst), "descent size")
for q,b in zip(cores,dst):
    (u,v), = [(u,v) for u,v in Q if u<q*v and 3*q*v<=4*u]
    check(4*b*v>3*u and 5<=b<q and b & (b-1), "descent")
for (u,v),m in zip(Q,[8,10,13,17,23]):
    check(4*u<3*m*v and 2*m*v<=3*u, "donor")
    print("donor",m,"in (5.4)",28*u<=20*m*v<=29*u)
print("verified")
