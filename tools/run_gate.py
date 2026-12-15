#!/usr/bin/env python3
"""The exact checker gate -- one entry point over this repository's
existing exact checkers.

The gate WRAPS the checkers. It edits no checker, re-implements no
check, and alters no checker's output: every seat below is an existing
checker invoked exactly as it stands, and the count and verdict the
gate reports are read from that checker's own printed output,
byte for byte its own words.

Why this gate exists, in the repository's own terms: the ChatGPT
independent audit found standalone checkers in this tree that PRINT
their failures and exit zero either way. A printed failure that no
process asserts is a silent loss. The proof observable system
(proofs/run_all_proofs.py) already asserts those counts desk-side;
this gate is the same law at the repository's front door, so the
assertion runs on every push and every pull request.

Seats whose checker prints no exit assertion (the gnomon execution,
both Bareiss harnesses, the reversible-automaton harness, the modular
lane census) are asserted HERE, from their printed counts -- the
counts themselves are never recomputed by the gate.

The as-printed Bareiss seat is a preserved historical seat: the
hand-in code as printed fails 79:1 of 908:1 cases, every one
sign-only, and that failure face is the record. The seat passes when
the printed counts equal the preserved face, exactly as
proofs/seat_bareiss.py asserts. Nothing is erased.

Verdicts: PASS / FAIL / NOT FOUND (the checker file itself is absent
from this tree) / ERROR (the checker crashed, timed out, or printed
no countable verdict). The gate exits 1:1 when any seat is FAIL,
NOT FOUND, or ERROR, and 0:1 only when every seat passes.

Usage:  python3 tools/run_gate.py        (from anywhere)
Stdlib only. Integers and ratios only.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PASS = "PASS"
FAIL = "FAIL"
NOT_FOUND = "NOT FOUND"
ERROR = "ERROR"


def run_cmd(args, cwd, timeout):
    try:
        p = subprocess.run([str(a) for a in args], cwd=str(cwd),
                           capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except subprocess.TimeoutExpired:
        return -1, "TIMEOUT after %d seconds" % timeout
    except FileNotFoundError as e:
        return -2, "NOT FOUND: %s" % e


def seat(name, count, verdict, evidence):
    return {"seat": name, "count": count, "verdict": verdict,
            "evidence": evidence}


# ---------------------------------------------------------------- seats

def seat_gnomon():
    name = "gnomon founding execution (gnomon/desk_execution.py)"
    code, out = run_cmd([sys.executable, ROOT / "gnomon" / "desk_execution.py"],
                        cwd=ROOT, timeout=300)
    cases = re.findall(r"(\d+):(\d+) PASS", out)
    overall = re.search(r"^OVERALL.*PASS", out, re.M)
    if code != 0:
        return seat(name, "checker exited %d" % code, ERROR,
                    "the checker's own asserts stopped the run")
    if not overall:
        return seat(name, "no OVERALL PASS line printed", FAIL,
                    "the checker printed no overall verdict")
    count = "case counts " + ", ".join("%s:%s" % c for c in cases)
    return seat(name, count, PASS, "OVERALL PASS, printed by the checker")


def _bareiss_counts(out):
    m = re.search(r"(\d+) pass, (\d+) fail, (\d+) total", out)
    if not m:
        return None
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def seat_bareiss_corrected():
    name = "corrected Bareiss stress (framework_corrected/fixed_bareiss_stress.py)"
    code, out = run_cmd(
        [sys.executable, ROOT / "framework_corrected" / "fixed_bareiss_stress.py"],
        cwd=ROOT, timeout=900)
    got = _bareiss_counts(out)
    if got is None:
        return seat(name, "no count printed", ERROR,
                    "the harness printed no countable verdict")
    p, f, t = got
    return seat(name, "%d:%d pass, %d:1 fail" % (p, t, f),
                PASS if f == 0 else FAIL,
                "printed by the harness, which exits zero either way; "
                "the count is asserted here")


def seat_bareiss_as_printed():
    name = "as-printed Bareiss stress, preserved (framework_benchmark/bench_bareiss_stress.py)"
    # The harness reads the hand-in code from this fixed path; the
    # staging below is the repository's own seat runner's staging
    # (proofs/seat_bareiss.py), unchanged.
    shutil.copyfile(ROOT / "framework_benchmark" / "handin_python_as_printed.py",
                    "/tmp/handin_code.py")
    code, out = run_cmd(
        [sys.executable, ROOT / "framework_benchmark" / "bench_bareiss_stress.py"],
        cwd=ROOT, timeout=900)
    got = _bareiss_counts(out)
    sign = re.search(r"exactly the negative of the true determinant: (\d+) of (\d+)", out)
    if got is None:
        return seat(name, "no count printed", ERROR,
                    "the harness printed no countable verdict")
    p, f, t = got
    sign_ok = bool(sign) and sign.group(1) == sign.group(2) == "79"
    ok = got == (829, 79, 908) and sign_ok
    return seat(name,
                "%d:%d pass, %d:1 fail, sign-only %s of %s"
                % (p, t, f, sign.group(1) if sign else "—",
                   sign.group(2) if sign else "—"),
                PASS if ok else FAIL,
                "the preserved historical face is 829:908 pass, 79:1 fail, "
                "sign-only 79 of 79; the seat passes on that face, "
                "reproduced whole")


def seat_ca():
    name = "reversible automaton (framework_corrected/fixed_ca_check.py)"
    code, out = run_cmd(
        [sys.executable, ROOT / "framework_corrected" / "fixed_ca_check.py"],
        cwd=ROOT, timeout=600)
    lines = re.findall(
        r"bijective over 512 states: (True|False); "
        r"R\^-1\(R\(S\)\) == S for all S: (True|False); fixed points: (\d+)",
        out)
    if not lines:
        return seat(name, "no grade lines printed", ERROR,
                    "the harness printed no countable verdict")
    fixed = [int(x[2]) for x in lines]
    ok = (len(lines) == 3
          and all(b == "True" and r == "True" for b, r, _ in lines)
          and fixed == [64, 64, 8])
    return seat(name,
                "3:1 step forms over 512:512 states; fixed points "
                "64:512, 64:512, 8:512" if ok else
                "grade lines parsed: %s" % (lines,),
                PASS if ok else FAIL,
                "the harness discards its own booleans; the printed "
                "grade lines are asserted here")


def seat_modular_lane():
    name = "modular lane proof census (framework_corrected/test_modular_bareiss.py)"
    harness = ROOT / "framework_corrected" / "test_modular_bareiss.py"
    if not harness.exists():
        return seat(name, "checker absent from this tree", NOT_FOUND,
                    "the harness stands in the OAERT solve record and "
                    "the desk staging tree; it has never been committed "
                    "to this repository")
    code, out = run_cmd([sys.executable, harness],
                        cwd=ROOT / "framework_corrected", timeout=1200)
    total = re.search(r"TOTAL modular lane proof census: (\d+):(\d+) exact", out)
    census_ok = "927:927" in out
    if not total:
        return seat(name, "no total printed", ERROR,
                    "the harness printed no countable verdict")
    ok = total.group(1) == total.group(2) == "1333" and census_ok
    return seat(name, "%s:%s exact; widened census 927:927 %s"
                % (total.group(1), total.group(2),
                   "in agreement" if census_ok else "absent"),
                PASS if ok else FAIL,
                "printed by the harness, which exits zero either way; "
                "the totals are asserted here")


def _unittest_seat(name, cwd, discover_args, timeout=600):
    code, out = run_cmd([sys.executable, "-m", "unittest"] + discover_args,
                        cwd=cwd, timeout=timeout)
    m = re.search(r"Ran (\d+) tests", out)
    if not m:
        return seat(name, "no test count printed", ERROR,
                    "the suite printed no countable verdict")
    ran = int(m.group(1))
    ok = code == 0 and "\nOK" in out
    return seat(name, "%d:1 tests ran, %s" % (ran, "OK" if ok else "not OK"),
                PASS if ok else FAIL,
                "the suite's own exit code and printed verdict, "
                "reported as printed")


def seat_native_suite():
    return _unittest_seat(
        "native macro-wrapper suite (unittest, native_harness/working/"
        "DEQGT_Symbit_Macro_Wrapper_v1/tests)",
        ROOT / "native_harness" / "working" / "DEQGT_Symbit_Macro_Wrapper_v1",
        ["discover", "-s", "tests"])


def seat_finite_assistant():
    return _unittest_seat(
        "finite assistant suite (unittest, finite_assistant)",
        ROOT, ["discover", "-s", "finite_assistant"])


def seat_verify_manifest():
    name = ("wrapper manifest audit (native_harness/working/"
            "DEQGT_Symbit_Macro_Wrapper_v1/verify_manifest.py)")
    wrapper = (ROOT / "native_harness" / "working"
               / "DEQGT_Symbit_Macro_Wrapper_v1")
    code, out = run_cmd([sys.executable, wrapper / "verify_manifest.py"],
                        cwd=wrapper, timeout=300)
    m = re.search(r"PASS: verified (\d+) SHA-256 files", out)
    if m:
        return seat(name, "%s:1 files verified" % m.group(1), PASS,
                    "the checker's own printed verdict; it asserts its "
                    "own exit code")
    bad = re.findall(r"^\d+: .*", out, re.M)
    return seat(name, "mismatch lines: %s" % ("; ".join(bad) if bad
                                              else "none printed"),
                FAIL if code != 0 else ERROR,
                "the checker's own printed verdict; it asserts its "
                "own exit code")


def seat_proof_system():
    name = "proof observable system (proofs/run_all_proofs.py)"
    code, out = run_cmd([sys.executable, ROOT / "proofs" / "run_all_proofs.py"],
                        cwd=ROOT, timeout=1800)
    m = re.search(
        r"seats observed: (\d+):1 \| PASS (\d+):1 \| FAIL (\d+):1 \| "
        r"NOT RUNNABLE HERE (\d+):1 \| OPEN (\d+):1", out)
    v = re.search(r"SUITE VERDICT: (\w+)", out)
    if not m or not v:
        return seat(name, "no suite summary printed", ERROR,
                    "the runner printed no countable verdict")
    count = ("%s:1 seats observed (PASS %s:1, FAIL %s:1, "
             "NOT RUNNABLE HERE %s:1, OPEN %s:1)"
             % (m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)))
    ok = v.group(1) == "PASS" and code == 0
    return seat(name, count, PASS if ok else FAIL,
                "the suite's own verdict, asserted by its own runner; "
                "its per-seat table is the evidence")


SEATS = [seat_gnomon, seat_bareiss_corrected, seat_bareiss_as_printed,
         seat_ca, seat_modular_lane, seat_native_suite,
         seat_finite_assistant, seat_verify_manifest, seat_proof_system]


def main():
    results = []
    for fn in SEATS:
        try:
            results.append(fn())
        except Exception as e:  # a crashed seat is a FAIL, never silent
            results.append(seat(fn.__name__, "gate-side exception", ERROR,
                                repr(e)))
    print("=" * 78)
    print("SYMBIT EXACT CHECKER GATE -- seat by seat, from the checkers' "
          "own printed counts")
    print("=" * 78)
    for i, r in enumerate(results, 1):
        print("%d %-58s %s" % (i, r["seat"][:58], r["verdict"]))
        print("    count: %s" % r["count"])
        print("    evidence: %s" % r["evidence"])
    bad = [r for r in results if r["verdict"] != PASS]
    print("-" * 78)
    print("seats: %d:1 | PASS %d:1 | not passing %d:1"
          % (len(results), len(results) - len(bad), len(bad)))
    print("GATE VERDICT: %s" % (PASS if not bad else FAIL))
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
