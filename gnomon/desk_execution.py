"""Desk execution for the gnomon-symbit bridge audit.

All arithmetic in the mathematical seats uses Python integers.
No float constructor, float literal, or inexact division is used.
"""

from itertools import product


def matmul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0])))
        for i in range(len(a))
    )


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(len(a))) for i in range(len(a[0])))


def matvec(a, v):
    return tuple(sum(a[i][j] * v[j] for j in range(len(v))) for i in range(len(a)))


def det2(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


OMEGA2 = ((0, 1), (-1, 0))
IDENT2 = ((1, 0), (0, 1))
OMEGA4 = (
    (0, 0, 1, 0),
    (0, 0, 0, 1),
    (-1, 0, 0, 0),
    (0, -1, 0, 0),
)
IDENT4 = tuple(tuple(1 if i == j else 0 for j in range(4)) for i in range(4))


def symplectic_residual(m, omega):
    left = matmul(matmul(transpose(m), omega), m)
    return tuple(tuple(left[i][j] - omega[i][j] for j in range(len(omega))) for i in range(len(omega)))


lines = []
def record(label, value):
    lines.append(f"{label}: {value}")


# Seat 1: gnomon growth, odd sums, induction-facing finite census, and placement.
gnomon_cases = 0
for n in range(1, 10001):
    assert n * n + (2 * n + 1) == (n + 1) * (n + 1)
    assert (n + 1) * (n + 1) - (2 * n + 1) == n * n
    gnomon_cases += 1
record("SEAT 1 gnomon forward and inverse cases", f"{gnomon_cases}:{gnomon_cases} PASS")

odd_sum_cases = 0
for n in range(1, 10001):
    assert sum(2 * k - 1 for k in range(1, n + 1)) == n * n
    odd_sum_cases += 1
record("SEAT 1 sum of first n odd counts cases", f"{odd_sum_cases}:{odd_sum_cases} PASS")
record("SEAT 1 printed step", "3 squared plus (2 times 3 plus 1) equals 9 plus 7 equals 16")

# A final 4 by 4 filled square has four corner embeddings for a removed 3 by 3 square.
final_square = {(x, y) for x in range(4) for y in range(4)}
corner_squares = []
for ox, oy in product((0, 1), repeat=2):
    inner_square = {(x + ox, y + oy) for x in range(3) for y in range(3)}
    shell = final_square - inner_square
    assert len(inner_square) == 9 and len(shell) == 7
    corner_squares.append((inner_square, shell))
record("SEAT 1 positioned 3-square embeddings inside final 4-square", f"{len(corner_squares)}:1")
record("SEAT 1 lost without placement history", "which 9 cells were original and which 7 cells were added")


# Seat 2: B-007. K is absent from the poster face and is supplied by the package JSON.
q = (3, 5, 7, 11, 13)
p = (2, 3, 5, 7, 11)
K = (
    (1, 1, 0, 0, 1),
    (1, 1, 1, 0, 0),
    (0, 1, 1, 1, 0),
    (0, 0, 1, 1, 1),
    (1, 0, 0, 1, 1),
)
assert K == transpose(K)
Kq = matvec(K, q)
P = add(p, Kq)
recovered_p = sub(P, matvec(K, q))
assert Kq == (21, 15, 23, 31, 27)
assert P == (23, 18, 28, 38, 38)
assert recovered_p == p
record("SEAT 2 package K symmetry", "PASS")
record("SEAT 2 Kq", str(Kq))
record("SEAT 2 transformed P", str(P))
record("SEAT 2 recovered p", str(recovered_p))

zero5 = tuple(tuple(0 for _ in range(5)) for _ in range(5))
ident5 = tuple(tuple(1 if i == j else 0 for j in range(5)) for i in range(5))
neg_ident5 = tuple(tuple(-ident5[i][j] for j in range(5)) for i in range(5))
J10 = tuple(
    tuple(
        (ident5[i][j] if i < 5 and j < 5 else
         K[i - 5][j] if i >= 5 and j < 5 else
         ident5[i - 5][j - 5] if i >= 5 and j >= 5 else 0)
        for j in range(10)
    )
    for i in range(10)
)
OMEGA10 = tuple(
    tuple(
        (ident5[i][j - 5] if i < 5 and j >= 5 else
         neg_ident5[i - 5][j] if i >= 5 and j < 5 else 0)
        for j in range(10)
    )
    for i in range(10)
)
assert symplectic_residual(J10, OMEGA10) == tuple(tuple(0 for _ in range(10)) for _ in range(10))
record("SEAT 2 J transpose Omega J minus Omega", "zero matrix PASS")

# One worked vector cannot identify K: a second symmetric integer matrix gives the same Kq.
v = (5, -3, 0, 0, 0)
N = tuple(tuple(v[i] * v[j] for j in range(5)) for i in range(5))
assert N == transpose(N)
assert matvec(N, q) == (0, 0, 0, 0, 0)
K_alternate = tuple(tuple(K[i][j] + N[i][j] for j in range(5)) for i in range(5))
assert K_alternate != K and matvec(K_alternate, q) == Kq
record("SEAT 2 alternate symmetric K with same printed Kq", "FOUND; poster vector alone does not identify K")


# Seat 3: T-006 as a complete-state plus history machine.
initial = {(0, 2), (1, 2), (0, 3), (1, 3)}
placed = {(2, 2), (3, 2), (2, 3), (3, 3)}
pre_clear = initial | placed
cleared_rows = (2, 3)
archive = set(pre_clear)
visible = set()
assert len(initial) == 4 and len(placed) == 4 and len(pre_clear) == 8
assert len(visible) == 0 and len(archive) == 8
reconstructed_pre_clear = set(archive)
recovered_initial = reconstructed_pre_clear - placed
assert recovered_initial == initial
record("SEAT 3 conservation count", "4 input plus 4 placed equals 8 before clear equals 0 visible plus 8 archived")
record("SEAT 3 inverse residual in cells", f"{len(recovered_initial ^ initial)}:1")


# Seat 4: boundary-crossing tiling.
O = ((0, 0), (1, 0), (0, 1), (1, 1))
placements = []
for ox, oy in ((0, 0), (2, 0), (0, 2), (2, 2)):
    placements.append(tuple((x + ox, y + oy) for x, y in O))
all_cells = [cell for piece in placements for cell in piece]
assert len(all_cells) == len(set(all_cells)) == 16
assert set(all_cells) == final_square
inner_counts = tuple(sum(1 for x, y in piece if x < 3 and y < 3) for piece in placements)
shell_counts = tuple(4 - count for count in inner_counts)
assert inner_counts == (4, 2, 2, 1)
assert shell_counts == (0, 2, 2, 3)
assert sum(inner_counts) == 9 and sum(shell_counts) == 7
assert 7 % 4 == 3
record("SEAT 4 tile inner counts A B C D", str(inner_counts))
record("SEAT 4 tile gnomon counts A B C D", str(shell_counts))
record("SEAT 4 totals", "9 original plus 7 gnomon equals 16")
record("SEAT 4 gnomon alone modulo tetromino area", "7 mod 4 equals 3; no whole-tetromino partition")


# Seats 5 and 9: rotation, reflection, four-dimensional lift, and L chirality.
R = ((0, -1), (1, 0))
R_INV = ((0, 1), (-1, 0))
assert det2(R) == 1 and symplectic_residual(R, OMEGA2) == ((0, 0), (0, 0))
assert matmul(R_INV, R) == IDENT2
R2 = matmul(R, R)
R4 = matmul(R2, R2)
assert R4 == IDENT2
S4 = (
    (R[0][0], R[0][1], 0, 0),
    (R[1][0], R[1][1], 0, 0),
    (0, 0, R[0][0], R[0][1]),
    (0, 0, R[1][0], R[1][1]),
)
assert symplectic_residual(S4, OMEGA4) == tuple(tuple(0 for _ in range(4)) for _ in range(4))
record("SEAT 5 rotation determinant", "1:1")
record("SEAT 5 rotation symplectic residual", "zero matrix PASS")
record("SEAT 5 R to fourth power", "identity PASS")
record("SEAT 5 four-dimensional lift symplectic residual", "zero matrix PASS")

arm = {(1, 0), (2, 0), (3, 0), (3, 1)}
def rotate_point(point):
    x, y = point
    return (-y, x)
def reflect_point(point):
    x, y = point
    return (-x, y)
arms = []
current = set(arm)
for _ in range(4):
    arms.append(set(current))
    current = {rotate_point(point) for point in current}
pinwheel = set().union(*arms)
assert all(len(piece) == 4 for piece in arms)
assert len(pinwheel) == 16
mirror_pinwheel = {reflect_point(point) for point in pinwheel}
rotated_pinwheels = []
current = set(pinwheel)
for _ in range(4):
    rotated_pinwheels.append(set(current))
    current = {rotate_point(point) for point in current}
assert all(candidate != mirror_pinwheel for candidate in rotated_pinwheels)
F_REFLECT = ((-1, 0), (0, 1))
assert det2(F_REFLECT) == -1
reflected_form = matmul(matmul(transpose(F_REFLECT), OMEGA2), F_REFLECT)
assert reflected_form == tuple(tuple(-OMEGA2[i][j] for j in range(2)) for i in range(2))
record("SEAT 9 four rotated L arms", "16 distinct lattice cells")
record("SEAT 9 mirror pinwheel reached by R powers", "0:4")
record("SEAT 9 reflection determinant and form", "det minus 1:1; form maps to minus Omega")


# Seat 6: Fibonacci one-step and two-step seats.
A = ((1, 1), (1, 0))
A2 = matmul(A, A)
A2_INV = ((1, -1), (-1, 2))
assert det2(A) == -1
assert matmul(matmul(transpose(A), OMEGA2), A) == tuple(tuple(-OMEGA2[i][j] for j in range(2)) for i in range(2))
assert A2 == ((2, 1), (1, 1)) and det2(A2) == 1
assert symplectic_residual(A2, OMEGA2) == ((0, 0), (0, 0))
assert matmul(A2_INV, A2) == IDENT2
state = (3, 2)
state1 = matvec(A, state)
state2 = matvec(A, state1)
assert state1 == (5, 3) and state2 == (8, 5)
assert matvec(A2_INV, state2) == state
record("SEAT 6 one-step determinant and form", "det minus 1:1; form maps to minus Omega")
record("SEAT 6 two-step path", "(3, 2) to (5, 3) to (8, 5) to inverse (3, 2)")


# Seat 7: Fresnel coefficient identity, with m staged as an integer test count.
fresnel_cases = 0
for m in range(0, 10001):
    # Coefficients are staged in the ordered basis (lambda f, lambda squared).
    left = (4 * (m + 1), (m + 1) * (m + 1)) 
    right_start = (4 * m, m * m)
    difference = (left[0] - right_start[0], left[1] - right_start[1])
    assert difference == (4, 2 * m + 1)
    fresnel_cases += 1
record("SEAT 7 squared-radius difference cases", f"{fresnel_cases}:{fresnel_cases} PASS")
record("SEAT 7 difference", "4 lambda f plus (2m plus 1) lambda squared")


# Seat 8: cubic shells.
shell_values = tuple((n + 1) ** 3 - n ** 3 for n in range(4))
assert shell_values == (1, 7, 19, 37)
cubic_cases = 0
for n in range(0, 10001):
    assert (n + 1) ** 3 - n ** 3 == 3 * n * n + 3 * n + 1
    cubic_cases += 1
record("SEAT 8 first cubic shell counts", str(shell_values))
record("SEAT 8 cubic shell identity cases", f"{cubic_cases}:{cubic_cases} PASS")

record("OVERALL", "PASS")
print("\n".join(lines))
