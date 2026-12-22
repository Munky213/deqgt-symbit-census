"""Integer lattice Symbit: exact Bareiss, admission, inverse, symplectic gate."""
from __future__ import annotations
from dataclasses import dataclass
from functools import cached_property
from math import gcd
from .errors import Refusal

Matrix = tuple[tuple[int, ...], ...]
State = tuple[int, ...]


def _int(value: int) -> int:
    if type(value) is not int:
        raise Refusal('ERR_TYPE', 'matrix/state elements must be integers, not bool/float')
    return value


def matrix(value) -> Matrix:
    try:
        a = tuple(tuple(_int(c) for c in row) for row in value)
    except (TypeError, ValueError) as e:
        raise Refusal('ERR_MATRIX', 'invalid matrix') from e
    if not a or any(len(row) != len(a) for row in a):
        raise Refusal('ERR_MATRIX', 'nonempty square integer matrix required')
    if len(a) > 8:
        raise Refusal('ERR_SIZE', 'prototype matrix admission is bounded to dimension 8')
    return a


def bareiss_det(value) -> int:
    a = [list(row) for row in matrix(value)]
    n = len(a)
    if n == 1:
        return a[0][0]
    previous = 1
    sign = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            swap = next((j for j in range(k + 1, n) if a[j][k] != 0), None)
            if swap is None:
                return 0
            a[k], a[swap] = a[swap], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = pivot * a[i][j] - a[i][k] * a[k][j]
                q, rem = divmod(numerator, previous)
                if rem:
                    raise Refusal('ERR_EXACT_DIV', 'Bareiss pivot did not divide numerator exactly')
                a[i][j] = q
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def transpose(a: Matrix) -> Matrix:
    return tuple(tuple(row[i] for row in a) for i in range(len(a[0])))


def multiply(a: Matrix, b: Matrix) -> Matrix:
    if len(a[0]) != len(b):
        raise Refusal('ERR_MATRIX', 'incompatible matrix shape')
    bt = transpose(b)
    return tuple(tuple(sum(x * y for x, y in zip(row, col)) for col in bt) for row in a)


def mat_vec(a: Matrix, z: State) -> State:
    if len(a) != len(z):
        raise Refusal('ERR_MATRIX', 'state shape mismatch')
    return tuple(sum(x*y for x, y in zip(row, z)) for row in a)


def canonical_omega(n: int) -> Matrix:
    if n < 2 or n % 2:
        raise Refusal('ERR_SYMPLECTIC', 'even-dimensional (q..., p...) phase state required')
    k = n // 2
    return tuple(tuple((1 if i < k and j == i + k else
                        -1 if i >= k and j == i - k else 0) for j in range(n)) for i in range(n))


def symplectic(a: Matrix) -> bool:
    omega = canonical_omega(len(a))
    return multiply(multiply(transpose(a), omega), a) == omega


def _minor(a: Matrix, i: int, j: int) -> Matrix:
    return tuple(tuple(c for k, c in enumerate(row) if k != j)
                 for r, row in enumerate(a) if r != i)


def unimodular_inverse(a: Matrix, determinant: int | None = None) -> Matrix:
    a = matrix(a)
    det = bareiss_det(a) if determinant is None else determinant
    if det not in (1, -1):
        raise Refusal('ERR_DET', f'non-unimodular integer map, determinant={det}:1')
    if len(a) == 1:
        return ((det,),)
    cofactors = tuple(tuple(((-1) ** (i+j)) * bareiss_det(_minor(a, i, j)) for j in range(len(a)))
                      for i in range(len(a)))
    inverse = tuple(tuple(x * det for x in row) for row in transpose(cofactors))
    if multiply(a, inverse) != identity(len(a)) or multiply(inverse, a) != identity(len(a)):
        raise Refusal('ERR_INVERSE', 'matrix inverse failed both directions')
    return inverse


def identity(n: int) -> Matrix:
    return tuple(tuple(1 if i == j else 0 for j in range(n)) for i in range(n))


def minor_step_scale(a: Matrix) -> int:
    """The common scale of every proper minor of A.

    For a unimodular lattice map this is normally 1:1.  The result gives
    an exact step scale for folding workloads and avoids any rational or
    floating-point growth in a repeated computation.
    """
    a = matrix(a)
    n = len(a)
    scale = 0
    for size in range(1, n):
        for rows in _index_combinations(n, size):
            for cols in _index_combinations(n, size):
                minor = tuple(tuple(a[i][j] for j in cols) for i in rows)
                value = bareiss_det(minor)
                scale = gcd(scale, abs(value))
                if scale == 1:
                    return 1
    return 1 if scale == 0 else scale


def _index_combinations(n: int, size: int):
    """Small, exact itertools-free combination generator."""
    from itertools import combinations
    return combinations(range(n), size)


def matrix_mirror_fold(a: Matrix) -> tuple[Matrix, Matrix]:
    """Return (A, A^-1) from one exact admission.

    This is an integer mirror pair and does not allocate a rational history.
    """
    a = matrix(a)
    det = bareiss_det(a)
    if det not in (1, -1):
        raise Refusal('ERR_DET', f'mirror fold requires determinant +/-1:1; got {det}:1')
    inverse = unimodular_inverse(a, det)
    if multiply(a, inverse) != identity(len(a)):
        raise Refusal('ERR_INVERSE', 'mirror fold failed')
    return a, inverse


def census_verify(symbit: 'Symbit', state: State) -> dict:
    """The census seat: strict mode is required, never optional.

    A census claim (a counted population of maps carrying the symplectic
    invariant) may only be booked from a Symbit admitted with
    require_symplectic=True. Any other admission is refused here, so a
    default-path verify() can never be spent as a census result
    (correction of 2026-12-21, preflight check 3).
    """
    if not symbit.require_symplectic:
        raise Refusal('ERR_SYMPLECTIC',
                      'census verification requires strict admission '
                      '(require_symplectic=True)')
    return symbit.verify(state)


def _serialized(z) -> list[str]:
    return [str(n) for n in z]


@dataclass(frozen=True)
class Symbit:
    A: Matrix
    b: State
    require_symplectic: bool = False
    named_mirror: bool = False

    def __post_init__(self):
        a = matrix(self.A)
        b = tuple(_int(x) for x in self.b)
        if len(b) != len(a):
            raise Refusal('ERR_MATRIX', 'translation vector length mismatch')
        det = bareiss_det(a)
        if det != 1 and not (det == -1 and self.named_mirror):
            raise Refusal('ERR_DET', f'expected +1:1 or explicitly named mirror; got {det}:1')
        if self.require_symplectic and not symplectic(a):
            raise Refusal('ERR_SYMPLECTIC', 'A^T Omega A != Omega')
        unimodular_inverse(a, det)
        object.__setattr__(self, 'A', a)
        object.__setattr__(self, 'b', b)

    @property
    def determinant(self) -> int:
        return bareiss_det(self.A)

    @cached_property
    def inverse_matrix(self) -> Matrix:
        """Bounded-cost inverse matrix for repeated exact trips."""
        return unimodular_inverse(self.A, self.determinant)

    def forward(self, state: State) -> State:
        state = tuple(_int(n) for n in state)
        return tuple(x + y for x, y in zip(mat_vec(self.A, state), self.b))

    def inverse(self, transformed: State) -> State:
        transformed = tuple(_int(n) for n in transformed)
        if len(transformed) != len(self.b):
            raise Refusal('ERR_MATRIX',
                          'state length %d:1 does not match the map dimension '
                          '%d:1; no coordinate is dropped silently'
                          % (len(transformed), len(self.b)))
        delta = tuple(x - y for x, y in zip(transformed, self.b))
        return mat_vec(self.inverse_matrix, delta)

    def mirror_trip(self, state: State) -> tuple[State, State]:
        """Apply one forward/inverse mirror pair.

        The returned residual is the exact zero vector.  No intermediate
        matrix or rational state is retained.
        """
        state = tuple(_int(n) for n in state)
        transformed = self.forward(state)
        recovered = self.inverse(transformed)
        residual = tuple(a - b for a, b in zip(recovered, state))
        if any(residual):
            raise Refusal('ERR_INVERSE', 'mirror trip residual nonzero')
        return recovered, residual

    def fold_trips(self, state: State, trips: int) -> dict:
        """Run repeated mirror trips with a fixed number of exact operations.

        Every trip is exact and immediately closes forward/inverse.  The
        implementation retains only the current state and one cached
        inverse matrix; it does not grow a history matrix. Cost per trip
        is nonzero and depends on matrix/state width.
        """
        if not self.require_symplectic:
            raise Refusal('ERR_SYMPLECTIC',
                          'folded conservation trips require symplectic admission')
        if type(trips) is not int or trips < 0:
            raise Refusal('ERR_TYPE', 'trip count must be a nonnegative integer')
        state = tuple(_int(n) for n in state)
        for _ in range(trips):
            state, residual = self.mirror_trip(state)
            if any(residual):
                raise Refusal('ERR_INVERSE', 'folded trip residual nonzero')
        return {
            'trips': str(trips),
            'recovered': _serialized(state),
            'residual': ['0:1' for _ in state],
            'minor_step_scale': str(minor_step_scale(self.A)),
            'inverse_matrix_cached': True,
            'symplectic_pass': symplectic(self.A),
            'invariant': 'PASS',
        }

    def verify(self, state: State) -> dict:
        state = tuple(_int(n) for n in state)
        if len(state) != len(self.A):
            raise Refusal('ERR_MATRIX', 'state dimensionality mismatch')
        transformed = self.forward(state)
        recovered = self.inverse(transformed)
        residual = tuple(a - b for a, b in zip(recovered, state))
        if any(residual):
            raise Refusal('ERR_INVERSE', 'round-trip recovery nonzero')
        if self.require_symplectic:
            # Admission already enforced the form; the report carries the
            # computed result, and the invariant covers both seats.
            form = symplectic(self.A)
            invariant = 'PASS'
            scope = 'round trip and symplectic form, both tested'
        else:
            # The form seat is NOT claimed on this path. The report says so
            # on its face: a determinant-1:1 map whose form fails must never
            # ride out of verify() as an unqualified invariant PASS
            # (correction of 2026-12-21, preflight check 3).
            form = None
            invariant = 'PASS — ROUND TRIP ONLY'
            scope = ('round trip tested; symplectic form NOT tested on this '
                     'path — census claims require census_verify() or '
                     'require_symplectic=True admission')
        return {
            'input': _serialized(state),
            'matrix': [_serialized(row) for row in self.A],
            'bias': _serialized(self.b),
            'determinant': f'{self.determinant}:1',
            'symplectic_required': self.require_symplectic,
            'symplectic_pass': form,
            'invariant_scope': scope,
            'mirror_named': self.named_mirror,
            'transformed': _serialized(transformed),
            'inverse_matrix': [_serialized(row) for row in unimodular_inverse(self.A, self.determinant)],
            'recovered': _serialized(recovered),
            'residual': [f'{x}:1' for x in residual],
            'invariant': invariant,
        }
