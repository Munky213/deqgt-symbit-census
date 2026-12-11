#!/usr/bin/env python3
"""Ledger seats 31-34 -- the dated seat and the open seats, observed.

These runners do not execute a proof; they observe that the record
stands as the ledger books it: the JOSS eligibility line at its two
unmerged faces, the CI absence, the RFC 3161 live seat NOT RUN, and
the Rhind engine file NOT FOUND. An open seat observed as booked is
an OPEN verdict, not a pass and not a failure. If the world changes
-- workflows appear, the engine file enters custody -- the runner
says so, and the ledger gains a correction line.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import (ROOT, DESK, PASS, FAIL, NOT_RUNNABLE, OPEN,
                          result, run_cmd, sha256_file, module_main)

NOTARY = (DESK / "research_notes" / "lean-rfc3161-solved-2026-12-09"
          / "symbit_rfc3161_notary.py")
NOTARY_SHA256 = ("9381bdcbca9708d84d8b992cd1937b5750f5b00f47a4ddee46da9cd8"
                 "cce15f2e")


def _joss():
    seat = "31 joss eligibility line (dated seat)"
    readme = (ROOT / "README.md").read_text()
    ok = "stands public from 2026-11-12" in readme
    return result(
        seat,
        "repository face carries the first-public date 2026-11-12" if ok
        else "first-public statement not found on the repository face",
        "first public 2026-11-12; six months complete 2027-05-12 (desk "
        "face) / 2027-05-13 (audit face), unmerged",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
        "the root-commit measurement stands in the audit benchmark record",
    )


def _ci():
    seat = "32 ci workflows"
    wf = ROOT / ".github" / "workflows"
    if wf.is_dir() and any(wf.iterdir()):
        return result(seat, "workflows directory present: %s"
                      % ", ".join(p.name for p in wf.iterdir()),
                      "as booked: NOT FOUND", "0:1", PASS,
                      "the world changed; the ledger gains a correction line")
    return result(
        seat, "no workflows directory in this tree, as booked",
        "as booked: NOT FOUND in the repository as it stands",
        "—", OPEN,
        "the proofs/ system is the desk-side seat until workflows are added",
    )


def _rfc3161():
    seat = "33 rfc 3161 live timestamp"
    if not NOTARY.exists():
        return result(seat, "solved notary absent at its desk seat",
                      "solved notary digest verified", "—", NOT_RUNNABLE,
                      "custody seat stands on the author's desk only")
    got = sha256_file(NOTARY)
    if got != NOTARY_SHA256:
        return result(seat, "solved notary digest MISMATCH",
                      "solved notary digest verified", "1:1", FAIL,
                      "custody digest mismatch against the ledger")
    return result(
        seat,
        "solved notary digest verified; live dispatch NOT RUN, as booked",
        "offline seat stands (69:1-byte .tsq); live seat OPEN",
        "—", OPEN,
        "one live attempt timed out at the response read and was not retried",
    )


def _rhind():
    seat = "34 rhind engine revision"
    code, out = run_cmd(
        ["find", DESK / "research_notes", DESK / "user" / "files",
         str(ROOT), "-name", "rhind_symbit_conservation_engine.py",
         "-print"],
        timeout=300)
    found = [ln for ln in out.splitlines() if ln.strip().endswith(".py")]
    if found:
        return result(seat, "the engine file stands in custody: %s"
                      % found[0],
                      "as booked: NOT FOUND in desk custody", "0:1", PASS,
                      "the world changed; the prepared patch can now be "
                      "struck as a new revision")
    return result(
        seat, "the engine file is NOT FOUND in desk custody, as booked",
        "as booked: NOT FOUND; patch instructions prepared",
        "—", OPEN,
        "no revision can be struck against an absent file",
    )


def run():
    return [_joss(), _ci(), _rfc3161(), _rhind()]


if __name__ == "__main__":
    module_main(run())
