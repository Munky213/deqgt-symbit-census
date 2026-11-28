"""Tests for the Finite Assistant module.

Exact arithmetic throughout: every expected value is an integer or a
fractions.Fraction, every verdict a counted seat. The refusal probes
are intentional -- what the module refuses is part of its record.
Run: python3 -m unittest discover -s finite_assistant -v
(or from inside the folder: python3 -m unittest test_finite_assistant -v)
"""
import sys
import unittest
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])

from finite_assistant import (
    BOLTZMANN, COOLING_SWITCH_C, COOLING_SWITCH_K, HEATING_SWITCH_C,
    HEATING_SWITCH_K, LOOP_WIDTH_K, M1, OXYGEN_ELECTRONS, OXYGEN_SHELLS,
    R, RESISTANCE_FACES, UNIT_ELECTRONS_IONIC, UNIT_ELECTRONS_UNCHARGED,
    VANADIUM_ELECTRONS, VANADIUM_ION_3D_ELECTRONS, VANADIUM_ION_ELECTRONS,
    VANADIUM_SHELLS,
    VV_LONG_M1_PM, VV_PAIR_M1_PM, VV_RUTILE_PM, Cell, CycleError,
    ArchimedesScreen, DemonLedger, ExternalBinaryKernel, IntakeRefusal,
    UnpricedAct, assistant_cycle,
    capture_temperature, dress, kelvin_from_celsius, landauer_price_enclosure,
    ln2_enclosure, stage_decimal,
)


class SeatTests(unittest.TestCase):
    """The counted seats stand as staged."""

    def test_electron_counts(self):
        self.assertEqual(VANADIUM_ELECTRONS, 23)
        self.assertEqual(VANADIUM_SHELLS, (2, 8, 11, 2))
        self.assertEqual(sum(VANADIUM_SHELLS), 23)
        self.assertEqual(OXYGEN_ELECTRONS, 8)
        self.assertEqual(OXYGEN_SHELLS, (2, 6))
        self.assertEqual(sum(OXYGEN_SHELLS), 8)
        # At the ionic vanadium seat: 19 electrons, exactly one of
        # them in 3d -- the d seat that pairs and releases.
        self.assertEqual(VANADIUM_ION_ELECTRONS, 19)
        self.assertEqual(VANADIUM_ION_3D_ELECTRONS, 1)

    def test_unit_electrons_both_dresses(self):
        self.assertEqual(UNIT_ELECTRONS_UNCHARGED, 39)
        self.assertEqual(UNIT_ELECTRONS_IONIC, 39)
        self.assertEqual(UNIT_ELECTRONS_UNCHARGED, UNIT_ELECTRONS_IONIC)

    def test_transition_seats(self):
        self.assertEqual(HEATING_SWITCH_K, 341)
        self.assertEqual(COOLING_SWITCH_K, 335)
        self.assertEqual(HEATING_SWITCH_C, 68)
        self.assertEqual(COOLING_SWITCH_C, 62)
        self.assertEqual(LOOP_WIDTH_K, 6)
        self.assertEqual(kelvin_from_celsius(68), Fraction(341))
        self.assertEqual(kelvin_from_celsius(62), Fraction(335))

    def test_resistance_faces_unmerged(self):
        self.assertEqual(RESISTANCE_FACES, (10 ** 4, 10 ** 5))
        cell = Cell(300)
        self.assertEqual(cell.resistance_faces(), (10000, 100000))

    def test_pairing_seats_three_phases(self):
        cell = Cell(300)  # M1
        seats = dict(cell.pairing_seats())
        self.assertEqual(seats["pair"], 265)
        self.assertEqual(seats["between pairs"], 312)
        cell.set_temperature(360)
        self.assertEqual(cell.phase, R)
        seats = dict(cell.pairing_seats())
        self.assertEqual(seats["uniform"], 287)
        self.assertEqual(VV_PAIR_M1_PM, 265)
        self.assertEqual(VV_LONG_M1_PM, 312)
        self.assertEqual(VV_RUTILE_PM, 287)

    def test_boltzmann_exact_ratio(self):
        self.assertEqual(BOLTZMANN * 10 ** 29, 1380649)
        self.assertEqual(dress(BOLTZMANN), "1380649:100000000000000000000000000000")


class IntakeTests(unittest.TestCase):
    """Intake admits exact dresses and refuses the rest by name."""

    def test_whole_and_ratio_and_fraction(self):
        self.assertEqual(capture_temperature(341), Fraction(341))
        self.assertEqual(capture_temperature("341:1"), Fraction(341))
        self.assertEqual(capture_temperature("682:2"), Fraction(341))
        self.assertEqual(capture_temperature(Fraction(671, 2)),
                         Fraction(671, 2))

    def test_decimal_staged_as_exact_pair(self):
        self.assertEqual(stage_decimal("341.15"), (34115, 2))
        self.assertEqual(stage_decimal("0.5"), (5, 1))
        self.assertEqual(stage_decimal("62"), (62, 0))
        self.assertEqual(capture_temperature("341.15"), Fraction(6823, 20))

    def test_float_refused(self):
        with self.assertRaises(IntakeRefusal):
            capture_temperature(341.15)
        with self.assertRaises(IntakeRefusal):
            capture_temperature(0.1)

    def test_bool_and_zero_denominator_refused(self):
        with self.assertRaises(IntakeRefusal):
            capture_temperature(True)
        with self.assertRaises(IntakeRefusal):
            capture_temperature("1:0")


class StateMachineTests(unittest.TestCase):
    """The hysteresis loop: branch seats, memory, counted history."""

    def test_heating_branch_seat(self):
        cell = Cell(300)
        self.assertEqual(cell.phase, M1)
        cell.set_temperature(340)
        self.assertEqual(cell.phase, M1)   # below the seat: holds
        cell.set_temperature(341)
        self.assertEqual(cell.phase, R)    # at the seat: switches up

    def test_cooling_branch_seat(self):
        cell = Cell(360, phase=R)
        cell.set_temperature(336)
        self.assertEqual(cell.phase, R)    # above the seat: holds
        cell.set_temperature(335)
        self.assertEqual(cell.phase, M1)   # at the seat: switches down

    def test_memory_region_history_decides(self):
        heated = Cell(300)
        heated.set_temperature(360)
        heated.set_temperature(338)
        cooled = Cell(360, phase=R)
        cooled.set_temperature(300)
        cooled.set_temperature(338)
        # Same temperature, 338:1 K, inside the loop: two states, and
        # the counted history is what separates them.
        self.assertEqual(heated.temperature, Fraction(338))
        self.assertEqual(cooled.temperature, Fraction(338))
        self.assertEqual(heated.phase, R)
        self.assertEqual(cooled.phase, M1)

    def test_full_cycle_return_residual_zero(self):
        cell = Cell(300)
        for _ in range(25):
            residual = cell.run_cycle(360, 300)
            self.assertEqual(residual, Fraction(0))
            self.assertEqual(cell.phase, M1)
        counts = cell.history_count()
        self.assertEqual(counts["up_switches"], 25)
        self.assertEqual(counts["down_switches"], 25)
        self.assertEqual(counts["drives"], 50)
        self.assertEqual(counts["holds"], 0)

    def test_cycle_from_rutile_returns(self):
        cell = Cell(360, phase=R)
        residual = cell.run_cycle(360, 300)
        self.assertEqual(residual, Fraction(0))
        self.assertEqual(cell.phase, R)
        counts = cell.history_count()
        self.assertEqual((counts["up_switches"], counts["down_switches"]),
                         (1, 1))

    def test_history_is_counted_not_hidden(self):
        cell = Cell(300)
        cell.set_temperature(320)          # hold
        cell.set_temperature(341)          # switch up
        cell.set_temperature(338)          # hold
        cell.set_temperature(335)          # switch down
        counts = cell.history_count()
        self.assertEqual(counts["drives"], 4)
        self.assertEqual(counts["holds"], 2)
        kinds = [entry[1] for entry in cell.history]
        self.assertEqual(kinds, ["hold", "switch up", "hold", "switch down"])

    def test_open_cycle_refused(self):
        cell = Cell(300)
        with self.assertRaises(CycleError):
            cell.run_cycle(340, 300)       # peak never reaches 341:1 K
        with self.assertRaises(CycleError):
            cell.run_cycle(360, 336)       # trough never reaches 335:1 K


class Ln2EnclosureTests(unittest.TestCase):
    """ln 2 is staged as an exact enclosure, never as a float."""

    def test_enclosure_brackets(self):
        lo, hi = ln2_enclosure(16)
        self.assertIsInstance(lo, Fraction)
        self.assertIsInstance(hi, Fraction)
        self.assertLess(lo, hi)
        # Crude exact fences the enclosure must stand inside:
        # 69:100 < ln 2 < 70:100.
        self.assertGreater(lo, Fraction(69, 100))
        self.assertLess(hi, Fraction(70, 100))

    def test_enclosure_narrows_with_terms(self):
        lo8, hi8 = ln2_enclosure(8)
        lo12, hi12 = ln2_enclosure(12)
        self.assertGreaterEqual(lo12, lo8)
        self.assertLessEqual(hi12, hi8)
        self.assertLess(hi12 - lo12, hi8 - lo8)
        lo10, hi10 = ln2_enclosure(10)
        self.assertLess(hi10 - lo10, Fraction(1, 10 ** 9))


class LedgerTests(unittest.TestCase):
    """The demon pays: balance at residual 0:1, no free sorting."""

    def test_balance_residual_zero(self):
        ledger = DemonLedger()
        ledger.post_act("observe the cell", bits=3, kind=DemonLedger.OBSERVE)
        ledger.post_act("sort metal from insulator", bits=1)
        ledger.post_act("reset the memory bit", bits=1,
                        kind=DemonLedger.FAUX_ERASE, temperature=341)
        audit = ledger.audit()
        self.assertEqual(audit["residual_bits"], Fraction(0))
        self.assertTrue(audit["stands"])
        totals = audit["totals"]
        self.assertEqual(totals["acts"], 3)
        self.assertEqual(totals["debit_bits"], 5)
        self.assertEqual(totals["credit_bits"], 5)
        self.assertEqual(totals["faux_erase_bits"], 1)

    def test_external_binary_kernel_prices_only_explicit_irreversible_bits(self):
        ledger = DemonLedger()
        kernel = ExternalBinaryKernel(ledger)
        clear = kernel.ingest(0, "external status")
        self.assertEqual(clear["error_count"], 0)
        self.assertIsNone(clear["price_enclosure_joules"])
        flagged = kernel.ingest(1, "external error", irreversible_bits=2,
                                temperature=341)
        self.assertEqual(flagged["error_count"], 1)
        self.assertEqual(flagged["irreversible_bits"], 2)
        self.assertEqual(flagged["ledger_residual_bits"], "0:1")
        self.assertEqual(ledger.audit()["totals"]["debit_bits"], 4)
        self.assertEqual(ledger.audit()["price_enclosure"],
                         landauer_price_enclosure(2, 341))

    def test_external_binary_kernel_rejects_nonbinary_and_unpriced_cost(self):
        kernel = ExternalBinaryKernel(DemonLedger())
        for bad in (True, False, 2, -1, 0.0):
            with self.subTest(signal=bad), self.assertRaises(IntakeRefusal):
                kernel.ingest(bad, "bad input")
        with self.assertRaises(UnpricedAct):
            kernel.ingest(1, "missing temperature", irreversible_bits=1)

    def test_landauer_price_enclosure_exact(self):
        lo, hi = landauer_price_enclosure(1, 341)
        self.assertIsInstance(lo, Fraction)
        self.assertIsInstance(hi, Fraction)
        self.assertLess(lo, hi)
        self.assertGreater(lo, 0)
        # The price scales exactly with the bit count.
        lo2, hi2 = landauer_price_enclosure(2, 341)
        self.assertEqual(lo2, 2 * lo)
        self.assertEqual(hi2, 2 * hi)

    def test_price_enclosure_total(self):
        ledger = DemonLedger()
        ledger.post_act("reset one", bits=1, kind=DemonLedger.FAUX_ERASE,
                        temperature=341)
        ledger.post_act("reset two", bits=1, kind=DemonLedger.FAUX_ERASE,
                        temperature=335)
        lo, hi = ledger.price_enclosure_total()
        one_lo, one_hi = landauer_price_enclosure(1, 341)
        two_lo, two_hi = landauer_price_enclosure(1, 335)
        self.assertEqual(lo, one_lo + two_lo)
        self.assertEqual(hi, one_hi + two_hi)

    def test_unpriced_act_refused(self):
        ledger = DemonLedger()
        with self.assertRaises(UnpricedAct):
            ledger.post_act("sort for free")
        with self.assertRaises(UnpricedAct):
            ledger.post_act("sort", bits=None)
        self.assertEqual(ledger.totals()["acts"], 0)

    def test_bad_prices_refused(self):
        ledger = DemonLedger()
        with self.assertRaises(UnpricedAct):
            ledger.post_act("negative", bits=-1)
        with self.assertRaises(UnpricedAct):
            ledger.post_act("float price", bits=1.0)
        with self.assertRaises(UnpricedAct):
            ledger.post_act("bool price", bits=True)
        with self.assertRaises(UnpricedAct):
            ledger.post_act("erase with no temperature", bits=1,
                            kind=DemonLedger.FAUX_ERASE)

    def test_record_text_canonical_dress(self):
        ledger = DemonLedger()
        ledger.post_act("sort", bits=2)
        text = ledger.record_text()
        self.assertIn("bits=2:1", text)
        self.assertIn("debit=2:1", text)
        self.assertIn("credit=2:1", text)


class AssistantCycleTests(unittest.TestCase):
    """Cell and ledger together: the switch is run, the reset is paid."""

    def test_assistant_cycle_pays_for_both_switches(self):
        cell = Cell(300)
        ledger = DemonLedger()
        residual = assistant_cycle(cell, ledger, 360, 300)
        self.assertEqual(residual, Fraction(0))
        self.assertEqual(cell.phase, M1)
        audit = ledger.audit()
        self.assertEqual(audit["residual_bits"], Fraction(0))
        self.assertEqual(audit["totals"]["faux_erase_bits"], 2)
        lo, hi = audit["price_enclosure"]
        self.assertLess(lo, hi)
        self.assertGreater(lo, 0)

    def test_repeated_cycles_books_close(self):
        cell = Cell(300)
        ledger = DemonLedger()
        for _ in range(10):
            assistant_cycle(cell, ledger, 360, 300)
        counts = cell.history_count()
        self.assertEqual(counts["up_switches"], 10)
        self.assertEqual(counts["down_switches"], 10)
        audit = ledger.audit()
        self.assertEqual(audit["totals"]["acts"], 20)
        self.assertEqual(audit["totals"]["faux_erase_bits"], 20)
        self.assertEqual(audit["residual_bits"], Fraction(0))


class ArchimedesTests(unittest.TestCase):
    def test_exact_environment_buoyancy_and_reference_screen(self):
        result = ArchimedesScreen.assess(
            "0.0192988", "0.000001", environment_density_kg_m3="1.2",
            reference_density_kg_m3=("19000", "20000"))
        self.assertEqual(result.apparent_density_kg_m3, Fraction(96494, 5))
        self.assertEqual(result.corrected_mass_kg, Fraction(193, 10000))
        self.assertEqual(result.corrected_density_kg_m3, Fraction(19300))
        self.assertEqual(result.reference_status, "WITHIN_REFERENCE_RANGE")
        self.assertEqual(result.as_dict()["corrected_density_kg_m3"], "19300:1")

    def test_no_environment_correction_means_no_reference_verdict(self):
        result = ArchimedesScreen.assess(
            "0.0193", "0.000001",
            reference_density_kg_m3=("19000", "20000"))
        self.assertEqual(result.reference_status,
                         "NOT_ASSESSED_ENVIRONMENT_DENSITY_REQUIRED")
        self.assertIsNone(result.corrected_density_kg_m3)

    def test_archimedes_screen_refuses_float_and_invalid_ranges(self):
        with self.assertRaises(IntakeRefusal):
            ArchimedesScreen.assess(0.0193, "0.000001")
        with self.assertRaises(IntakeRefusal):
            ArchimedesScreen.assess("0.0193", "0.000001",
                                    environment_density_kg_m3="-1")
        with self.assertRaises(IntakeRefusal):
            ArchimedesScreen.assess("0.0193", "0.000001",
                                    reference_density_kg_m3=("20000", "19000"))


class NoFloatTests(unittest.TestCase):
    """The computation path holds no float: constants and source."""

    def test_public_constants_are_exact(self):
        for value in (HEATING_SWITCH_K, COOLING_SWITCH_K, LOOP_WIDTH_K,
                      RESISTANCE_FACES, VV_PAIR_M1_PM, VV_LONG_M1_PM,
                      VV_RUTILE_PM):
            self.assertNotIsInstance(value, float)
        self.assertIsInstance(BOLTZMANN, Fraction)

    def test_source_constructs_no_float(self):
        import finite_assistant as module
        with open(module.__file__, "r", encoding="utf-8") as handle:
            source = handle.read()
        self.assertNotIn("float(", source)
        self.assertNotIn("import json", source)


if __name__ == "__main__":
    unittest.main()
