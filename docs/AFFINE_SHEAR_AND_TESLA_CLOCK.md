# THE ELECTRON IS MEMORY — INTEGER GEOMETRY

**DEQGT / Symbit • Research direction and geometry-first method: Hans Lee Simmons • Proof and executable replay: Polymath_student**

This note uses the same idea in two settings: compose the operations, state
what must be preserved, and prove what data the reverse path needs. The
operations compose associatively; the physical interpretations do not merge.

## 44 · Affine shear family

Use phase order `(q, p)`, with both vectors of length `n`. For an `n × n`
integer matrix `B` and translation vectors `u, v`, let
`T(B,u,v)(q,p) = (q + Bp + u, p + v)`. Its Jacobian is block-triangular
with identity blocks on the diagonal, so its determinant is **1:1**.
Given output `(Q,P)`, recover `p=P−v`, then `q=Q−Bp−u`.
The full inverse is `T(−B,Bv−u,−v)`. This argument works for all
positive dimensions and does not depend on the finite benchmark.

With the canonical form and Jacobian

```text
Ω = [ 0   I ]     J = [ I   B ]
    [−I   0 ]         [ 0   I ]
```

direct multiplication gives

```text
JᵀΩJ − Ω = [ 0     0   ]
            [ 0   Bᵀ−B ]
```

Therefore **the map is symplectic if and only if B is symmetric**.
The translation changes the path but not its Jacobian. Determinant and
inverse alone do not imply form preservation. For example
`B=((0,1),(0,0))` has a nonzero form residual even though its determinant
is one and its inverse succeeds.

Composition in a fixed order is explicit:

```text
T(B,u,v) after T(C,s,t)  =  T(B+C, u+s+Bt, v+t).
```

The two bracketings of three such maps agree because matrix addition
associates and multiplication distributes over the accumulated translation.
The ordered cross-term matters; this is **not** a commutativity claim.
For a state carried with a positive common denominator `d`, apply
`d·(u,v)` to the integer numerator vector and carry the same `d` back.
This proves exact recovery of the encoded pair, not recovery of any
pre-encoding spelling the record did not retain.

The public check enumerates every 2 × 2 matrix over integers −2 through 2
and every 3 × 3 matrix over −1 through 1. It compares the complete residual
from independent matrix multiplication with the block formula and tests the
existing wrapper in strict mode. Admitted cases are checked against an
independent forward calculation and reversed with the denominator carried.
A separate triple census checks the associative composition rule against
three successive wrapper calls.

## 45 · Tesla’s rotating field as a clock-indexed model

In [US381968A](https://patents.google.com/patent/US381968A/en), Tesla describes
the generator and the shifted poles at successive eighths of a turn. At the
quarter turn, the poles are displaced by 90 degrees. That is the direct
historical anchor. Reading the positions on a 360-slot clock is Hans’s
modern comparison, not a claim that Tesla used Symbit or this notation.

| Patent figure pair | Offset from start | Stored slot |
|---|---:|---:|
| 1 | 0 degrees | 360 |
| 2 | 45 degrees | 45 |
| 3 | 90 degrees | 90 |
| 4 | 135 degrees | 135 |
| 5 | 180 degrees | 180 |
| 6 | 225 degrees | 225 |
| 7 | 270 degrees | 270 |
| 8 | 315 degrees | 315 |

Let `slot(k)=1+((k−1) mod 360)`. Advancing by integer `a` is
`R_a(k)=slot(k+a)`. Composition gives `R_a(R_b(k))=R_(a+b)(k)`; the inverse
is `R_(-a)` when the signed step is known. To retain the unwrapped
end position, keep the turn count as well as the slot. For example,
360 and 720 share a slot, but not a turn. The equality of angles does
not recover a whole motion record without the step and winding.

For a separate exact geometric control, a positive quarter turn sends
`(x,y)→(−y,x)`. Its inverse is `(X,Y)→(Y,−X)`; the invariant is
`x²+y²`. The eighth-turn figure check uses integer angular **labels**,
not an asserted integer Cartesian rotation through 45 degrees.

[US609246A](https://patents.google.com/patent/US609246A/en) concerns an
electric circuit controller; [US613809A](https://patents.google.com/patent/US613809A/en)
concerns remote control of moving vessels or vehicles. They are separate
historical references in Hans’s wider study, not evidence that the
motor’s eighth-turn drawing applies to those devices. This run does not
model a physical device, current, torque, timing tolerance or
thermal behavior.

## Clean-checkout replay

```sh
python3 proofs/seat_affine_shear.py
python3 proofs/seat_tesla_clock.py
```

Both checks use exact integers and the vendored wrapper; no third-party
Python packages are needed for these two entry points. The complete
repository runner invokes them as proof seats 44 and 45. A failed
comparison raises an error and makes the check exit nonzero.

| Scope | Expected record |
|---|---:|
| Full matrix residual comparisons | 20,308:20,308 |
| Strict admissions and source-pair recoveries | 854:854 |
| Strict refusals | 19,454:19,454 |
| Associative composition triples | 512:512 |
| Clock transitions with inverse and retained winding | 129,600:129,600 |
| Published figure offsets replayed by the model | 8:8 |
| Integer quarter-turn inverse and norm checks | 80:80 |

The algebra establishes the identities for the declared domains. These
counts test the implementation on explicit bounded domains. No physical
energy claim, external replication, historical priority claim or
substitution for the approved JOSS snapshot is implied.
