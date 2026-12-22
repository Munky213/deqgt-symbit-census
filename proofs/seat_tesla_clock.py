#!/usr/bin/env python3
"""A 360-slot reversible model, separate from physical claims about a motor."""
from itertools import product
from proof_common import PASS, result, module_main

SLOTS=360
PATENT_FIGURES=((1,360),(2,45),(3,90),(4,135),(5,180),(6,225),(7,270),(8,315))


def check(ok, detail):
    if not ok:
        raise AssertionError(detail)


def slot(k):
    return (k-1)%SLOTS+1


def run():
    count = 0
    for start, advance in product(range(1,361), repeat=2):
        new = slot(start+advance)
        check(slot(new-advance)==start, (start,advance,new))
        # Angles on adjacent turns are identical; explicit turn count recovers the input lift.
        turns, k = divmod(start+advance-1,SLOTS)
        check(k+1==new and turns*SLOTS+k+1-advance==start, ("lift",start,advance))
        count+=1
    check(count==129600,"incomplete finite-angle census")
    current=360
    for _, expected in PATENT_FIGURES:
        check(current==expected, ("patent figure",current,expected))
        current=slot(current+45)
    check(current==360,"eighth-turn closure")
    vectors=0
    for x,y in product(range(-4,5),repeat=2):
        if (x,y)==(0,0):
            continue
        a,b=-y,x
        check((b,-a)==(x,y) and a*a+b*b==x*x+y*y, (x,y))
        vectors+=1
    check(vectors==80 and slot(360)==slot(720),"angle is not unwrapped history")
    return [result("45 Tesla drawn sequence and discrete replay",
                   f"{count}:{count} reverse and lift checks; 8:8 drawing positions; {vectors}:{vectors} integer quarter turns",
                   "129600 transitions, 8 stated phases, 80 quarter-turn vectors",
                   "0:1 model residual", PASS,
                   "US381968A documents rotating poles; the grid and inverses are a modern Symbit model")]


if __name__=="__main__":
    module_main(run())
