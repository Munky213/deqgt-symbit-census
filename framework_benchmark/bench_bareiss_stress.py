import itertools, random
import importlib.util
spec = importlib.util.spec_from_file_location("hc", "/tmp/handin_code.py")
hc = importlib.util.module_from_spec(spec)
import sys; sys.argv = ["x"]
# load without running __main__ block: exec source manually up to class def
src = open("/tmp/handin_code.py").read().split('if __name__')[0]
ns = {}
exec(src, ns)
bareiss = ns["bareiss_determinant"]

def det_exact(M):
    # independent exact determinant: fraction-free via Fraction Gaussian elimination
    from fractions import Fraction
    n = len(M); A = [[Fraction(x) for x in row] for row in M]; det = Fraction(1)
    for k in range(n):
        piv = None
        for i in range(k, n):
            if A[i][k] != 0: piv = i; break
        if piv is None: return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]; det = -det
        det *= A[k][k]
        for i in range(k + 1, n):
            f = A[i][k] / A[k][k]
            for j in range(k, n): A[i][j] -= f * A[k][j]
    return int(det)

fails = []; passes = 0; total = 0
tests = []
tests.append([[0,1],[1,0]])            # swap at k=0, true det -1
tests.append([[0,0,1],[0,1,0],[1,0,0]]) # 3x3 swap, true det -1
tests.append([[1,2,3],[2,4,6],[1,1,1]]) # singular after elimination, true det 0... rows dep: det 0
tests.append([[0,2,1],[1,0,3],[2,1,0]])
tests.append([[2,3],[4,1]])            # -10
tests.append([[1,1],[1,0]])            # -1 (Q)
random.seed(42)
for n in (2,3,4):
    for _ in range(300):
        tests.append([[random.randint(-6,6) for _ in range(n)] for __ in range(n)])
# targeted: matrices needing swap at k=1 (zero pivot appears only after first elimination)
tests.append([[1,1,1],[1,1,2],[1,2,1]])
tests.append([[2,2,1],[4,4,3],[1,0,1]])
for M in tests:
    total += 1
    got = bareiss([row[:] for row in M])
    want = det_exact(M)
    if got != want:
        fails.append((M, got, want))
    else:
        passes += 1
print(f"bareiss stress: {passes} pass, {len(fails)} fail, {total} total")
for f in fails[:8]:
    print("FAIL matrix", f[0], "printed code:", f[1], "exact:", f[2])
# sign-only fails?
sign_only = [f for f in fails if f[1] == -f[2] and f[2] != 0]
print("fails that are exactly the negative of the true determinant:", len(sign_only), "of", len(fails))
