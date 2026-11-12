import random
from fractions import Fraction

from fixed_python_reference import bareiss_determinant as bareiss


def det_exact(M):
    """Independent exact determinant by Fraction Gaussian elimination."""
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    det = Fraction(1)
    for k in range(n):
        piv = None
        for i in range(k, n):
            if A[i][k] != 0:
                piv = i
                break
        if piv is None:
            return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            det = -det
        det *= A[k][k]
        for i in range(k + 1, n):
            f = A[i][k] / A[k][k]
            for j in range(k, n):
                A[i][j] -= f * A[k][j]
    return int(det)


tests = []
tests.append([[0, 1], [1, 0]])
tests.append([[0, 0, 1], [0, 1, 0], [1, 0, 0]])
tests.append([[1, 2, 3], [2, 4, 6], [1, 1, 1]])
tests.append([[0, 2, 1], [1, 0, 3], [2, 1, 0]])
tests.append([[2, 3], [4, 1]])
tests.append([[1, 1], [1, 0]])
random.seed(42)
for n in (2, 3, 4):
    for _ in range(300):
        tests.append([[random.randint(-6, 6) for _ in range(n)] for __ in range(n)])
tests.append([[1, 1, 1], [1, 1, 2], [1, 2, 1]])
tests.append([[2, 2, 1], [4, 4, 3], [1, 0, 1]])

fails = []
passes = 0
for M in tests:
    got = bareiss([row[:] for row in M])
    want = det_exact(M)
    if got != want:
        fails.append((M, got, want))
    else:
        passes += 1

print(f"fixed bareiss stress: {passes} pass, {len(fails)} fail, {len(tests)} total")
for f in fails[:8]:
    print("FAIL matrix", f[0], "fixed code:", f[1], "exact:", f[2])
sign_only = [f for f in fails if f[1] == -f[2] and f[2] != 0]
print("fails that are exactly the negative of the true determinant:", len(sign_only), "of", len(fails))
for M in tests[:6]:
    print("target", M, "fixed:", bareiss([row[:] for row in M]), "exact:", det_exact(M))
