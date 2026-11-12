"""Observed integer pattern diagnostics, NOT symplectic or physical proof.

Digital-root cycles depend on positional base ten; keep them on their own
proof plane, separate from Jacobian/symplectic conservation.
"""
from .errors import Refusal


def digital_root(n: int) -> int:
    if type(n) is not int or n < 1:
        raise Refusal('ERR_PATTERN', 'positive integer input required')
    return 1 + (n - 1) % 9


def lead_multiples(lead: int, count: int = 9) -> dict:
    if type(lead) is not int or not (1 <= lead <= 9):
        raise Refusal('ERR_PATTERN', 'lead must be one of 1 through 9')
    if type(count) is not int or not (1 <= count <= 360):
        raise Refusal('ERR_PATTERN', 'count must be between 1 and 360')
    products = [lead * i for i in range(1, count + 1)]
    return {
        'lead': str(lead), 'count': str(count),
        'multiples': [str(i) for i in products],
        'digital_roots': [str(digital_root(i)) for i in products],
        'basis': 'base-10 digit-root congruence; not evidence of a physical conservation law',
    }


def fibonacci_and_doubling(count: int = 12) -> dict:
    if type(count) is not int or not 1 <= count <= 360:
        raise Refusal('ERR_PATTERN', 'count must be between 1 and 360')
    a, b = 1, 1
    fib = []
    two = 1
    doubling = []
    for _ in range(count):
        fib.append(str(a))
        doubling.append(str(two))
        a, b = b, a + b
        two *= 2
    return {'indices': [str(i) for i in range(1, count + 1)],
            'fibonacci': fib, 'doubling': doubling,
            'paired_ratios': [f'{f}:{d}' for f, d in zip(fib, doubling)],
            'basis': 'integer recurrence only; no universal physical growth conclusion'}
