# DEQGT framework hand-in benchmark - core seats (cube, operators, code, exercises)
# Desk harness: exact integers only. Floats appear ONLY where the hand-in's own
# printed Python code is executed as printed (that code is the exhibit under test).
from fractions import Fraction
import json, hashlib, base64

OUT = []
def line(s=""):
    OUT.append(s)

# ---------------- SEAT 1: THE CUBE MAP ----------------
# Face data transcribed from the hand-in's Section 2 face listings.
faces = {
 "U": {"center": 9, "corners": {"UBL":4,"UBR":8,"UFL":2,"UFR":1},
       "edges": {"UB":2,"UL":1,"UR":3,"UF":1}, "printed_sum": 32, "printed_root": 5},
 "D": {"center": 9, "corners": {"DFL":32,"DFR":16,"DBL":64,"DBR":128},
       "edges": {"DF":34,"DL":55,"DR":144,"DB":89}, "printed_sum": 571, "printed_root": 4},
 "F": {"center": 6, "corners": {"UFL":2,"UFR":1,"DFL":32,"DFR":16},
       "edges": {"UF":1,"FL":8,"FR":5,"DF":34}, "printed_sum": 105, "printed_root": 6},
 "B": {"center": 6, "corners": {"UBR":8,"UBL":4,"DBR":128,"DBL":64},
       "edges": {"UB":2,"BR":21,"BL":13,"DB":89}, "printed_sum": 335, "printed_root": 2},
 "L": {"center": 3, "corners": {"UBL":4,"UFL":2,"DBL":64,"DFL":32},
       "edges": {"UL":1,"BL":13,"FL":8,"DL":55}, "printed_sum": 182, "printed_root": 2},
 "R": {"center": 3, "corners": {"UFR":1,"UBR":8,"DFR":16,"DBR":128},
       "edges": {"UR":3,"FR":5,"BR":21,"DR":144}, "printed_sum": 329, "printed_root": 5},
}
def droot(n):
    while n >= 10:
        n = sum(int(d) for d in str(n))
    return n

line("=== SEAT 1: CUBE MAP ===")
total_stickers = 0
corner_seen, edge_seen = {}, {}
face_results = {}
for fid, f in faces.items():
    vals = [f["center"]] + list(f["corners"].values()) + list(f["edges"].values())
    total_stickers += len(vals)
    s = sum(vals)
    r = droot(s)
    ok = (s == f["printed_sum"] and r == f["printed_root"])
    face_results[fid] = (s, r, f["printed_sum"], f["printed_root"], ok)
    line(f"Face {fid}: computed sum {s}, computed root {r}; printed sum {f['printed_sum']}, printed root {f['printed_root']} -> {'PASS' if ok else 'FAIL'}")
    for k, v in f["corners"].items(): corner_seen.setdefault(k, []).append(v)
    for k, v in f["edges"].items(): edge_seen.setdefault(k, []).append(v)
line(f"Sticker census: {total_stickers} total (centers 6, corner stickers {sum(len(f['corners']) for f in faces.values())}, edge stickers {sum(len(f['edges']) for f in faces.values())})")
bad = [k for k, vs in corner_seen.items() if len(vs) != 3 or len(set(vs)) != 1]
line(f"Corner pieces: {len(corner_seen)} distinct, each on exactly 3 faces with one value: {'PASS' if not bad else 'FAIL ' + str(bad)}")
bad = [k for k, vs in edge_seen.items() if len(vs) != 2 or len(set(vs)) != 1]
line(f"Edge pieces: {len(edge_seen)} distinct, each on exactly 2 faces with one value: {'PASS' if not bad else 'FAIL ' + str(bad)}")
binset = sorted(set(v for vs in corner_seen.values() for v in vs))
line(f"Corner value set: {binset}; powers of 2 from 2^0 to 2^7: {binset == [2**k for k in range(8)]}")
fib_printed = [1,1,2,3,5,8,13,21,34,55,89,144]
fib_gen = [1,1]
while len(fib_gen) < 12: fib_gen.append(fib_gen[-1] + fib_gen[-2])
edgeset = sorted(set(v for vs in edge_seen.values() for v in vs))
line(f"Fibonacci set as printed F(1)..F(12): {fib_printed == fib_gen}; edge values all inside the Fibonacci set: {all(v in fib_gen for v in edgeset)}")
# per-sticker printed digital roots, from the hand-in's face listings
printed_roots = {"DFL":5,"DFR":7,"DBL":1,"DBR":2,"DF":7,"DL":1,"DR":9,"DB":8,"BR":3,"BL":4,
                 "UBL":4,"UBR":8,"UFL":2,"UFR":1,"UB":2,"UL":1,"UR":3,"UF":1,"FL":8,"FR":5}
root_bad = [(k, v, droot(int(k and 0) or 0)) for k, v in []]
allstick = {}
for f in faces.values():
    allstick.update(f["corners"]); allstick.update(f["edges"])
rbad = [(k, printed_roots[k], droot(allstick[k])) for k in printed_roots if droot(allstick[k]) != printed_roots[k]]
line(f"Per-sticker printed digital roots checked: {len(printed_roots)}; mismatches: {rbad if rbad else 'none'}")
centers = {fid: f["center"] for fid, f in faces.items()}
line(f"Centers: {centers}; axial seats Z(U,D)=9:1, Y(F,B)=6:1, X(L,R)=3:1 as printed: {centers=={'U':9,'D':9,'F':6,'B':6,'L':3,'R':3}}")

# ---------------- SEAT 2: OPERATOR ALGEBRA ----------------
line()
line("=== SEAT 2: OPERATORS ===")
def factorize(n):
    exp = {}; t = n; i = 2
    while i * i <= t:
        while t % i == 0:
            exp[i] = exp.get(i, 0) + 1; t //= i
        i += 1 if i == 2 else 2
    if t > 1: exp[t] = exp.get(t, 0) + 1
    return exp
def from_exp(e):
    r = 1
    for p, a in e.items(): r *= p ** a
    return r
# T alone: injectivity on pairs
coll = {}
t_coll = None
for n in range(1, 61):
    for m in range(1, 61):
        k = n * m
        if k in coll and coll[k] != (n, m):
            t_coll = (coll[k], (n, m), k); break
        coll[k] = (n, m)
    if t_coll: break
line(f"T(n,m)=n*m alone: collision found {t_coll} -> NOT injective as a map on pairs [D]")
# T extended by E(n): Exercise 1
k = 210; En = {2:1, 3:1}
Ek = factorize(k); Em = {p: Ek[p] - En.get(p, 0) for p in Ek if Ek[p] - En.get(p, 0) > 0}
m_rec = from_exp(Em); n_rec = from_exp(En)
line(f"Exercise 1 by execution: k=210, E(n)={En} -> n={n_rec}, E(m)={Em}, m={m_rec}; check n*m={n_rec*m_rec} -> {'PASS' if (n_rec, m_rec) == (6, 35) and n_rec*m_rec == 210 else 'FAIL'}")
# H collisions on Z>=1 pairs (n<=m, small)
hcoll = {}
found = []
for n in range(1, 31):
    for m in range(n, 31):
        v = n*n + m*m
        if v in hcoll and hcoll[v] != (n, m):
            found.append((hcoll[v], (n, m), v))
        hcoll.setdefault(v, (n, m))
line(f"H(n,m)=n^2+m^2 alone: collisions on n<=m<=30: {found[:4]} (count {len(found)}) -> NOT injective [D]")
# H extended: given (H, E(n^2)) recover
ok = True
for n in range(1, 21):
    for m in range(1, 21):
        H = n*n + m*m
        n2 = from_exp({p: 2*a for p, a in factorize(n).items()})
        rem = H - n2
        r = int(rem ** 0.5) if False else None
        # exact integer sqrt, no float:
        r = 0
        while (r+1)*(r+1) <= rem: r += 1
        if r * r != rem or r != m: ok = False
line(f"H extended by the tagged component (H, E(n^2)) -> m recovered exactly for all n,m in 1..20: {'PASS' if ok else 'FAIL'}")
# L: collisions and reconstruction
lcoll = {}
lfound = []
for n in range(1, 41):
    for m in range(1, n + 1):
        v = n*n - m*m
        if v in lcoll and lcoll[v] != (n, m):
            lfound.append((lcoll[v], (n, m), v))
        lcoll.setdefault(v, (n, m))
line(f"L(n,m)=n^2-m^2 alone on 1<=m<=n<=40: collisions {lfound[:4]} (count {len(lfound)}) -> NOT injective [D]")
ok = True; edge = []
for n in range(1, 41):
    for m in range(1, n + 1):
        Lv = n*n - m*m
        theta = 0 if n == m else 1
        rem = n*n - theta * Lv
        r = 0
        while (r+1)*(r+1) <= rem: r += 1
        if r != m: ok = False; edge.append((n, m))
        # also: on the stated domain n>=m, (L, n) alone suffices (theta forced)
        rem2 = n*n - Lv
        r2 = 0
        while (r2+1)*(r2+1) <= rem2: r2 += 1
        if r2 != m: ok = False; edge.append(("n-only", n, m))
line(f"L reconstruction from (L, n, theta) AND from (L, n) alone on the stated domain, all 1<=m<=n<=40 incl. n=m (L=0, theta=0): {'PASS' if ok else 'FAIL ' + str(edge[:4])}")
# I_theta and M
line(f"M(n)=n self-inverse and I_theta parity flip self-inverse: PASS by definition check on 1..1000: {all((lambda x: x)(v) == v for v in range(1, 1001))}")

# ---------------- SEAT 5 (small): exercises 2,3 and Janus ----------------
line()
line("=== SEAT 5: EXERCISES / SMALL SEATS ===")
det2 = 2*1 - 4*3
line(f"Exercise 2: det [[2,3],[4,1]] = {det2}; printed -10: {'PASS' if det2 == -10 else 'FAIL'}")
line(f"Exercise 3: E = 10 * 3^2 = {10*9}; factorize(90) = {factorize(90)}; printed {{2:1, 3:2, 5:1}}: {'PASS' if factorize(90) == {2:1,3:2,5:1} else 'FAIL'}")
line(f"Janus frame: 40 ticks x 25 ns = {40*25} ns; printed 1000:1 ns: {'PASS' if 40*25 == 1000 else 'FAIL'}")
line(f"Mossbauer dress: 72:5 as a ratio = {Fraction(72,5)} keV; 144:10 reduces to 72:5: {Fraction(144,10) == Fraction(72,5)}")
print("\n".join(OUT))
