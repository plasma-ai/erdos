from fractions import Fraction as Q

a, z, q, b, w, r, c = map(Q, (
    '1.0001', '1.0001', '2.48909', '1.16312', '1.34305', '1.34288', '3.3912'))
def bounds(x):
    t = 1 - 1/x
    assert 0 < t < Q(3, 5)
    s = sum(t**j/j for j in range(1, 101))
    return s, s + t**101/(101*(1-t))

Z, W, P, R = map(bounds, (z, w, q, r))
def margins(i):
    return (1-z+a*Z[i], 1-w+b*W[i], c*W[i]-1, 1-c*R[1-i],
            3-a*P[1-i]-b*R[1-i]-2/(q*r)-1/q-1/r)

targets = (4999833000, 4273057000000, 211199868000000,
           218077141000000, 317439143000000)
for u, v, target in zip(margins(0), margins(1), targets):
    if not target < u*10**18 <= v*10**18:
        raise ArithmeticError("failed margin")
    print(u*10**18//1, v*10**18//1)
