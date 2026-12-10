"""Exact finite-state proof of the double-ascent enumeration. Python 3.9+."""
from collections import Counter
from itertools import permutations

START = ((-2, -1), None, False)
Q = (1, 0, -2, -1, 0, 1)


def moves(state):
    occupied, last, up = state
    for x in range(-2, 3):
        if x in occupied:
            continue
        rise = last is not None and x > last
        if rise and up:
            continue
        filled = set(occupied) | {x}
        if -2 not in filled:
            continue
        yield tuple(sorted(v-1 for v in filled if v != -2)), x-1, rise


def exhaustive(n):
    return sum(all(abs(v-i)<=2 for i,v in enumerate(p))
               and not any(a<b<c for a,b,c in zip(p,p[1:],p[2:]))
               for p in permutations(range(n)))


def verify():
    states = [START]
    edges = {}
    for s in states:
        edges[s] = tuple(moves(s))
        for t in edges[s]:
            if t not in states:
                states.append(t)
    size = len(states)
    print("reachable states", size)
    v = Counter({START:1})
    vals = [0]
    for n in range(1,10+size):
        w = Counter()
        for s,k in v.items():
            for t in edges[s]:
                w[t] += k
        v = w
        vals.append(sum(k for s,k in v.items() if s[0]==START[0]))
        if n<=8:
            assert vals[n]==exhaustive(n)
    assert vals[1:11]==[1,2,5,9,11,19,27,44,65,104]
    product = [sum(q*vals[n-j] for j,q in enumerate(Q) if j<=n)
               for n in range(len(vals))]
    numerator = [0]*10
    for i,x in enumerate((1,1,-1)):
        for j,y in enumerate((1,1,3,2,0,-1,-1)):
            numerator[i+j+1] += x*y
    assert product==numerator+[0]*size
    print("numerator", numerator, "zero tests", size)
    # Reduction modulo 2. Since Q is monic this suffices over the rationals.
    def mask(coeff):
        return sum((c%2)<<i for i,c in enumerate(coeff))
    a,b = mask(numerator),mask(Q)
    while b:
        if a.bit_length()<b.bit_length():
            a,b = b,a
        if b:
            a ^= b << (a.bit_length()-b.bit_length())
    assert a==1


if __name__=="__main__":
    verify()
