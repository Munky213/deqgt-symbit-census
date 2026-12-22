"""No external state; exact arithmetic tests and intentional-refusal probes."""
import json
import math
import os
import random
import struct
import tempfile
import unittest
from itertools import product
from pathlib import Path

from deqgt_symbit import (
    ExactRatio, Power10, Measurement, encode_scaled, encode_modular_ratio,
    FloatModularKernel, mediant, Refusal,
    GuardedInteger, OverflowGuard, MachineEpsilonLedger,
    parse_transfer_json,
    build_modular_lookup, compose_symplectic, origami_shear, rubik_permutation,
    Symbit, bareiss_det, unimodular_inverse, symplectic, census_verify,
    capture_binary64, capture_text, export_binary64, AuditLedger,
    MacroWrapper, compatibility_observer, minor_step_scale, matrix_mirror_fold,
)
from deqgt_symbit.symbit import multiply, identity


class ExactTests(unittest.TestCase):
    def test_parses(self):
        cases = {'1:10': (1, 10), '0.1': (1, 10), '2.00': (200, 100),
                 '-.125': (-125, 1000), '+12.': (12, 1), '1e3': (1000, 1),
                 '5e-3': (5, 1000), '355:113': (355, 113),
                 '2:2': (2, 2), '0': (0, 1)}
        for text, expected in cases.items():
            with self.subTest(text=text):
                val = ExactRatio.parse(text)
                self.assertEqual((val.numerator, val.denominator), expected)

    def test_modular_ratio_retains_wrap_and_fractional_remainder(self):
        for value in (ExactRatio(1000, 3), ExactRatio(-1000, 3),
                      ExactRatio(1, 3)):
            encoded = encode_modular_ratio(value, width=4, scale=10)
            self.assertGreaterEqual(encoded.word, 0)
            self.assertLess(encoded.word, 16)
            self.assertEqual(encoded.recovered(), value)
            self.assertEqual(encoded.original, value)

    def test_ratio_equality_cross(self):
        self.assertEqual(ExactRatio(1, 1), ExactRatio(2, 2))
        self.assertEqual(ExactRatio(710, 226), ExactRatio(355, 113))
        self.assertNotEqual(ExactRatio(1, 2), ExactRatio(1, 3))
        self.assertEqual(ExactRatio(1, 3).cross_difference(ExactRatio(1, 2)), -1)

    def test_arithmetic(self):
        self.assertEqual(ExactRatio(1, 3) + ExactRatio(1, 2), ExactRatio(5, 6))
        self.assertEqual(ExactRatio(1, 3) * ExactRatio(3, 4), ExactRatio(1, 4))
        self.assertEqual(ExactRatio(3, 4) - ExactRatio(1, 4), ExactRatio(1, 2))
        self.assertEqual(ExactRatio(3, 4) / ExactRatio(1, 2), ExactRatio(3, 2))
        self.assertEqual(ExactRatio(1, -2), ExactRatio(-1, 2))

    def test_mediant_dress_must_remain(self):
        a = mediant(ExactRatio(1, 2), ExactRatio(1, 1))
        b = mediant(ExactRatio(1, 2), ExactRatio(2, 2))
        self.assertEqual(a['child'], {'n': '2', 'd': '3'})
        self.assertEqual(b['child'], {'n': '3', 'd': '4'})
        self.assertTrue(a['strictly_between'])
        self.assertTrue(b['strictly_between'])
        self.assertTrue(a['farey_neighbors'])
        self.assertFalse(b['farey_neighbors'])

    def test_farey_parent_preservation(self):
        x = mediant(ExactRatio(1, 3), ExactRatio(1, 2))
        self.assertEqual(x['child'], {'n': '2', 'd': '5'})
        self.assertEqual(x['left_cross'], '-1')
        self.assertEqual(x['right_cross'], '-1')

    def test_farey_tree_order(self):
        rng = random.Random(36)
        for _ in range(200):
            a, b, c, d = [rng.randrange(1, 500) for __ in range(4)]
            lhs, rhs = ExactRatio(a, b), ExactRatio(c, d)
            if rhs < lhs:
                lhs, rhs = rhs, lhs
            if lhs != rhs:
                self.assertTrue(mediant(lhs, rhs)['strictly_between'])

    def test_den_zero_and_wrong_order(self):
        with self.assertRaises(Refusal) as cm:
            ExactRatio(1, 0)
        self.assertEqual(cm.exception.code, 'ERR_DEN_ZERO')
        with self.assertRaises(Refusal) as cm:
            mediant(ExactRatio(2), ExactRatio(1))
        self.assertEqual(cm.exception.code, 'ERR_ORDER')

    def test_refusal_inputs(self):
        for t in ('nan', 'Infinity', '1,000', '1:2:3', '1e50000', '1.2.3', ''):
            with self.subTest(text=t), self.assertRaises(Refusal):
                ExactRatio.parse(t)

    def test_power10_no_scale_loss(self):
        for n in (1000, -12000, 1440000, 9876543210, 0):
            self.assertEqual(Power10.from_integer(n).restore(), n)
        self.assertEqual(Power10.from_integer(1440000).as_dict(),
                         {'coefficient': '144', 'power10': '4'})

    def test_scaled_remainder(self):
        a = ExactRatio(1, 3)
        with self.assertRaises(Refusal) as cm:
            encode_scaled(a, 10)
        self.assertEqual(cm.exception.code, 'ERR_LATTICE_RESIDUAL')
        coded = encode_scaled(a, 10, allow_residual=True)
        self.assertEqual(coded.cell, 3)
        self.assertEqual(coded.recovered(), a)
        self.assertEqual(coded.residual, ExactRatio(1, 30))
        self.assertEqual(encode_scaled(ExactRatio(355, 113), 113).residual, ExactRatio(0))

    def test_negative_scaled_remainder(self):
        coded = encode_scaled(ExactRatio(-1, 3), 10, allow_residual=True)
        self.assertEqual(coded.cell, -4)
        self.assertEqual(coded.recovered(), ExactRatio(-1, 3))

    def test_unit_mismatch(self):
        a = Measurement(ExactRatio(1), 'm')
        b = Measurement(ExactRatio(1), 's')
        with self.assertRaises(Refusal) as cm:
            _ = a + b
        self.assertEqual(cm.exception.code, 'ERR_UNIT_MIX')
        self.assertEqual((a + a).value, ExactRatio(2))

    def test_boolean_not_integer_payload(self):
        with self.assertRaises(Refusal):
            ExactRatio(True, 1)

    def test_value_equality_is_not_pair_identity(self):
        # Correction of 2026-12-21, preflight check 2: the free pair
        # preserves the VALUE through a thousand add/subtract cycles
        # and does NOT preserve the pair — the returned pair is
        # d^2000:d^2000. Both faces are asserted so neither can be
        # spent as the other.
        for d in (3, 7, 10):
            x = ExactRatio(1, 1)
            step = ExactRatio(1, d)
            for _ in range(1000):
                x = x + step
            for _ in range(1000):
                x = x - step
            self.assertEqual(x, ExactRatio(1, 1))  # value equality
            self.assertEqual((x.numerator, x.denominator),
                             (d ** 2000, d ** 2000))  # the grown pair
            self.assertNotEqual((x.numerator, x.denominator), (1, 1))

    def test_fixed_scale_pair_identity(self):
        # The fixed-scale seat supports pair identity: the cell at a
        # declared scale steps by whole cells and returns to the
        # identical (cell, scale) pair.
        for d in (3, 7, 10):
            coded = encode_scaled(ExactRatio(1, 1), d)
            self.assertEqual((coded.cell, coded.scale), (d, d))
            cell = coded.cell
            for _ in range(1000):
                cell += 1  # each whole cell at scale d is exactly 1:d
            self.assertEqual(cell, d + 1000)
            for _ in range(1000):
                cell -= 1
            self.assertEqual((cell, coded.scale), (d, d))


class MatrixTests(unittest.TestCase):
    def test_det_basics(self):
        self.assertEqual(bareiss_det(((1, 1), (0, 1))), 1)
        self.assertEqual(bareiss_det(((0, 1), (1, 0))), -1)
        self.assertEqual(bareiss_det(((1, 2), (2, 4))), 0)
        self.assertEqual(bareiss_det(((5,),)), 5)
        self.assertEqual(bareiss_det(((0, 1, 0), (1, 0, 0), (0, 0, 1))), -1)

    def test_matrix_inverse(self):
        a = ((1, 2), (3, 7))
        inverse = unimodular_inverse(a)
        self.assertEqual(multiply(a, inverse), identity(2))
        self.assertEqual(multiply(inverse, a), identity(2))

    def test_sybit_round_trip(self):
        s = Symbit(((1, 1), (0, 1)), (2, -2), require_symplectic=True)
        report = s.verify((113, 226))
        self.assertEqual(report['transformed'], ['341', '224'])
        self.assertEqual(report['recovered'], ['113', '226'])
        self.assertEqual(report['residual'], ['0:1', '0:1'])
        self.assertEqual(report['determinant'], '1:1')
        self.assertTrue(report['symplectic_pass'])

    def test_4d_trap_refuses_symplectic(self):
        trap = ((1, 1, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
        self.assertEqual(bareiss_det(trap), 1)
        self.assertFalse(symplectic(trap))
        with self.assertRaises(Refusal) as cm:
            Symbit(trap, (0, 0, 0, 0), require_symplectic=True)
        self.assertEqual(cm.exception.code, 'ERR_SYMPLECTIC')

    def test_default_verify_scopes_its_invariant(self):
        # Correction of 2026-12-21, preflight check 3: on the default
        # path the same trap's verify() once returned an unqualified
        # invariant PASS with the form test unset. The report must now
        # scope itself on its face.
        trap = ((1, 1, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
        report = Symbit(trap, (0, 0, 0, 0)).verify((1, 2, 3, 4))
        self.assertEqual(report['invariant'], 'PASS — ROUND TRIP ONLY')
        self.assertIsNone(report['symplectic_pass'])
        self.assertIn('NOT tested', report['invariant_scope'])
        strict = Symbit(((1, 0, 1, 0), (0, 1, 0, 1), (0, 0, 1, 0),
                         (0, 0, 0, 1)), (0, 0, 0, 0),
                        require_symplectic=True).verify((1, 2, 3, 4))
        self.assertEqual(strict['invariant'], 'PASS')
        self.assertTrue(strict['symplectic_pass'])

    def test_census_verify_requires_strict_admission(self):
        trap = ((1, 1, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
        with self.assertRaises(Refusal) as cm:
            census_verify(Symbit(trap, (0, 0, 0, 0)), (1, 2, 3, 4))
        self.assertEqual(cm.exception.code, 'ERR_SYMPLECTIC')
        good = Symbit(((1, 0, 1, 0), (0, 1, 0, 1), (0, 0, 1, 0),
                       (0, 0, 0, 1)), (0, 0, 0, 0), require_symplectic=True)
        self.assertEqual(census_verify(good, (1, 2, 3, 4))['invariant'],
                         'PASS')

    def test_inverse_rejects_unequal_lengths(self):
        # Correction of 2026-12-21, preflight check 4: the bias
        # subtraction zipped before checking dimension, so a longer
        # state lost its extra coordinate silently.
        s = Symbit(((1, 1), (0, 1)), (0, 0))
        self.assertEqual(s.forward((113, 226)), (339, 226))
        with self.assertRaises(Refusal) as cm:
            s.inverse((339, 226, 17))  # longer: the 17 has no seat
        self.assertEqual(cm.exception.code, 'ERR_MATRIX')
        with self.assertRaises(Refusal) as cm:
            s.inverse((339,))  # shorter
        self.assertEqual(cm.exception.code, 'ERR_MATRIX')
        self.assertEqual(s.inverse((339, 226)), (113, 226))

    def test_4d_symplectic(self):
        m = ((1, 0, 1, 0), (0, 1, 0, 1), (0, 0, 1, 0), (0, 0, 0, 1))
        self.assertEqual(bareiss_det(m), 1)
        self.assertTrue(symplectic(m))
        self.assertEqual(Symbit(m, (2, 3, -4, 6), True).verify((7, 8, 9, 10))['invariant'], 'PASS')

    def test_det_2_refused(self):
        with self.assertRaises(Refusal) as cm:
            Symbit(((2, 0), (0, 1)), (0, 0))
        self.assertEqual(cm.exception.code, 'ERR_DET')

    def test_mirror_named(self):
        with self.assertRaises(Refusal):
            Symbit(((0, 1), (1, 0)), (0, 0))
        s = Symbit(((0, 1), (1, 0)), (0, 0), named_mirror=True)
        self.assertEqual(s.verify((5, 13))['recovered'], ['5', '13'])
        with self.assertRaises(Refusal):
            Symbit(((0, 1), (1, 0)), (0, 0), True, True)

    def test_matrix_size_and_types(self):
        for mat in (((1, 2),), ((1, 2), (3, 4), (5, 6)), ((1, True), (0, 1))):
            with self.assertRaises(Refusal):
                bareiss_det(mat)
        with self.assertRaises(Refusal):
            bareiss_det(tuple(tuple(1 if i == j else 0 for j in range(9)) for i in range(9)))

    def test_large_integers(self):
        k = 10**80 + 37
        s = Symbit(((1, k), (0, 1)), (k, -k), True)
        z = (k*k, k)
        report = s.verify(z)
        self.assertEqual(report['recovered'], [str(i) for i in z])
        self.assertEqual(report['invariant'], 'PASS')

    def test_random_unimodular_2d(self):
        rng = random.Random(369)
        for _ in range(100):
            k = rng.randint(-1000, 1000)
            a = ((1, k), (0, 1))
            s = Symbit(a, (rng.randint(-20, 20), rng.randint(-20, 20)), True)
            state = (rng.randint(-10**20, 10**20), rng.randint(-10**20, 10**20))
            self.assertEqual(s.inverse(s.forward(state)), state)

    def test_minor_step_scale_and_mirror_fold(self):
        a = ((1, 1), (0, 1))
        folded, inverse = matrix_mirror_fold(a)
        self.assertEqual(folded, a)
        self.assertEqual(multiply(folded, inverse), identity(2))
        self.assertEqual(minor_step_scale(a), 1)

    def test_two_million_mirror_trips_no_drift(self):
        s = Symbit(((1, 1), (0, 1)), (2, -2), True)
        initial = (113, 226)
        report = s.fold_trips(initial, 2_000_000)
        self.assertEqual(report['recovered'], ['113', '226'])
        self.assertEqual(report['residual'], ['0:1', '0:1'])
        self.assertEqual(report['trips'], '2000000')
        self.assertEqual(report['minor_step_scale'], '1')
        self.assertTrue(report['symplectic_pass'])
        self.assertEqual(report['invariant'], 'PASS')

    def test_fold_requires_symplectic_admission(self):
        s = Symbit(((1, 1), (0, 1)), (0, 0))
        with self.assertRaises(Refusal) as cm:
            s.fold_trips((1, 2), 1)
        self.assertEqual(cm.exception.code, 'ERR_SYMPLECTIC')

    def test_janus_origami_rubik_modular_lookup_is_exact_permutation(self):
        fold = origami_shear(((1, 1, 0), (1, 0, 1), (0, 1, 0)))
        rotate = rubik_permutation((1, 2, 0))
        janus = compose_symplectic(fold, rotate, fold)
        self.assertEqual(janus.determinant, 1)
        self.assertTrue(symplectic(janus.A))
        state = (3, 5, 7, 11, 13, 17)
        self.assertEqual(janus.inverse(janus.forward(state)), state)

        table = build_modular_lookup(janus, width=2)
        self.assertEqual(table.entries, 4096)
        for coordinates in product(range(4), repeat=6):
            self.assertEqual(table.inverse(table.apply(coordinates)), coordinates)

    def test_modular_lookup_refuses_unbounded_table(self):
        transform = origami_shear(((0, 0, 0), (0, 0, 0), (0, 0, 0)))
        with self.assertRaises(Refusal) as cm:
            build_modular_lookup(transform, width=3)
        self.assertEqual(cm.exception.code, 'ERR_SIZE')


class OverflowGuardTests(unittest.TestCase):
    def test_exact_signed_boundaries_do_not_trigger_guard(self):
        guard = OverflowGuard(8)
        for value in (guard.lower_bound, guard.upper_bound):
            encoded = guard.encode(value)
            self.assertEqual(encoded.word, value)
            self.assertEqual(encoded.overflow_count, 0)
            self.assertEqual(encoded.guard, 0)
            self.assertEqual(guard.decode(encoded), value)

    def test_outside_boundary_keeps_overflow_for_reverse_compute(self):
        guard = OverflowGuard(8)
        for value in (guard.upper_bound + 1, guard.lower_bound - 1,
                      10**80, -(10**80)):
            encoded = guard.encode(value)
            self.assertEqual(encoded.guard, 1)
            self.assertNotEqual(encoded.overflow_count, 0)
            self.assertEqual(guard.decode(encoded), value)

    def test_guard_bit_cannot_be_falsified(self):
        guard = OverflowGuard(8)
        with self.assertRaises(Refusal) as cm:
            guard.decode(GuardedInteger(127, 1, 0))
        self.assertEqual(cm.exception.code, 'ERR_OVERFLOW_GUARD')


class BridgeTests(unittest.TestCase):
    def test_noninvasive_float_modular_kernel(self):
        class CostKernelStub:
            def __init__(self):
                self.args = None

            def ingest(self, signal, name, *, irreversible_bits=0, temperature=None):
                self.args = (signal, name, irreversible_bits, temperature)
                return {'signal': signal, 'irreversible_bits': irreversible_bits}

        with tempfile.TemporaryDirectory() as t:
            value = float('0.1')
            cost = CostKernelStub()
            epsilon = MachineEpsilonLedger(Path(t) / 'epsilon.jsonl')
            sym = Symbit(((1, 1), (0, 1)), (0, 0), require_symplectic=True)
            kernel = FloatModularKernel(epsilon_ledger=epsilon, cost_kernel=cost,
                                        symbit=sym)
            result = kernel.process(value, width=8, scale=10,
                                    phase_state=(113, 226),
                                    irreversible_bits=1, temperature=341)
            self.assertIs(result.original_value, value)
            self.assertEqual(result.source_bits, capture_binary64(value).source)
            self.assertEqual(result.exact, capture_binary64(value).exact)
            self.assertEqual(result.modular.recovered(), result.exact)
            self.assertEqual(result.truncation_flag, 1)
            self.assertEqual(cost.args, (1, 'float modular capture', 1, 341))
            self.assertEqual(result.epsilon.residual, ExactRatio(0))
            self.assertEqual(result.phase_report['determinant'], '1:1')
            self.assertTrue(result.phase_report['symplectic_pass'])
            self.assertEqual(result.phase_report['residual'], ['0:1', '0:1'])
            restored, phase_state = kernel.inverse(result)
            self.assertEqual(capture_binary64(restored).source, result.source_bits)
            self.assertEqual(phase_state, (113, 226))
            transferred = parse_transfer_json(result.to_json())
            self.assertEqual(transferred['original_binary64_bits'], result.source_bits)
            self.assertEqual(transferred['exact'], result.exact.as_dict())
            self.assertEqual(transferred['truncation_flag'], '1')
            self.assertEqual(epsilon.verify()['count'], 1)

    def test_transfer_json_refuses_decimal_tokens_and_noncanonical_forms(self):
        with self.assertRaises(Refusal) as cm:
            parse_transfer_json('{"schema":"deqgt-symbit.float-modular.v1","value":0.1}')
        self.assertEqual(cm.exception.code, 'ERR_TRANSFER_NUMBER')
        with self.assertRaises(Refusal) as cm:
            parse_transfer_json(
                '{ "schema" : "deqgt-symbit.float-modular.v1", "value" : "1:10" }')
        self.assertEqual(cm.exception.code, 'ERR_TRANSFER_JSON')

    def test_float_kernel_inverse_preserves_signed_zero(self):
        sym = Symbit(((1, 0), (0, 1)), (0, 0), require_symplectic=True)
        kernel = FloatModularKernel(symbit=sym)
        value = -0.0
        result = kernel.process(value, width=8, scale=10, phase_state=(0, 0))
        restored, phase_state = kernel.inverse(result)
        self.assertEqual(struct.pack('!d', restored), struct.pack('!d', value))
        self.assertEqual(phase_state, (0, 0))

    def test_float_kernel_refuses_non_symplectic_admission(self):
        nonsymplectic = Symbit(((1, 1), (0, 1)), (0, 0))
        with self.assertRaises(Refusal) as cm:
            FloatModularKernel(symbit=nonsymplectic)
        self.assertEqual(cm.exception.code, 'ERR_SYMPLECTIC')

    def test_binary64_exact_capture(self):
        exact = capture_binary64(float('0.1')).exact
        self.assertEqual(exact, ExactRatio(3602879701896397, 2**55))
        self.assertNotEqual(exact, ExactRatio(1, 10))
        self.assertEqual(exact.numerator, 3602879701896397)

    def test_binary64_zero_bit_polarity(self):
        self.assertNotEqual(capture_binary64(+0.0).source, capture_binary64(-0.0).source)
        self.assertEqual(capture_binary64(-0.0).exact, ExactRatio(0, 1))

    def test_nonfinite_rejected(self):
        for val in (float('nan'), float('inf'), -float('inf')):
            with self.subTest(value=val), self.assertRaises(Refusal) as cm:
                capture_binary64(val)
            self.assertEqual(cm.exception.code, 'ERR_NONFINITE')

    def test_exact_export(self):
        x = export_binary64(ExactRatio(1, 2))
        self.assertEqual(x.residual, ExactRatio(0, 1))
        self.assertEqual(x.policy, 'exact')
        self.assertEqual(x.legacy_value, float('0.5'))

    def test_export_refusal_and_override(self):
        value = ExactRatio(1, 10)
        with self.assertRaises(Refusal) as cm:
            export_binary64(value)
        self.assertEqual(cm.exception.code, 'ERR_EXPORT_TOL')
        output = export_binary64(value, accept_residual=True)
        self.assertNotEqual(output.residual, ExactRatio(0, 1))
        self.assertEqual(output.represented, value + output.residual)
        self.assertEqual(output.legacy_bits, capture_binary64(float('0.1')).source)

    def test_separate_epsilon_ledger_reconciles_rounding(self):
        with tempfile.TemporaryDirectory() as t:
            eps_ledger = MachineEpsilonLedger(Path(t) / 'epsilon.jsonl')
            exact = export_binary64(ExactRatio(1, 10), epsilon_ledger=eps_ledger,
                                    accept_residual=True)
            assessment = eps_ledger.assess(exact)
            self.assertEqual(assessment.machine_epsilon, ExactRatio(1, 2**52))
            self.assertTrue(assessment.error_in_ulps < ExactRatio(1, 2)
                            or assessment.error_in_ulps == ExactRatio(1, 2))
            self.assertTrue(assessment.within_half_ulp)
            self.assertEqual(eps_ledger.verify()['count'], 1)

    def test_refused_float_export_still_books_epsilon_separately(self):
        with tempfile.TemporaryDirectory() as t:
            eps_ledger = MachineEpsilonLedger(Path(t) / 'epsilon.jsonl')
            with self.assertRaises(Refusal) as cm:
                export_binary64(ExactRatio(1, 10), epsilon_ledger=eps_ledger)
            self.assertEqual(cm.exception.code, 'ERR_EXPORT_TOL')
            self.assertEqual(eps_ledger.verify()['count'], 1)

    def test_epsilon_and_general_ledgers_cannot_share_a_file(self):
        with tempfile.TemporaryDirectory() as t:
            path = Path(t) / 'shared.jsonl'
            with self.assertRaises(Refusal) as cm:
                export_binary64(ExactRatio(1, 2), ledger=AuditLedger(path),
                                epsilon_ledger=MachineEpsilonLedger(path))
            self.assertEqual(cm.exception.code, 'ERR_EPSILON')

    def test_export_overflow(self):
        with self.assertRaises(Refusal) as cm:
            export_binary64(ExactRatio(10**1000))
        self.assertEqual(cm.exception.code, 'ERR_EXPORT_RANGE')

    def test_export_small_underflow(self):
        with self.assertRaises(Refusal):
            export_binary64(ExactRatio(1, 10**1000))

    def test_macro_roundtrip_and_record(self):
        with tempfile.TemporaryDirectory() as t:
            audit = AuditLedger(Path(t)/'audit.jsonl')
            wrap = MacroWrapper(audit)
            wrap.capture('355:113')
            good = Symbit(((1, 1), (0, 1)), (0, 0), True)
            report = wrap.transition((113, 226), good)
            self.assertEqual(report['transformed'], ['339', '226'])
            self.assertEqual(wrap.checkpoint, (339, 226))
            self.assertEqual(audit.verify()['count'], 2)
            with self.assertRaises(Refusal):
                wrap.transition((1,), good)
            self.assertEqual(wrap.checkpoint, (339, 226))
            self.assertEqual(audit.verify()['count'], 3)

    def test_refusal_export_logged(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t)/'audit.jsonl'
            ledger = AuditLedger(p)
            with self.assertRaises(Refusal):
                export_binary64(ExactRatio(355, 113), ledger=ledger)
            self.assertEqual(ledger.verify()['count'], 1)
            record = json.loads(p.read_text())
            self.assertEqual(record['event']['decision'], 'refused')
            self.assertNotEqual(record['event']['residual']['n'], '0')

    def test_observer_original_float_unchanged(self):
        with tempfile.TemporaryDirectory() as t:
            ledger = AuditLedger(Path(t)/'audit.jsonl')
            output = float('0.1')
            call_count = []
            def legacy():
                call_count.append(1)
                return output
            observed = compatibility_observer(legacy, ledger)
            self.assertIs(observed(), output)
            self.assertEqual(call_count, [1])
            self.assertEqual(observed.audit_status(), ())
            self.assertEqual(ledger.verify()['count'], 1)

    def test_observer_does_not_mute_exception(self):
        with tempfile.TemporaryDirectory() as t:
            ledger = AuditLedger(Path(t)/'audit.jsonl')
            def bad():
                raise ArithmeticError('original legacy exception')
            observed = compatibility_observer(bad, ledger)
            with self.assertRaisesRegex(ArithmeticError, 'original legacy exception'):
                observed()
            self.assertEqual(ledger.verify()['count'], 1)

    def test_ledger_detects_tamper(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t)/'audit.jsonl'
            ledger = AuditLedger(p)
            ledger.append({'kind': 'capture', 'ratio': {'n': '1', 'd': '10'}})
            ledger.append({'kind': 'symbit_verified', 'residual': ['0:1']})
            self.assertEqual(ledger.verify()['count'], 2)
            raw = p.read_bytes()
            p.write_bytes(raw.replace(b'"n":"1"', b'"n":"2"'))
            with self.assertRaises(Refusal) as cm:
                ledger.verify()
            self.assertEqual(cm.exception.code, 'ERR_PROVENANCE')

    def test_ledger_incomplete_refused(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t)/'audit.jsonl'
            ledger = AuditLedger(p)
            ledger.append({'kind': 'start'})
            with p.open('ab') as f:
                f.write(b'{"incomplete":')
            with self.assertRaises(Refusal):
                ledger.append({'kind': 'second'})

    def test_empty_ledger_genesis(self):
        with tempfile.TemporaryDirectory() as t:
            ledger = AuditLedger(Path(t)/'audit.jsonl')
            self.assertEqual(ledger.verify()['count'], 0)
            self.assertEqual(len(ledger.verify()['head']), 64)

    def test_ledger_lock(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t)/'audit.jsonl'
            Path(str(p)+'.lock').write_text('stale')
            with self.assertRaises(Refusal) as cm:
                AuditLedger(p).append({'kind':'test'})
            self.assertEqual(cm.exception.code, 'ERR_LEDGER_LOCK')

    def test_observer_ledger_failure_does_not_disrupt(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t)/'audit.jsonl'
            Path(str(p)+'.lock').write_text('stale')
            output = object()
            observer = compatibility_observer(lambda: output, AuditLedger(p))
            self.assertIs(observer(), output)
            self.assertEqual(len(observer.audit_status()), 1)
            self.assertTrue(observer.audit_status()[0].startswith('UNVERIFIED_LOG_FAILURE'))


if __name__ == '__main__':
    unittest.main()

class PatternAndAdmissionTests(unittest.TestCase):
    def test_digit_root_cycles(self):
        from deqgt_symbit import lead_multiples
        self.assertEqual(lead_multiples(3)['digital_roots'], ['3','6','9']*3)
        self.assertEqual(lead_multiples(6)['digital_roots'], ['6','3','9']*3)
        self.assertEqual(lead_multiples(9)['digital_roots'], ['9']*9)

    def test_integer_ladders(self):
        from deqgt_symbit import fibonacci_and_doubling
        x = fibonacci_and_doubling(9)
        self.assertEqual(x['fibonacci'], ['1','1','2','3','5','8','13','21','34'])
        self.assertEqual(x['doubling'], ['1','2','4','8','16','32','64','128','256'])
        self.assertEqual(x['paired_ratios'][8], '34:256')

    def test_rejected_3_6_9_zero(self):
        from deqgt_symbit import digital_root, lead_multiples
        for value in (0, -9, 1.5, True):
            with self.assertRaises(Refusal):
                digital_root(value)
        with self.assertRaises(Refusal):
            lead_multiples(0)

    def test_admission_refusal_ledger_and_checkpoint(self):
        with tempfile.TemporaryDirectory() as t:
            ledger = AuditLedger(Path(t)/'audit.jsonl')
            macro = MacroWrapper(ledger)
            s = macro.admit(((1, 1), (0, 1)), (0, 0), require_symplectic=True)
            self.assertTrue(s.require_symplectic)
            macro.transition((1,2), s)
            checkpoint = macro.checkpoint
            with self.assertRaises(Refusal) as cm:
                macro.admit(((2, 0), (0, 1)), (0, 0))
            self.assertEqual(cm.exception.code, 'ERR_DET')
            self.assertEqual(macro.checkpoint, checkpoint)
            self.assertEqual(ledger.verify()['count'], 3)

    def test_bareiss_random_against_permutation_expansion(self):
        from itertools import permutations
        rng = random.Random(318)
        for size in range(2, 5):
            for _ in range(60):
                a = tuple(tuple(rng.randrange(-4, 5) for c in range(size)) for r in range(size))
                expansion = 0
                for perm in permutations(range(size)):
                    parity = sum(perm[i] > perm[j] for i in range(size) for j in range(i+1, size))
                    product = 1
                    for i, j in enumerate(perm):
                        product *= a[i][j]
                    expansion += (-1 if parity % 2 else 1) * product
                self.assertEqual(bareiss_det(a), expansion)

class ByteProvenanceTests(unittest.TestCase):
    def test_white_space_change_detected(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t)/'audit.jsonl'
            ledger = AuditLedger(p)
            ledger.append({'kind': 'capture', 'n': '1', 'd': '10'})
            raw = p.read_bytes()
            p.write_bytes(raw.replace(b'"kind":"capture"', b'"kind": "capture"'))
            with self.assertRaises(Refusal) as cm:
                ledger.verify()
            self.assertEqual(cm.exception.code, 'ERR_PROVENANCE')

    def test_serialization_rejects_nonfinite_numbers(self):
        with tempfile.TemporaryDirectory() as t:
            ledger = AuditLedger(Path(t)/'audit.jsonl')
            with self.assertRaises(ValueError):
                ledger.append({'kind':'bad', 'value':float('nan')})
            self.assertEqual(ledger.verify()['count'], 0)
