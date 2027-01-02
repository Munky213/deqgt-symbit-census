"""Tests for gps_network_exact — every check exact, residuals named.

Run: python3 -m unittest test_gps_network_exact -v
"""

import unittest
from fractions import Fraction

from gps_network_exact import (
    ExactnessError,
    FloatRefusedError,
    coord_field_to_ratio,
    float_merge_count,
    format_exact_pair,
    nmea_checksum,
    ntp_from_ratio,
    ntp_to_ratio,
    parse_exact_pair,
    parse_nmea,
    ratio_to_coord_field,
    sentence_round_trip,
    tcp_add,
    tcp_distance,
)

GGA = "$GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47"
RMC = "$GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A"


def build_sentence(body):
    return "$" + body + "*" + "%02X" % nmea_checksum(body)


class TestChecksumSeat(unittest.TestCase):
    def test_gga_checksum_is_the_sentences_own_count(self):
        parsed = parse_nmea(GGA)
        self.assertEqual(parsed["checksum_stated"], 0x47)
        self.assertEqual(parsed["checksum_computed"], 0x47)
        self.assertTrue(parsed["checksum_agrees"])

    def test_rmc_checksum_agrees(self):
        parsed = parse_nmea(RMC)
        self.assertEqual(parsed["checksum_stated"], 0x6A)
        self.assertTrue(parsed["checksum_agrees"])

    def test_altered_sentence_checksum_disagrees(self):
        altered = GGA.replace("4807.038", "4807.039")
        parsed = parse_nmea(altered)
        self.assertFalse(parsed["checksum_agrees"])


class TestCoordinateSeat(unittest.TestCase):
    def test_latitude_ratio_exact(self):
        ratio, pair, degrees = coord_field_to_ratio("4807.038", "N", True)
        self.assertEqual(degrees, 48)
        self.assertEqual(pair, (7038, 3))
        self.assertEqual(ratio, Fraction(48) + Fraction(7038, 1000) / 60)

    def test_longitude_ratio_exact(self):
        ratio, pair, degrees = coord_field_to_ratio("01131.000", "E", False)
        self.assertEqual(degrees, 11)
        self.assertEqual(ratio, Fraction(11) + Fraction(31, 60))

    def test_southern_and_western_signs(self):
        ratio, _, _ = coord_field_to_ratio("4807.038", "S", True)
        self.assertLess(ratio, 0)
        ratio, _, _ = coord_field_to_ratio("01131.000", "W", False)
        self.assertLess(ratio, 0)

    def test_inverse_rebuilds_the_field(self):
        ratio, _, _ = coord_field_to_ratio("4807.038", "N", True)
        field, hemi = ratio_to_coord_field(ratio, True, 3)
        self.assertEqual(field, "4807.038")
        self.assertEqual(hemi, "N")

    def test_inverse_names_residual_off_grid(self):
        with self.assertRaises(ExactnessError) as caught:
            ratio_to_coord_field(Fraction(1, 7), True, 4)
        self.assertIsNotNone(caught.exception.residual)


class TestRoundTrip(unittest.TestCase):
    def test_gga_round_trip_residual_zero(self):
        rebuilt, residual = sentence_round_trip(GGA)
        self.assertEqual(residual, 0)
        self.assertEqual(rebuilt, GGA)

    def test_rmc_round_trip_residual_zero(self):
        rebuilt, residual = sentence_round_trip(RMC)
        self.assertEqual(residual, 0)
        self.assertEqual(rebuilt, RMC)

    def test_plano_seat_round_trip(self):
        body = ("GPGGA,182700,3258.2462,N,09641.2034,W,1,09,0.8,"
                "179.0,M,-27.0,M,,")
        sentence = build_sentence(body)
        rebuilt, residual = sentence_round_trip(sentence)
        self.assertEqual(residual, 0)
        self.assertEqual(rebuilt, sentence)


class TestExactPair(unittest.TestCase):
    def test_parse_and_format(self):
        self.assertEqual(parse_exact_pair("32.9721"), (329721, 4))
        self.assertEqual(parse_exact_pair("545.4"), (5454, 1))
        self.assertEqual(parse_exact_pair("-0.09"), (-9, 2))
        self.assertEqual(format_exact_pair((329721, 4)), "32.9721")
        self.assertEqual(format_exact_pair((7038, 3), scale=4), "7.0380")

    def test_canonical_reduction(self):
        self.assertEqual(parse_exact_pair("7.0380"), (7038, 3))
        self.assertEqual(parse_exact_pair("0.000"), (0, 0))


class TestFloatRefusal(unittest.TestCase):
    def test_every_intake_refuses_float_by_name(self):
        with self.assertRaises(FloatRefusedError):
            parse_exact_pair(1.5)
        with self.assertRaises(FloatRefusedError):
            coord_field_to_ratio(48.1173, "N", True)
        with self.assertRaises(FloatRefusedError):
            ntp_to_ratio(1.5, 0)
        with self.assertRaises(FloatRefusedError):
            ntp_from_ratio(0.5)
        with self.assertRaises(FloatRefusedError):
            tcp_add(1.5, 1)
        with self.assertRaises(FloatRefusedError):
            tcp_distance(0, 2.5)
        with self.assertRaises(FloatRefusedError):
            ratio_to_coord_field(48.1173, True, 3)


class TestNtpSeat(unittest.TestCase):
    def test_round_trips_at_residual_zero(self):
        cases = [
            (0, 0, 0),
            (1_700_000_000, 2 ** 31, 0),
            (3_900_000_000, 2 ** 32 - 1, 0),
            (123, 987_654_321 % (2 ** 32), 0),
        ]
        for seconds, fraction, era in cases:
            ratio = ntp_to_ratio(seconds, fraction, era)
            back = ntp_from_ratio(ratio)
            self.assertEqual(back, (seconds, fraction, era))
            self.assertEqual(ntp_to_ratio(*back[:2], era=back[2]), ratio)

    def test_era_is_carried_as_a_count(self):
        ratio = Fraction(2 ** 32 + 5) + Fraction(1, 2)
        seconds, fraction, era = ntp_from_ratio(ratio)
        self.assertEqual((seconds, fraction, era), (5, 2 ** 31, 1))

    def test_finer_tail_refused_with_residual_named(self):
        with self.assertRaises(ExactnessError) as caught:
            ntp_from_ratio(Fraction(1, 3))
        self.assertIsNotNone(caught.exception.residual)
        self.assertNotEqual(caught.exception.residual, 0)

    def test_field_bounds_enforced(self):
        with self.assertRaises(ExactnessError):
            ntp_to_ratio(2 ** 32, 0)
        with self.assertRaises(ExactnessError):
            ntp_to_ratio(0, 2 ** 32)


class TestTcpSeat(unittest.TestCase):
    def test_wraparound_counted_exactly(self):
        self.assertEqual(tcp_add(2 ** 32 - 1, 1), 0)
        self.assertEqual(tcp_add(2 ** 32 - 1, 2), 1)
        self.assertEqual(tcp_add(5, 2 ** 32), 5)

    def test_serial_distance_across_the_wrap(self):
        self.assertEqual(tcp_distance(2 ** 32 - 10, 5), 15)
        self.assertEqual(tcp_distance(5, 2 ** 32 - 10), -15)
        self.assertEqual(tcp_distance(7, 7), 0)


class TestMergeCensusSeat(unittest.TestCase):
    def test_census_reproducible_on_rerun(self):
        def ticks():
            base = Fraction(1_700_000_000)
            return (base + Fraction(k, 10 ** 9) for k in range(10_001))

        first = float_merge_count(ticks())
        second = float_merge_count(ticks())
        self.assertEqual(first, second)

    def test_nanosecond_ticks_merge_at_gps_time_magnitude(self):
        base = Fraction(1_700_000_000)
        values = (base + Fraction(k, 10 ** 9) for k in range(10_001))
        merged, landed = float_merge_count(values)
        self.assertGreater(merged, 0)
        self.assertEqual(merged + landed, 10_001)


if __name__ == "__main__":
    unittest.main()
