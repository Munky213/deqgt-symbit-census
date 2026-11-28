"""Exact integer phase-space shears, mode permutations, and modular LUTs."""
from __future__ import annotations
from dataclasses import dataclass
from itertools import product

from .errors import Refusal
from .symbit import Matrix, State, Symbit, identity, matrix, multiply

_MAX_LOOKUP_STATES = 65536


def origami_shear(weights) -> Symbit:
    """Canonical integer shear q' = q + Bp, p' = p for symmetric B."""
    b = matrix(weights)
    if b != tuple(tuple(row) for row in zip(*b)):
        raise Refusal('ERR_SYMPLECTIC', 'origami shear weight matrix must be symmetric')
    n = len(b)
    eye = identity(n)
    zeros = tuple((0,) * n for _ in range(n))
    top = tuple(eye[i] + b[i] for i in range(n))
    bottom = tuple(zeros[i] + eye[i] for i in range(n))
    a = top + bottom
    return Symbit(a, (0,) * (2 * n), require_symplectic=True)


def rubik_permutation(permutation) -> Symbit:
    """Lift a mode permutation P to canonical phase space as diag(P, P)."""
    try:
        p = tuple(permutation)
    except TypeError as error:
        raise Refusal('ERR_MATRIX', 'mode permutation must be iterable') from error
    n = len(p)
    if n < 1 or any(type(i) is not int for i in p) or sorted(p) != list(range(n)):
        raise Refusal('ERR_MATRIX', 'mode permutation must contain each integer seat once')
    perm = tuple(tuple(1 if j == p[i] else 0 for j in range(n))
                 for i in range(n))
    a = tuple(
        tuple(perm[i][j] if i < n and j < n else
              perm[i - n][j - n] if i >= n and j >= n else 0
              for j in range(2 * n))
        for i in range(2 * n)
    )
    return Symbit(a, (0,) * (2 * n), require_symplectic=True)


def compose_symplectic(*maps: Symbit) -> Symbit:
    """Compose maps in application order, retaining the exact affine map."""
    if not maps:
        raise Refusal('ERR_SYMPLECTIC', 'at least one admitted map is required')
    if any(not isinstance(item, Symbit) for item in maps):
        raise Refusal('ERR_SYMPLECTIC', 'composition accepts Symbit maps only')
    dimension = len(maps[0].A)
    if any(not item.require_symplectic or item.determinant != 1
           or len(item.A) != dimension for item in maps):
        raise Refusal('ERR_SYMPLECTIC',
                      'composition requires same-size det=1 symplectic maps')
    a: Matrix = identity(dimension)
    b: State = (0,) * dimension
    for item in maps:
        b = tuple(x + y for x, y in zip(
            (sum(v * c for v, c in zip(row, b)) for row in item.A), item.b))
        a = multiply(item.A, a)
    return Symbit(a, b, require_symplectic=True)


def _state_index(state, modulus: int, dimension: int) -> int:
    try:
        state = tuple(state)
    except TypeError as error:
        raise Refusal('ERR_TYPE', 'lookup state must be iterable') from error
    if len(state) != dimension:
        raise Refusal('ERR_MATRIX', 'lookup state dimensionality mismatch')
    index = 0
    for coordinate in state:
        if type(coordinate) is not int:
            raise Refusal('ERR_TYPE', 'lookup coordinates must be integers')
        if coordinate < 0 or coordinate >= modulus:
            raise Refusal('ERR_MODULAR_STATE', 'coordinate outside modular width')
        index = index * modulus + coordinate
    return index


@dataclass(frozen=True)
class ModularLookupTable:
    width: int
    dimension: int
    outputs: tuple[State, ...]
    inverse_outputs: tuple[State, ...]

    @property
    def modulus(self) -> int:
        return 1 << self.width

    @property
    def entries(self) -> int:
        return len(self.outputs)

    def apply(self, state: State) -> State:
        return self.outputs[_state_index(state, self.modulus, self.dimension)]

    def inverse(self, state: State) -> State:
        return self.inverse_outputs[
            _state_index(state, self.modulus, self.dimension)]


def build_modular_lookup(symbit: Symbit, width: int) -> ModularLookupTable:
    """Exhaustively tabulate a finite symplectic map and its exact inverse."""
    if type(width) is not int or width < 1:
        raise Refusal('ERR_SIZE', 'lookup width must be a positive integer')
    if not isinstance(symbit, Symbit):
        raise Refusal('ERR_SYMPLECTIC', 'lookup requires a Symbit map')
    if not symbit.require_symplectic or symbit.determinant != 1:
        raise Refusal('ERR_SYMPLECTIC', 'lookup map must be det=1 symplectic')
    dimension = len(symbit.A)
    modulus = 1 << width
    count = modulus ** dimension
    if count > _MAX_LOOKUP_STATES:
        raise Refusal('ERR_SIZE', 'lookup exceeds the 65536-state exhaustive limit')

    outputs: list[State | None] = [None] * count
    inverse_outputs: list[State | None] = [None] * count
    for state in product(range(modulus), repeat=dimension):
        index = _state_index(state, modulus, dimension)
        transformed = tuple(value % modulus
                            for value in symbit.forward(state))
        output_index = _state_index(transformed, modulus, dimension)
        if inverse_outputs[output_index] is not None:
            raise Refusal('ERR_INVERSE', 'modular map is not one-to-one')
        outputs[index] = transformed
        inverse_outputs[output_index] = state
    if any(value is None for value in outputs + inverse_outputs):
        raise Refusal('ERR_INVERSE', 'modular lookup is not a complete permutation')
    return ModularLookupTable(
        width, dimension,
        tuple(value for value in outputs if value is not None),
        tuple(value for value in inverse_outputs if value is not None),
    )
