"""
Demo + verification for the Finite Assistant.
Three cases: the loop case (hysteresis is memory, counted), the ledger
case (the finite demon pays for every act), the refusal case (what the
module will not compute). Every assertion is exact integer or Fraction
arithmetic. Run: python3 demo_run.py
"""
import sys
from fractions import Fraction
sys.path.insert(0, __file__.rsplit("/", 1)[0])  # this file's own folder
from finite_assistant import (Cell, DemonLedger, IntakeRefusal, M1, R,
                              UnpricedAct, assistant_cycle, dress)

print("=" * 72)
print("CASE A -- THE LOOP CASE: one temperature, two states, history decides")
print("=" * 72)
heated = Cell(300)
heated.set_temperature(360)   # through the heating seat, 341:1 K
heated.set_temperature(338)   # back inside the loop
cooled = Cell(360, phase=R)
cooled.set_temperature(300)   # through the cooling seat, 335:1 K
cooled.set_temperature(338)   # up inside the loop
print("both cells stand at 338:1 K, inside the 6:1 K loop:")
print("  the heated cell holds phase %s -- it remembers heating" % heated.phase)
print("  the cooled cell holds phase %s -- it remembers cooling" % cooled.phase)
assert heated.phase == R and cooled.phase == M1
assert heated.temperature == cooled.temperature == 338
print("memory is the gap between the seats, and the history is counted:")
print("  heated history: %s" % (heated.history_count(),))
print("  cooled history: %s" % (cooled.history_count(),))
cell = Cell(300)
for _ in range(3):
    assert cell.run_cycle(360, 300) == 0
counts = cell.history_count()
print("three full cycles: residual 0:1 each; switches %d up, %d down; "
      "phase home at %s" % (counts["up_switches"], counts["down_switches"],
                            cell.phase))
assert (counts["up_switches"], counts["down_switches"]) == (3, 3)

print()
print("=" * 72)
print("CASE B -- THE LEDGER CASE: the finite demon pays for every act")
print("=" * 72)
cell = Cell(300)
ledger = DemonLedger()
ledger.post_act("observe the cell", bits=1, kind=DemonLedger.OBSERVE)
ledger.post_act("sort metal from insulator", bits=1, kind=DemonLedger.SORT)
residual = assistant_cycle(cell, ledger, 360, 300)
audit = ledger.audit()
print("one assistant cycle ran at residual %s; both memory resets booked"
      % dress(residual))
print("ledger audit: residual %s bits over %d acts; faux-erased %d bits"
      % (dress(audit["residual_bits"]), audit["totals"]["acts"],
         audit["totals"]["faux_erase_bits"]))
lo, hi = audit["price_enclosure"]
print("Landauer price of the two resets, exact enclosure in joules:")
print("  lower %s" % dress(lo))
print("  upper %s" % dress(hi))
assert audit["residual_bits"] == 0 and audit["stands"]
assert Fraction(0) < lo < hi
print(ledger.record_text())

print()
print("=" * 72)
print("CASE C -- THE REFUSAL CASE: what the assistant will not compute")
print("=" * 72)
try:
    Cell(300).set_temperature(341.15)
    raise SystemExit("a float was admitted -- the intake gate failed")
except IntakeRefusal as refusal:
    print("a float temperature: refused at intake -- %s" % refusal)
try:
    ledger.post_act("sort for free")
    raise SystemExit("an unpriced act was booked -- the ledger gate failed")
except UnpricedAct as refusal:
    print("an unpriced sort: refused by the ledger -- %s" % refusal)
staged = Cell(300)
staged.set_temperature("341.15")  # decimal dress, staged as the pair (34115, 2)
print("the same count in decimal dress: staged as the exact pair "
      "34115 : 10^2, admitted, and the cell switched at the seat it crossed")
assert staged.phase == R

print()
print("ALL CASES PASS -- the loop remembers, the ledger balances, "
      "the refusals stand.")
