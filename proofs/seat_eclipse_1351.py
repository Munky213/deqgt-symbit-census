"""Seat 35. Offline regression on derived differences and reversible calendar positions."""
from proof_common import FAIL, PASS, ROOT, module_main, result, sha256_file

DATA = ROOT / "proofs" / "eclipse_1351"
DIGEST = "c321c8e6581426ce69ca6a81703ed87b4cb4ff3ab219ec594c6869cefbe4643e"
FIGURE = "52cd434c70a9e6adfac666e8cb641853466ffd0156e9d745059abe17ca1e38b2"


def observe():
    path = DATA / "residuals.tsv"
    if sha256_file(path) != DIGEST or sha256_file(DATA / "Eclipse_1351_Review.png") != FIGURE:
        raise ValueError("evidence digest mismatch")
    rows = [s.split() for s in path.read_text().splitlines()[1:]]
    if [key for key, _ in rows] != [f"{i:05d}" for i in range(7863, 8500)]:
        raise ValueError("catalog sequence mismatch")
    seconds = [int(s) for _, s in rows]
    counts = tuple(sum(abs(x) <= limit for x in seconds)
                   for limit in (300, 600, 900, 1200, 3600))
    # Decode the phase triple by congruences, within a single round.
    recovered = 0
    for k in range(18980):
        n, s, a = k % 13 + 1, k % 20 + 1, (k + 97) % 365 + 1
        ritual = (40 * (n - 1) - 39 * (s - 1)) % 260
        # 260 = 5*52, and 52*66 = 1 mod 73.
        cycles = ((a - 1 - 97 - ritual) // 5 * 66) % 73
        recovered += ritual + 260 * cycles == k
    return (recovered, counts, min(seconds), max(seconds),
            sorted(map(abs, seconds))[318], seconds[7979 - 7863])


def run():
    expected = (18980, (220, 380, 604, 637, 637), -1034, 1063, 513, -90)
    try:
        got = observe()
    except (OSError, ValueError, IndexError) as exc:
        got = str(exc)
    ok = got == expected
    return [result("35 eclipse timing and calendar offsets", str(got), str(expected),
                   "0:1" if ok else "1:1", PASS if ok else FAIL,
                   "Offsets, tolerance counts, min/max, median absolute, 07979 seconds. "
                   "Offline regression only. See eclipse_1351 for catalog replay.")]


if __name__ == "__main__":
    module_main(run())
