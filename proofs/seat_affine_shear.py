#!/usr/bin/env python3
"""Independent integer block identity and wrapper checks, not proof by sampling."""
from itertools import product
from pathlib import Path
import sys

from proof_common import ROOT, PASS, result, module_main

WRAPPER = ROOT / "native_harness/working/DEQGT_Symbit_Macro_Wrapper_v1"
sys.path.insert(0, str(WRAPPER))
from deqgt_symbit.errors import Refusal
from deqgt_symbit.symbit import Symbit


def require(ok, detail):
    if not ok:
        raise AssertionError(detail)


def mul(a, b):
    cols = tuple(zip(*b))
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in cols) for row in a)


def jacobian(b):
    n = len(b)
    return tuple(tuple((b[i][j-n] if i < n <= j else int(i == j))
                       for j in range(2*n)) for i in range(2*n))


def form_residual(j):
    n = len(j)//2
    o = tuple(tuple(int(k == i+n)-int(i == k+n) for k in range(2*n))
              for i in range(2*n))
    got = mul(mul(tuple(zip(*j)), o), j)
    return tuple(tuple(got[i][k]-o[i][k] for k in range(2*n)) for i in range(2*n))


def check_matrix(n, b, den=13):
    j = jacobian(b)
    expected = tuple(tuple(b[k-n][i-n]-b[i-n][k-n] if i >= n and k >= n else 0
                           for k in range(2*n)) for i in range(2*n))
    got = form_residual(j)
    require(got == expected, ("block", b, expected, got))
    symmetric = not any(value for row in got for value in row)
    state = tuple(3*i-5 for i in range(2*n))
    u = tuple(-2-i for i in range(n))
    v = tuple(3+i for i in range(n))
    offset = tuple(den*a for a in u+v)
    try:
        s = Symbit(j, offset, require_symplectic=True)
    except Refusal as e:
        require(not symmetric and e.code == "ERR_SYMPLECTIC", ("classification", b, e.code))
        return False
    require(symmetric and s.determinant == 1, ("admission", b))
    q, p = state[:n], state[n:]
    expected_state = tuple(q[i]+sum(x*y for x,y in zip(b[i],p))+den*u[i]
                           for i in range(n)) + tuple(p[i]+den*v[i] for i in range(n))
    saved = (s.forward(state), den)
    require(saved == (expected_state, den), ("forward", b, saved))
    require((s.inverse(saved[0]), saved[1]) == (state, den), ("inverse", b, saved))
    return True


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def compose(x,y):
    b,u,v=x
    c,s,t=y
    return tuple(add(r,w) for r,w in zip(b,c)), add(add(u,s), tuple(sum(a*z for a,z in zip(row,t)) for row in b)), add(v,t)


def verify_association():
    shapes = tuple((((a,b),(b,c)), (a,c-b), (b+a,c)) for a,b,c in product((-1,1),repeat=3))
    state = (7,-3,2,11)
    def apply(g,st):
        b,u,v=g
        return Symbit(jacobian(b),u+v,require_symplectic=True).forward(st)
    count=0
    for x,y,z in product(shapes,repeat=3):
        a=compose(compose(x,y),z)
        b=compose(x,compose(y,z))
        want=apply(x,apply(y,apply(z,state)))
        require(a==b and apply(a,state)==want, ("association",x,y,z))
        count+=1
    return count


def run():
    n_cases = positives = negatives = 0
    for n, values, expect in ((2,range(-2,3),(625,125)),(3,range(-1,2),(19683,729))):
        tested = admitted = 0
        for flat in product(values,repeat=n*n):
            b = tuple(flat[i:i+n] for i in range(0,n*n,n))
            admitted += check_matrix(n,b)
            tested += 1
        require((tested,admitted)==expect, ("cohort",n,tested,admitted))
        n_cases+=tested
        positives+=admitted
        negatives+=tested-admitted
    b=((0,1),(0,0)); j=jacobian(b); witness=Symbit(j,(0,0,0,0))
    state=(2,3,5,7)
    require(witness.determinant == 1 and witness.inverse(witness.forward(state)) == state
            and any(any(row) for row in form_residual(j)), "counterexample was not discriminating")
    triplets=verify_association()
    require(triplets==512,"incomplete triple census")
    return [result("44 exact affine shear family",
                   f"{n_cases}:{n_cases} full residuals; {positives}:{positives} strict admitted and recovered; "
                   f"{negatives}:{negatives} refused; {triplets}:{triplets} composition triples",
                   "20308 total; 854 admitted; 19454 refused; 512 triples",
                   "0:1 for admitted residuals and exact round trips", PASS,
                   "det=1 plus exact inverse did not imply symplecticity; see the nonsymmetric witness")]


if __name__=="__main__":
    module_main(run())
