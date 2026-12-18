"""Replay published measurement files preserved in the DEQGT audit archive."""

import argparse
from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from itertools import accumulate, groupby, pairwise
from pathlib import Path
import platform
import re
from zipfile import ZipFile


SILICON = "inputs/silicon-fig1d.txt"
CALIBRATION = "inputs/freise-energy-calibration.txt"
INPUT_DIGESTS = {
    SILICON: "c14769794ebdfdb611eff317234db03b317c56b1bf9d500b016e7b510d4786e8",
    CALIBRATION: "a604d5f9176e43a1764e71ef1235d67cae7e8440fd29fccef0031e682d151289",
}
TOKEN = re.compile(rb"([+-]?)([0-9]+)(?:\.([0-9]+))?([Ee][+-]?[0-9]+)?")
TIME_SCALE = 100_000
CURRENT_SCALE = 10**13
BAND_WIDTHS = (3_000, 4_500, 6_000)
MIN_PLATEAU_SAMPLES = 5


@dataclass(frozen=True)
class RecordedNumber:
    coefficient: int
    scale_power: int
    sign: bytes
    whole_width: int
    fraction_width: int
    exponent_text: bytes

    @classmethod
    def parse(cls, token):
        match = TOKEN.fullmatch(token)
        if match is None:
            raise ValueError(f"Unsupported source numeric token {token!r}")
        sign, whole, fraction, exponent = match.groups()
        fraction = fraction or b""
        exponent = exponent or b""
        scale_power = len(fraction) - (int(exponent[1:]) if exponent else 0)
        return cls(int(sign + whole + fraction), scale_power, sign,
                   len(whole), len(fraction), exponent)

    def scaled(self, power):
        if power < self.scale_power:
            raise ValueError("Requested scale would omit source precision")
        return self.coefficient * 10**(power - self.scale_power)

    def spell(self, coefficient):
        width = self.whole_width + self.fraction_width
        digits = str(abs(coefficient)).zfill(width).encode("ascii")
        sign = self.sign
        if coefficient < 0:
            sign = b"-"
        elif coefficient > 0:
            sign = sign.lstrip(b"-")
        point = b"." if self.fraction_width else b""
        return (sign + digits[:self.whole_width] + point
                + digits[self.whole_width:] + self.exponent_text)

    def ratio(self):
        power = max(self.scale_power, 0)
        return f"{self.scaled(power)}:{10**power}"


def recover_table(data):
    header, *lines = data.splitlines(keepends=True)
    bodies = [line.rstrip(b"\r\n") for line in lines]
    endings = [line[len(body):] for line, body in zip(lines, bodies, strict=True)]
    records = [tuple(RecordedNumber.parse(cell) for cell in body.split(b"\t")) for body in bodies]
    if any(len(record) != 2 for record in records):
        raise ValueError("Expected two numeric fields in each source row")

    recovered_columns = []
    for column in zip(*records, strict=True):
        start = column[0].coefficient
        steps = [after.coefficient - before.coefficient for before, after in pairwise(column)]
        final = start + sum(steps)
        backward = list(accumulate((-step for step in reversed(steps)), initial=final))
        recovered_columns.append(reversed(backward))

    spelling = [header]
    recovered_rows = zip(*recovered_columns, strict=True)
    for record, coefficients, ending in zip(records, recovered_rows, endings, strict=True):
        words = [number.spell(value) for number, value in zip(record, coefficients, strict=True)]
        spelling.append(b"\t".join(words) + ending)
    if b"".join(spelling) != data:
        raise ValueError("Exact source-byte recovery failed")
    return records


@dataclass(frozen=True)
class BandRun:
    center: int | None
    first: int
    last: int

    @property
    def samples(self):
        return self.last - self.first + 1


def band_returns(current, lower, upper, width):
    def band(sample):
        if abs(sample[1] - lower) <= width:
            return lower
        if abs(sample[1] - upper) <= width:
            return upper
        return None

    runs = []
    for center, group in groupby(enumerate(current, 1), key=band):
        indices = [index for index, _ in group]
        runs.append(BandRun(center, indices[0], indices[-1]))

    returns = {}
    for before, high, after in zip(runs, runs[1:], runs[2:]):
        plateaus = (before, high, after)
        if (tuple(run.center for run in plateaus) == (lower, upper, lower)
                and min(run.samples for run in plateaus) >= MIN_PLATEAU_SAMPLES):
            returns[(high.first, after.first)] = plateaus
    return returns


def audit_silicon(records):
    times = [time.scaled(5) for time, _ in records]
    current = [value.scaled(13) for _, value in records]
    if times[0] != TIME_SCALE or any(after - before != 64 for before, after in pairwise(times)):
        raise ValueError("Recorded time grid did not match the published input copy")
    print(f"Time grid PASS\t{len(times)}:{len(times)}\tstep 64:{TIME_SCALE} s")

    lower, upper = sorted(value for value, _ in Counter(current).most_common(2))
    if upper - lower <= 2 * max(BAND_WIDTHS):
        raise ValueError("The configured current bands overlap")
    returns = [band_returns(current, lower, upper, width) for width in BAND_WIDTHS]
    stable = set.intersection(*(set(candidates) for candidates in returns))
    if not stable:
        raise ValueError("No current-band round trip was stable across the tested widths")
    rise, fall = min(stable)
    plateaus = returns[0][(rise, fall)]
    print(f"Current band centers A\t{lower}:{CURRENT_SCALE}\t{upper}:{CURRENT_SCALE}")
    print("Band half-widths A\t" + "\t".join(f"{width}:{CURRENT_SCALE}" for width in BAND_WIDTHS))
    print("1-indexed plateau sample ranges\t" + "\t".join(f"{run.first}-{run.last}" for run in plateaus))
    for label, right in (("Rise", rise), ("Fall", fall)):
        left = right - 1
        print(f"{label} sample bracket\t{left}-{right}\t"
              f"{times[left - 1]}:{TIME_SCALE} to {times[right - 1]}:{TIME_SCALE} s\t"
              f"{current[left - 1]}:{CURRENT_SCALE} to {current[right - 1]}:{CURRENT_SCALE} A")

    first, last = rise - 2, fall - 1
    steps = [after - before for before, after in pairwise(current[first:last + 1])]
    endpoint_change = current[last] - current[first]
    if sum(steps) != endpoint_change or current[last] - sum(steps) != current[first]:
        raise ValueError("Current delta inverse failed")
    print(f"Band-state return PASS\t{len(BAND_WIDTHS)}:{len(BAND_WIDTHS)} tested widths")
    print(f"Raw endpoint change A\t{endpoint_change}:{CURRENT_SCALE}\tcurrent inverse PASS")
    print("Independent bit-line charge, synchronized energy, and carrier phase\tUNVERIFIED")


def audit_calibration(records):
    voltage_power = max(voltage.scale_power for voltage, _ in records)
    energy_power = max(energy.scale_power for _, energy in records)
    check_count = 0
    for (v_before, e_before), (v_after, e_after) in pairwise(records):
        if (v_after.scaled(voltage_power) >= v_before.scaled(voltage_power)
                or e_after.scaled(energy_power) <= e_before.scaled(energy_power)):
            raise ValueError("Recorded gate voltage and relative energy order changed")
        check_count += 1
    print(f"Gate-voltage decreases as relative energy increases PASS\t{check_count}:{check_count}")
    for voltage, energy in records:
        print(f"Calibration row\t{voltage.ratio()} V\t{energy.ratio()} eV relative")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="DEQGT_Modular_Electron_Audit.zip")
    args = parser.parse_args()
    print(f"Runtime\t{platform.python_implementation()} {platform.python_version()}\t"
          f"{platform.system()} {platform.machine()}")
    print(f"Archive SHA-256\t{sha256(args.archive.read_bytes()).hexdigest()}")
    print(f"Runner SHA-256\t{sha256(Path(__file__).read_bytes()).hexdigest()}")
    with ZipFile(args.archive) as archive:
        for name, check in ((SILICON, audit_silicon), (CALIBRATION, audit_calibration)):
            original = archive.read(name)
            digest = sha256(original).hexdigest()
            if digest != INPUT_DIGESTS[name]:
                raise ValueError(f"Source SHA-256 mismatch for {name}")
            records = recover_table(original)
            print(f"Source SHA-256\t{name}\t{digest}")
            print(f"Numeric field and byte inverse PASS\t{2 * len(records)}:{2 * len(records)} fields\t"
                  f"{len(original)}:{len(original)} bytes")
            check(records)


if __name__ == "__main__":
    main()
