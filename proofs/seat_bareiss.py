#!/usr/bin/env python3
"""Ledger seats 4 and 5 -- the Bareiss stress, corrected and as-printed.

Both harnesses PRINT their failures and exit zero either way -- the
exact defect class the ChatGPT audit named and this system exists to
kill. These runners therefore never trust the harness exit code:
they parse the printed counts and assert on them here.

Seat 4: framework_corrected/fixed_bareiss_stress.py must print
908 pass, 0 fail.
Seat 5: framework_benchmark/bench_bareiss_stress.py, run over the
hand-in code as printed (staged at the path the harness reads), must
print 829 pass, 79 fail, all 79 sign-only -- the preserved historical
seat, reproduced, not erased.
"""
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import ROOT, PASS, FAIL, result, run_cmd, module_main


def _parse(out):
    m = re.search(r"(\d+) pass, (\d+) fail, (\d+) total", out)
    if not m:
        return None
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def run():
    results = []

    code, out = run_cmd(
        [sys.executable, ROOT / "framework_corrected" / "fixed_bareiss_stress.py"],
        cwd=ROOT, timeout=900)
    got = _parse(out)
    ok = got == (908, 0, 908)
    results.append(result(
        "4 corrected Bareiss stress",
        "%s pass, %s fail, %s total" % got if got else "no count printed",
        "908 pass, 0 fail, 908 total",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
        "harness prints and exits zero regardless; the count is asserted here",
    ))

    handin = ROOT / "framework_benchmark" / "handin_python_as_printed.py"
    stage = Path("/tmp/handin_code.py")
    shutil.copyfile(handin, stage)
    code, out = run_cmd(
        [sys.executable, ROOT / "framework_benchmark" / "bench_bareiss_stress.py"],
        cwd=ROOT, timeout=900)
    got = _parse(out)
    sign = re.search(r"exactly the negative of the true determinant: (\d+) of (\d+)",
                     out)
    sign_ok = bool(sign) and sign.group(1) == sign.group(2) == "79"
    ok = got == (829, 79, 908) and sign_ok
    if got and sign:
        executed = ("%d pass, %d fail, %d total; sign-only %s of %s"
                    % (got[0], got[1], got[2], sign.group(1), sign.group(2)))
    elif got:
        executed = "%d pass, %d fail, %d total; sign-only line absent" % got
    else:
        executed = "no count printed"
    results.append(result(
        "5 as-printed Bareiss seat (preserved)",
        executed,
        "829 pass, 79 fail, 908 total; sign-only 79 of 79",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
        "the historical failure seat, reproduced whole; nothing erased",
    ))
    return results


if __name__ == "__main__":
    module_main(run())
