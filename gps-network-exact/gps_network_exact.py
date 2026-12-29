"""gps_network_exact — the GPS and network seats carried in exact counts.

Hans Lee Simmons, DEQGT. Built 2026-12-28 under his GPS benchmark
commission: floats in GPS never give an exact coordinate; two ticks merge
into one timestamp, two positions merge into one coordinate. This module
carries every value as an exact integer count, an exact (n, s) pair
(value = n / 10^s), or an exact ratio (fractions.Fraction). A float at any
intake is refused by name. The binary64 float appears in exactly one
place — the merge census — where it is the measured object under audit,
an exhibit in custody, never a carrier.

Seats:
  * NMEA 0183 sentences (GGA, RMC): the receiver's string is carried
    verbatim, its checksum verified as the sentence's own count, its
    latitude/longitude fields parsed to exact pairs and exact ratios,
    and the inverse rebuilds the verbatim string or names its residual.
  * NTP: the 64-bit fixed-point timestamp as two integer counts
    (seconds count, fraction count over 2^32), era carried as an integer.
  * TCP: sequence numbers as integers, wraparound at 2^32 counted
    exactly, serial distance by RFC 1982 arithmetic.
  * Merge census: over a stated grid of distinct exact values, count
    how many collapse onto one binary64 value.

Zero floats cross an intake. Zero decimals are produced: every result is
an integer, an (n, s) pair, or a Fraction.
"""

from fractions import Fraction

__all__ = [
    "FloatRefusedError",
    "ExactnessError",
    "parse_exact_pair",
    "format_exact_pair",
    "nmea_checksum",
    "parse_nmea",
    "coord_field_to_ratio",
    "ratio_to_coord_field",
    "rebuild_sentence",
    "sentence_round_trip",
    "ntp_to_ratio",
    "ntp_from_ratio",
    "tcp_add",
    "tcp_distance",
    "float_merge_count",
    "merge_census",
]


class FloatRefusedError(TypeError):
    """A float was offered at an exact intake. Named refusal, no coercion."""


class ExactnessError(ValueError):
    """A value cannot be carried exactly at the seat asked for.

    The residual is named on the exception, never rounded away.
    """

    def __init__(self, message, residual=None):
        super().__init__(message)
        self.residual = residual


def _refuse_float(value, seat):
    if isinstance(value, float):
        raise FloatRefusedError(
            "FLOAT REFUSED at %s: %r arrived in binary float dress; "
            "this seat carries exact counts, (n, s) pairs, and ratios only"
            % (seat, value)
        )
    return value


# ---------------------------------------------------------------- pairs

def _canonical_pair(n, s):
    """Reduce (n, s) by stripping trailing zeros of n while s allows."""
    if n == 0:
        return (0, 0)
    while s > 0 and n % 10 == 0:
        n //= 10
        s -= 1
    return (n, s)


def parse_exact_pair(text, seat="exact pair"):
    """Parse a decimal string to its exact canonical (n, s) pair.

    The string is data carried verbatim; its value is n / 10^s exactly.
    Accepts an optional leading '-', digits, and at most one '.'.
    Returns (n, s) with s the count of digits after the point, reduced
    by the canonical rule. Raises ExactnessError on any other dress.
    """
    _refuse_float(text, seat)
    if not isinstance(text, str):
        raise ExactnessError("%s: expected a string, got %r" % (seat, text))
    body = text
    sign = 1
    if body.startswith("-"):
        sign = -1
        body = body[1:]
    if body.count(".") > 1 or not body:
        raise ExactnessError("%s: %r is not a decimal string" % (seat, text))
    if "." in body:
        whole, frac = body.split(".")
    else:
        whole, frac = body, ""
    if whole == "":
        whole = "0"
    if not whole.isdigit() or (frac and not frac.isdigit()):
        raise ExactnessError("%s: %r is not a decimal string" % (seat, text))
    digits = whole + frac
    n = sign * int(digits)
    return _canonical_pair(n, len(frac))


def format_exact_pair(pair, scale=None):
    """Format an (n, s) pair back to a decimal string, exactly.

    With scale given, the string carries exactly `scale` digits after
    the point; the pair must be expressible at that scale or the
    residual is named. Without scale, the canonical dress is used.
    """
    n, s = pair
    _refuse_float(n, "exact pair format")
    if scale is None:
        scale = s
    if scale < s:
        raise ExactnessError(
            "pair %r cannot be written at scale %d without cutting its tail"
            % (pair, scale),
            residual=pair,
        )
    scaled = n * (10 ** (scale - s))
    sign = "-" if scaled < 0 else ""
    digits = str(abs(scaled)).rjust(scale + 1, "0")
    if scale == 0:
        return sign + digits
    return sign + digits[:-scale] + "." + digits[-scale:]


def pair_to_ratio(pair):
    n, s = pair
    return Fraction(n, 10 ** s)


# ----------------------------------------------------------------- NMEA

def nmea_checksum(body):
    """The sentence's own count: XOR of every character of the body."""
    count = 0
    for ch in body:
        count ^= ord(ch)
    return count


def _checksum_hex(count):
    return "%02X" % count


def parse_nmea(sentence, seat="NMEA sentence"):
    """Parse one NMEA 0183 sentence, carried verbatim.

    Returns a dict: the verbatim string, the talker/type, the fields,
    the checksum count stated in the sentence, the checksum count
    computed over its body, and whether the two counts agree. The
    checksum is the sentence's own seat of verification: a mismatch is
    reported on the record, never repaired silently.
    """
    _refuse_float(sentence, seat)
    if not isinstance(sentence, str):
        raise ExactnessError("%s: expected a string" % seat)
    text = sentence.strip("\r\n")
    if not text.startswith("$") or "*" not in text:
        raise ExactnessError("%s: %r is not an NMEA sentence" % (seat, sentence))
    body, _, stated = text[1:].partition("*")
    stated = stated.strip()
    if len(stated) != 2 or any(c not in "0123456789ABCDEFabcdef" for c in stated):
        raise ExactnessError("%s: checksum field %r is not two hex digits"
                             % (seat, stated))
    computed = nmea_checksum(body)
    fields = body.split(",")
    head = fields[0]
    return {
        "verbatim": sentence,
        "body": body,
        "talker": head[:2],
        "type": head[2:],
        "fields": fields,
        "checksum_stated": int(stated, 16),
        "checksum_computed": computed,
        "checksum_agrees": int(stated, 16) == computed,
    }


def coord_field_to_ratio(field, hemisphere, is_latitude, seat="NMEA coordinate"):
    """Parse an NMEA coordinate field to an exact ratio of degrees.

    Latitude fields are ddmm.mmmm (two degree digits), longitude fields
    dddmm.mmmm (three). The minutes part is parsed as an exact pair, so
    the ratio is degrees + minutes/60 with no float anywhere on the path.
    Returns (ratio, minutes_pair, degrees_count).
    """
    _refuse_float(field, seat)
    deg_digits = 2 if is_latitude else 3
    if len(field) <= deg_digits:
        raise ExactnessError("%s: field %r too short" % (seat, field))
    deg_text, min_text = field[:deg_digits], field[deg_digits:]
    if not deg_text.isdigit():
        raise ExactnessError("%s: degrees %r are not a count" % (seat, deg_text))
    degrees = int(deg_text)
    minutes_pair = parse_exact_pair(min_text, seat)
    ratio = Fraction(degrees) + pair_to_ratio(minutes_pair) / 60
    if hemisphere in ("S", "W"):
        ratio = -ratio
    elif hemisphere not in ("N", "E"):
        raise ExactnessError("%s: hemisphere %r is not a seat" % (seat, hemisphere))
    return ratio, minutes_pair, degrees


def ratio_to_coord_field(ratio, is_latitude, minutes_scale, seat="NMEA coordinate"):
    """The inverse: an exact ratio of degrees back to an NMEA field.

    Minutes are written at `minutes_scale` digits after the point; the
    ratio must land exactly on that grid or the residual is named.
    Returns (field, hemisphere).
    """
    _refuse_float(ratio, seat)
    ratio = Fraction(ratio)
    hemisphere = ("N" if ratio >= 0 else "S") if is_latitude else (
        "E" if ratio >= 0 else "W")
    total_minutes = abs(ratio) * 60
    degrees = total_minutes.numerator // (total_minutes.denominator * 60)
    minutes = total_minutes - degrees * 60
    scaled = minutes * (10 ** minutes_scale)
    if scaled.denominator != 1:
        raise ExactnessError(
            "%s: ratio %s does not land on the %d-digit minutes grid"
            % (seat, ratio, minutes_scale),
            residual=scaled - (scaled.numerator // scaled.denominator),
        )
    min_count = scaled.numerator
    min_whole, min_frac = divmod(min_count, 10 ** minutes_scale)
    deg_text = ("%02d" if is_latitude else "%03d") % degrees
    field = "%s%02d.%0*d" % (deg_text, min_whole, minutes_scale, min_frac)
    return field, hemisphere


# Field seats per sentence type: (index of latitude, of its hemisphere,
# index of longitude, of its hemisphere).
_COORD_SEATS = {
    "GGA": (2, 3, 4, 5),
    "RMC": (3, 4, 5, 6),
}


def rebuild_sentence(parsed, seat="NMEA rebuild"):
    """Rebuild a GGA/RMC sentence from its parsed record.

    Coordinate fields are rebuilt through the exact inverse at the
    scale the original field carried; every other field rides verbatim;
    the checksum is recomputed as a count and written in hex.
    """
    fields = list(parsed["fields"])
    seats = _COORD_SEATS.get(parsed["type"])
    if seats is None:
        raise ExactnessError("%s: sentence type %r has no coordinate seats here"
                             % (seat, parsed["type"]))
    lat_i, lat_h, lon_i, lon_h = seats
    for idx, hemi_idx, is_lat in ((lat_i, lat_h, True), (lon_i, lon_h, False)):
        original = fields[idx]
        dot = original.find(".")
        scale = len(original) - dot - 1 if dot >= 0 else 0
        ratio, _, _ = coord_field_to_ratio(original, fields[hemi_idx], is_lat)
        field, _ = ratio_to_coord_field(ratio, is_lat, scale)
        fields[idx] = field
    body = ",".join(fields)
    return "$" + body + "*" + _checksum_hex(nmea_checksum(body))


def sentence_round_trip(sentence):
    """Parse, rebuild, compare against the verbatim string.

    Returns (rebuilt, residual): residual is 0 when the rebuilt string
    is the verbatim string character for character, else the count of
    differing positions plus the length difference.
    """
    parsed = parse_nmea(sentence)
    rebuilt = rebuild_sentence(parsed)
    original = sentence.strip("\r\n")
    if rebuilt == original:
        return rebuilt, 0
    diff = sum(1 for a, b in zip(rebuilt, original) if a != b)
    diff += abs(len(rebuilt) - len(original))
    return rebuilt, diff


# ------------------------------------------------------------------ NTP

NTP_FRACTION_DENOMINATOR = 2 ** 32
NTP_SECONDS_MODULUS = 2 ** 32


def ntp_to_ratio(seconds_count, fraction_count, era=0, seat="NTP timestamp"):
    """The 64-bit fixed-point timestamp as an exact ratio of seconds.

    seconds_count and fraction_count are the two integer counts the
    protocol itself carries; era is the integer count of 2^32-second
    wraps. The ratio is (era * 2^32 + seconds) + fraction / 2^32.
    """
    for value in (seconds_count, fraction_count, era):
        _refuse_float(value, seat)
    if not (0 <= seconds_count < NTP_SECONDS_MODULUS):
        raise ExactnessError("%s: seconds count %r outside its field"
                             % (seat, seconds_count))
    if not (0 <= fraction_count < NTP_FRACTION_DENOMINATOR):
        raise ExactnessError("%s: fraction count %r outside its field"
                             % (seat, fraction_count))
    whole = era * NTP_SECONDS_MODULUS + seconds_count
    return Fraction(whole) + Fraction(fraction_count, NTP_FRACTION_DENOMINATOR)


def ntp_from_ratio(ratio, seat="NTP timestamp"):
    """The inverse: an exact ratio of seconds to the two counts + era.

    The ratio's fractional part must land exactly on the 2^32 grid; a
    finer tail is refused with its residual named — that tail, carried
    in float dress, is precisely the part that silently becomes metres
    of position at the GPS seat.
    """
    _refuse_float(ratio, seat)
    ratio = Fraction(ratio)
    whole = ratio.numerator // ratio.denominator
    frac = ratio - whole
    scaled = frac * NTP_FRACTION_DENOMINATOR
    if scaled.denominator != 1:
        raise ExactnessError(
            "%s: ratio %s carries a tail finer than the 2^32 fraction grid"
            % (seat, ratio),
            residual=frac - Fraction(scaled.numerator // scaled.denominator,
                                     NTP_FRACTION_DENOMINATOR),
        )
    era, seconds_count = divmod(whole, NTP_SECONDS_MODULUS)
    return seconds_count, scaled.numerator, era


# ------------------------------------------------------------------ TCP

TCP_MODULUS = 2 ** 32
TCP_HALF = 2 ** 31


def tcp_add(sequence, count, seat="TCP sequence"):
    """Advance a sequence number by an exact count, wrap counted."""
    _refuse_float(sequence, seat)
    _refuse_float(count, seat)
    return (sequence + count) % TCP_MODULUS


def tcp_distance(a, b, seat="TCP sequence"):
    """Serial distance from a to b (RFC 1982): the count of steps from
    a forward to b around the 2^32 ring, read in (-2^31, 2^31]."""
    _refuse_float(a, seat)
    _refuse_float(b, seat)
    diff = (b - a) % TCP_MODULUS
    if diff > TCP_HALF:
        diff -= TCP_MODULUS
    return diff


# ----------------------------------------------------------- merge census

def float_merge_count(exact_values):
    """Count merges: distinct exact values minus distinct binary64
    values they land on. The float conversion here is the audit's
    exhibit — the float path is measured, never trusted as a carrier.
    """
    exact = list(exact_values)
    landed = {float(v) for v in exact}
    return len(exact) - len(landed), len(landed)


def merge_census():
    """The merge census, executed whole, parameters on its face.

    Seat A — GPS-time nanosecond ticks: exact ticks of one nanosecond
    over a window of 1,000,000 ticks beginning at an epoch of
    1,700,000,000 whole seconds, each tick carried as an exact ratio of
    seconds and then read through binary64.

    Seat B — NTP fraction counts: the first 2^22 fraction counts of one
    second whose whole-seconds count is 3,900,000,000, each carried as
    the exact NTP ratio and then read through binary64 as total
    seconds.

    Seat C — fine position grid: exact positions at steps of one
    picodegree (1 / 10^12 degree) over a window of 1,000,000 steps
    beginning at 33 degrees latitude, each read through binary64.

    Seat D — the NMEA grid itself: every latitude field value at the
    receiver's own resolution (minutes to four digits after the point)
    across one full degree from 33 degrees, carried exact, read through
    binary64 as decimal degrees, and back — the count of positions the
    float path moves off their own grid seat.

    Returns a dict of counts. Re-running returns the same counts.
    """
    census = {}

    epoch = 1_700_000_000
    window = 1_000_000
    ticks = (Fraction(epoch) + Fraction(k, 10 ** 9) for k in range(window + 1))
    merges, landed = float_merge_count(ticks)
    census["gps_time_ns_ticks"] = {
        "exact_values": window + 1,
        "distinct_binary64": landed,
        "merged": merges,
    }

    whole = 3_900_000_000
    counts = 2 ** 22
    stamps = (ntp_to_ratio(whole, k) for k in range(counts))
    merges, landed = float_merge_count(stamps)
    census["ntp_fraction_counts"] = {
        "exact_values": counts,
        "distinct_binary64": landed,
        "merged": merges,
    }

    start = Fraction(33)
    steps = 1_000_000
    positions = (start + Fraction(k, 10 ** 12) for k in range(steps + 1))
    merges, landed = float_merge_count(positions)
    census["position_picodegree_grid"] = {
        "exact_values": steps + 1,
        "distinct_binary64": landed,
        "merged": merges,
    }

    positions = (start + Fraction(k, 10 ** 15) for k in range(steps + 1))
    merges, landed = float_merge_count(positions)
    census["position_femtodegree_grid"] = {
        "exact_values": steps + 1,
        "distinct_binary64": landed,
        "merged": merges,
    }

    moved = 0
    total = 0
    grid = 10 ** 4  # minutes carried to four digits after the point
    for minute_count in range(60 * grid + 1):
        minutes_pair = _canonical_pair(minute_count, 4)
        exact = Fraction(33) + pair_to_ratio(minutes_pair) / 60
        total += 1
        through_float = Fraction(float(exact))
        if through_float != exact:
            moved += 1
    census["nmea_grid_float_excursion"] = {
        "exact_values": total,
        "moved_off_exact_seat": moved,
    }

    return census
