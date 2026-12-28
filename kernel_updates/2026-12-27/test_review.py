"""Deterministic inverse and transport controls, including optimized mode."""
import unittest
from deqgt_symbit.equation_kernel import EquationState, EquationWitness, complete_square, undo
from deqgt_symbit.errors import Refusal
from deqgt_symbit.geometric_kernel import (
    Algebra, GeometricState, SealedTransfer, legendre_forward, legendre_inverse,
    rotor_forward, rotor_inverse, recover_sealed, seal_transfer,
)

A = Algebra((1, 1, 1))
R = (3, 0, 0, 4, 0, 0, 0, 0)


def state(n, d=1, scale=1):
    return GeometricState(A.metric, A.vector((n, 0, 0)), d, scale, 'XYZ', 'mm')


class Review(unittest.TestCase):
    def test_witness(self):
        for a in range(1, 17):
            for root in range(1, 17):
                for d in (1, 1000, 10000):
                    b = root * (root + 2*a)
                    s = EquationState((0, 2*a*d, d), (b*d, 0, 0), d, 7)
                    t, w, x = complete_square(s)
                    self.assertEqual((undo(t, w), x, t.residual()), (s, root, s.residual()))
                    bad = EquationWitness('completion', (a*a*d + 1, 0, 0))
                    self.assertRaises(Refusal, undo, t, bad)

    def test_legendre_limit(self):
        self.assertRaises(Refusal, legendre_forward, ((2,),), (1 << 4095,))
        v = (1 << 4094,)
        self.assertEqual(legendre_inverse(*legendre_forward(((2,),), v)), v)

    def test_rotor_limit(self):
        self.assertRaises(Refusal, rotor_forward, state(1 << 4089), R, 5)
        s = state(1 << 4086)
        self.assertEqual(rotor_inverse(*rotor_forward(s, R, 5)), s)

    def test_packets(self):
        packets = set()
        for s in (state(125, 1000, 3), state(1250, 10000, 4)):
            packet = seal_transfer(s, *rotor_forward(s, R, 5)).as_bytes()
            packets.add(packet)
            def recover(b):
                return recover_sealed(SealedTransfer.from_bytes(b))
            self.assertEqual(recover(packet), s)
            for i in range(len(packet)):
                self.assertRaises(Refusal, recover, packet[:i])
                for bit in range(8):
                    bad = bytearray(packet)
                    bad[i] ^= 1 << bit
                    self.assertRaises(Refusal, recover, bytes(bad))
        self.assertEqual(len(packets), 2)
