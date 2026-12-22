#!/usr/bin/env python3
"""Fresh public determinant checks; never a substitute for the historical fixture."""
from fractions import Fraction
from random import Random

from fixed_python_reference import bareiss_determinant
from modular_bareiss import det_modular


def rational_det(matrix):
    """Independent oracle: exact rational elimination and pivot product."""
    rows = [list(map(Fraction, row)) for row in matrix]
    ans = Fraction(1)
    for col in range(len(rows)):
        pivot_row = next((i for i in range(col, len(rows)) if rows[i][col]), None)
        if pivot_row is None:
            return Fraction(0)
        if pivot_row != col:
            rows[col], rows[pivot_row] = rows[pivot_row], rows[col]
            ans = -ans
        pivot = rows[col][col]
        ans *= pivot
        for i in range(col + 1, len(rows)):
            ratio = rows[i][col] / pivot
            rows[i][col] = Fraction(0)
            for j in range(col + 1, len(rows)):
                rows[i][j] -= ratio * rows[col][j]
    return ans


def observed(matrix):
    modular = det_modular([row[:] for row in matrix])[0]
    monolithic = bareiss_determinant([row[:] for row in matrix])
    return modular, monolithic, rational_det(matrix)


def agrees(readings, expected):
    return all(value == expected for value in readings)


def run_census():
    rng = Random(20261221)
    dimensions = (2, 3, 4, 5, 6, 8, 10)
    verdicts = []
    controls_pass = 0
    for family in ("dense", "singular", "row swap"):
        good = 0
        first_failure = None
        for index in range(1, 310):
            n = dimensions[(index - 1) % len(dimensions)]
            if family == "row swap":
                matrix = [[rng.randint(-255, 255) if j > i else 0
                           for j in range(n)] for i in range(n)]
                expected = -1
                for i in range(n):
                    matrix[i][i] = rng.choice((-255, -17, -1, 1, 17, 255))
                    expected *= matrix[i][i]
                a, b = rng.sample(range(n), 2)
                matrix[a], matrix[b] = matrix[b], matrix[a]
            else:
                matrix = [[rng.randint(-255, 255) for _ in range(n)] for _ in range(n)]
                if family == "singular":
                    source, destination = rng.sample(range(n), 2)
                    matrix[destination] = matrix[source][:]
                    expected = 0
                else:
                    expected = rational_det(matrix)
            reads = observed(matrix)
            ok = agrees(reads, expected)
            good += ok
            controls_pass += ok and not agrees(reads, expected + 1)
            if not ok and first_failure is None:
                first_failure = (index, matrix, str(expected), tuple(map(str, reads)))
        verdicts.append((family, good, 309, first_failure))
    verdicts.append(("wrong determinant rejected", controls_pass, 927, None))
    return verdicts


if __name__ == "__main__":
    results = run_census()
    for family, good, total, failure in results:
        print(f"{family}: {good}:{total}")
        if failure is not None:
            print(f"first failure: {failure!r}")
    raise SystemExit(any(good != total for _, good, total, _ in results))
