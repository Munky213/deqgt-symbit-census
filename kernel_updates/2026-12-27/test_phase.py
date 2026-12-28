"""Ideal quarter-turn selector and half-turn follower, indexed from one.

Kinematics inspired by US613809A, spindles g and h. Orientation and initial
phase are conventions. This tests a representation, without vehicle dynamics.
"""
import unittest
from itertools import product
from deqgt_symbit.symbit import Symbit


class Phase(unittest.TestCase):
    def test_observability(self):
        advance = Symbit(((0, -1), (1, 0)), (0, 0), require_symplectic=True)
        points = ((1, 0), (0, 1), (-1, 0), (0, -1))
        endpoints = set()
        counts = set()
        recovered = 0
        for history in product((False, True), repeat=12):
            p = points[0]
            path = [p]
            for tick in history:
                if tick:
                    p = advance.forward(p)
                path.append(p)
            endpoints.add((p, points[(2 * sum(history)) % 4]))
            counts.add(sum(history))
            self.assertEqual(p, points[sum(history) % 4])
            decoded = tuple(x != y for x, y in zip(path, path[1:]))
            self.assertEqual(decoded, history)
            for tick, expected in zip(reversed(decoded), reversed(path[:-1])):
                if tick:
                    p = advance.inverse(p)
                self.assertEqual(p, expected)
            recovered += 1
        self.assertEqual((recovered, len(endpoints), len(counts)), (4096, 4, 13))
        self.assertEqual(len({h for g, h in endpoints}), 2)
