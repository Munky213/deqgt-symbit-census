"""The Finite Assistant -- Maxwell's sorting being, made finite, in VO2.

Hans Lee Simmons's seat: vanadium dioxide is a Maxwell finite assistant.
Not the infinite demon. The infinite demon sorts forever and pays
nothing; the finite assistant sorts, gates, and remembers -- and pays
for every act, the payment carried as phase transfer to the environment
only. Conservation holds 1:1 at every gate.

This module runs the assistant as two exact machines, Python integers
and fractions.Fraction only. No float is constructed anywhere in the
computation path; a float offered at intake is refused by name, and a
decimal-dressed string is staged as its exact pair (n, s), value
n : 10^s, before it is ever computed with.

Machine one: the VO2 cell as a counted state machine. Two phases --
monoclinic M1 (insulator) below the transition, rutile R (metal) above.
The heating branch switches up at 341:1 K; the cooling branch switches
down at 335:1 K; the loop between the seats is 6:1 K wide, and that gap
is the memory: at one temperature inside the loop, two states are
possible and the counted history decides. A full thermal cycle returns
the cell to its starting phase at residual 0:1, and the path dependence
is carried as counted state history -- branch and switch counts on the
face, never hidden.

Machine two: the demon cost ledger. Every observation and sorting act
is priced in bits; every faux-erasure is priced at the Landauer floor,
kT ln 2 per bit at the working temperature, the price carried as an
exact rational enclosure of ln 2 (the constant is irrational; the desk
stages an enclosure with both endpoints exact, never a float). Each
debit the cell owes is met by an equal credit transferred to the
environment, so the ledger balances at residual 0:1. An act offered
without a price is refused by the ledger's own audit: no free sorting.

QC bookends. Noether: the energy ledger's conservation rides on
time-translation symmetry -- the Landauer price at a stated temperature
is the same price whenever the act is run, and the books close because
the symmetry holds. Du Chatelet: energy is priced in the square domain
where it is priced at all; the per-bit floor is a counted seat, not a
halved dress. Maric: every count exact and integer -- ratios N:D,
denominators preserved, zero decimals in this module's own voice.

Source seats: the EI ATLAS -- VO2 -- Maxwell Finite Assistant document
(Hans Lee Simmons; custody seal entry 3i-atlas-essence-2026-11-06,
chain head 897db3e1) and the desk's audited claims ledger for it.
"""

from fractions import Fraction


# ---------------------------------------------------------------------
# Refusals. A refusal is a result, ledgered in words: the act was not
# computed, and the reason rides on the face.
# ---------------------------------------------------------------------

class IntakeRefusal(Exception):
    """Raised when an input's dress is refused at intake."""


class UnpricedAct(Exception):
    """Raised when the ledger is offered an act with no price in bits."""


class CycleError(Exception):
    """Raised when a proposed thermal cycle cannot close."""


# ---------------------------------------------------------------------
# The counted seats. Every constant is an integer or an exact Fraction;
# ratios are staged as pairs and printed N:D.
# ---------------------------------------------------------------------

# The formula unit. Vanadium: 23 electrons, shells 2:8:11:2. Oxygen:
# 8 electrons, shells 2:6. The unit counts 39 electrons in the
# uncharged dress (23 + 2 x 8) and 39 in the ionic dress (the vanadium
# ion at 19, each oxygen ion at 10: 19 + 2 x 10) -- the same count in
# both dresses, as the audited ledger holds. At the ionic vanadium
# seat exactly one electron stands in 3d; that single d electron is
# the seat that pairs in M1 and releases in rutile R.
VANADIUM_ELECTRONS = 23
VANADIUM_SHELLS = (2, 8, 11, 2)
VANADIUM_ION_ELECTRONS = 19
VANADIUM_ION_3D_ELECTRONS = 1
OXYGEN_ELECTRONS = 8
OXYGEN_SHELLS = (2, 6)
OXYGEN_ION_ELECTRONS = 10
OXYGENS_PER_UNIT = 2
UNIT_ELECTRONS_UNCHARGED = VANADIUM_ELECTRONS + OXYGENS_PER_UNIT * OXYGEN_ELECTRONS
UNIT_ELECTRONS_IONIC = VANADIUM_ION_ELECTRONS + OXYGENS_PER_UNIT * OXYGEN_ION_ELECTRONS

# The transition seats, kelvin. The Celsius faces ride beside them:
# heating 68:1 C, cooling 62:1 C, the kelvin count at the desk's staged
# offset of 273:1 exactly, as the source document stages it.
KELVIN_OFFSET = 273
HEATING_SWITCH_K = 341
COOLING_SWITCH_K = 335
HEATING_SWITCH_C = HEATING_SWITCH_K - KELVIN_OFFSET   # 68
COOLING_SWITCH_C = COOLING_SWITCH_K - KELVIN_OFFSET   # 62
LOOP_WIDTH_K = HEATING_SWITCH_K - COOLING_SWITCH_K    # 6

# Resistance, insulator to metal. Two faces stand in the record -- the
# bulk crystal seat at 10^4:1 and the span's far seat at 10^5:1. Both
# are staged, unmerged, on the face.
RESISTANCE_FACES = (10 ** 4, 10 ** 5)

# Vanadium to vanadium distances, picometres, three seats, each at its
# own phase. In M1 the chain alternates: 265:1 pm at the pair, 312:1 pm
# between pairs. In rutile R the chain is uniform at 287:1 pm.
VV_PAIR_M1_PM = 265
VV_LONG_M1_PM = 312
VV_RUTILE_PM = 287

# Boltzmann's constant, the SI defining count, exact as a ratio:
# 1380649 : 10^29 joules per kelvin.
BOLTZMANN = Fraction(1380649, 10 ** 29)

# Phases.
M1 = "M1"
R = "R"


def dress(value):
    """Print an exact count in the desk's dress: N:D, always."""
    fr = Fraction(value)
    return "%d:%d" % (fr.numerator, fr.denominator)


# ---------------------------------------------------------------------
# Intake. Temperatures enter as whole kelvin counts, as ratio dress
# "N:D", as a Fraction, or as a decimal-dressed string staged as its
# exact pair. A float is refused: its value is a binary specimen, not
# the count it spells.
# ---------------------------------------------------------------------

def stage_decimal(text):
    """Stage a decimal-dressed string as its exact pair (n, s).

    The value is n : 10^s. The pair is the staging; nothing is rounded
    and nothing is floated. Returns (n, s) with s >= 0.
    """
    if not isinstance(text, str):
        raise IntakeRefusal("decimal staging takes a string, got %s"
                            % type(text).__name__)
    body = text.strip()
    sign = 1
    if body[:1] in ("+", "-"):
        if body[0] == "-":
            sign = -1
        body = body[1:]
    if body.count(".") > 1 or not body.replace(".", "").isdigit() or not body:
        raise IntakeRefusal("not a decimal-dressed count: %r" % text)
    if "." in body:
        whole, frac = body.split(".")
        s = len(frac)
        n = int(whole or "0") * 10 ** s + int(frac or "0")
    else:
        s = 0
        n = int(body)
    return sign * n, s


def capture_temperature(value):
    """Capture a temperature as an exact Fraction of kelvin.

    Admitted: int, Fraction, ratio dress "N:D", decimal dress staged
    as an exact pair. Refused: float (a binary specimen, not a count),
    bool, and every other dress.
    """
    if isinstance(value, bool):
        raise IntakeRefusal("a boolean is not a temperature")
    if isinstance(value, float):
        raise IntakeRefusal(
            "float intake refused: the float is a binary specimen, not "
            "the count it spells; stage the count as a pair or a ratio")
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, Fraction):
        return value
    if isinstance(value, str):
        body = value.strip()
        if ":" in body:
            num, _, den = body.partition(":")
            try:
                n, d = int(num), int(den)
            except ValueError:
                raise IntakeRefusal("not a ratio-dressed count: %r" % value)
            if d == 0:
                raise IntakeRefusal("a zero denominator is never computed")
            return Fraction(n, d)
        n, s = stage_decimal(body)
        return Fraction(n, 10 ** s)
    raise IntakeRefusal("temperature dress refused: %s"
                        % type(value).__name__)


def kelvin_from_celsius(value):
    """Exact celsius to kelvin at the staged offset, 273:1."""
    return capture_temperature(value) + KELVIN_OFFSET


# ---------------------------------------------------------------------
# ln 2, enclosed exactly. ln 2 is irrational, so the desk never stages
# it as a single rational. The series ln 2 = 2 x sum over k of
# (1/3)^(2k+1) : (2k+1) has positive rational terms only; a partial sum
# is an exact lower bound, and the tail is majorised by a geometric
# series of ratio 1:9, giving an exact upper bound. Both endpoints are
# Fractions; the enclosure narrows as the term count grows.
# ---------------------------------------------------------------------

def ln2_enclosure(terms=16):
    """Return (lower, upper), exact Fractions enclosing ln 2."""
    if isinstance(terms, bool) or not isinstance(terms, int) or terms < 1:
        raise IntakeRefusal("the enclosure takes a whole term count >= 1")
    x = Fraction(1, 3)
    total = Fraction(0)
    power = x                       # x^(2k+1) at step k
    for k in range(terms):
        total += power / (2 * k + 1)
        power *= x * x
    lower = 2 * total
    # The next term, doubled; each later term is below 1:9 of the one
    # before it, so the whole tail is below next x 9:8.
    next_term = 2 * power / (2 * terms + 1)
    upper = lower + next_term * Fraction(9, 8)
    return lower, upper


def landauer_price_enclosure(bits, temperature):
    """The Landauer floor for faux-erasing `bits` bits at a temperature.

    Returns (lower, upper) exact Fractions of joules: bits x k x T x
    ln 2, with ln 2 carried as its enclosure. The floor is a floor: the
    true price stands inside the enclosure, never below its lower end.
    """
    if isinstance(bits, bool) or not isinstance(bits, int):
        raise UnpricedAct("the price takes a whole bit count")
    if bits < 0:
        raise UnpricedAct("a negative bit count is not an act")
    t = capture_temperature(temperature)
    lo, hi = ln2_enclosure()
    unit = bits * BOLTZMANN * t
    return unit * lo, unit * hi


# ---------------------------------------------------------------------
# Machine one: the VO2 cell as a counted state machine.
# ---------------------------------------------------------------------

class Cell:
    """One VO2 cell: one seat, one hysteresis loop, one memory.

    State: a phase (M1 or R), the last driven temperature, and the
    counted history -- every drive recorded as (step, kind, phase
    before, phase after, temperature). The history is the memory's
    public face: path dependence is counted, never hidden.
    """

    def __init__(self, temperature, phase=M1):
        if phase not in (M1, R):
            raise IntakeRefusal("phase must be M1 or R, got %r" % (phase,))
        self.phase = phase
        self.temperature = capture_temperature(temperature)
        self.history = []
        self.up_switches = 0
        self.down_switches = 0
        self._step = 0

    def _record(self, kind, before, after, temperature):
        self._step += 1
        self.history.append((self._step, kind, before, after, temperature))

    def set_temperature(self, value):
        """Drive the cell to a temperature; the branch law decides.

        On M1, the cell switches up to R at or above 341:1 K. On R,
        the cell switches down to M1 at or below 335:1 K. Between the
        seats the phase persists -- that persistence is the memory.
        Returns the phase after the drive.
        """
        t = capture_temperature(value)
        before = self.phase
        if before == M1 and t >= HEATING_SWITCH_K:
            self.phase = R
            self.up_switches += 1
            self._record("switch up", before, self.phase, t)
        elif before == R and t <= COOLING_SWITCH_K:
            self.phase = M1
            self.down_switches += 1
            self._record("switch down", before, self.phase, t)
        else:
            self._record("hold", before, self.phase, t)
        self.temperature = t
        return self.phase

    def run_cycle(self, peak, trough):
        """Run one full thermal cycle and return its phase residual.

        From M1: heat to the peak, cool to the trough. From R: cool to
        the trough, heat to the peak. The peak must reach the heating
        seat and the trough the cooling seat, or the cycle cannot
        close and is refused. A closed cycle adds exactly one up switch
        and one down switch and returns the starting phase: residual
        0:1, returned as Fraction 0.
        """
        peak_t = capture_temperature(peak)
        trough_t = capture_temperature(trough)
        if peak_t < HEATING_SWITCH_K:
            raise CycleError("the peak %s K never reaches the heating "
                             "seat 341:1 K; the cycle cannot close"
                             % dress(peak_t))
        if trough_t > COOLING_SWITCH_K:
            raise CycleError("the trough %s K never reaches the cooling "
                             "seat 335:1 K; the cycle cannot close"
                             % dress(trough_t))
        start = self.phase
        up_before, down_before = self.up_switches, self.down_switches
        if start == M1:
            self.set_temperature(peak_t)
            self.set_temperature(trough_t)
        else:
            self.set_temperature(trough_t)
            self.set_temperature(peak_t)
        if self.phase != start:
            raise CycleError("the cycle did not return to phase %s" % start)
        if (self.up_switches - up_before, self.down_switches - down_before) != (1, 1):
            raise CycleError("the cycle's switch count is not 1 up, 1 down")
        return Fraction(0)

    def history_count(self):
        """The counted history: drives, holds, and switches, on the face."""
        holds = sum(1 for entry in self.history if entry[1] == "hold")
        return {
            "drives": len(self.history),
            "holds": holds,
            "up_switches": self.up_switches,
            "down_switches": self.down_switches,
        }

    def pairing_seats(self):
        """The V-V distances at the cell's phase, picometres, unmerged."""
        if self.phase == M1:
            return (("pair", VV_PAIR_M1_PM), ("between pairs", VV_LONG_M1_PM))
        return (("uniform", VV_RUTILE_PM),)

    def resistance_faces(self):
        """Insulator-to-metal resistance ratios, both faces, unmerged."""
        return RESISTANCE_FACES


# ---------------------------------------------------------------------
# Machine two: the demon cost ledger.
# ---------------------------------------------------------------------

class DemonLedger:
    """The finite assistant's cost ledger, exact at every seat.

    Every act is priced in bits before it is booked. An observation or
    a sort posts its bit count; a faux-erasure posts its bit count and
    its Landauer price enclosure at the working temperature. Each debit
    the cell owes is met by an equal credit -- phase transfer to the
    environment only -- so debits and credits balance at residual 0:1
    at both enclosure endpoints. An act offered without a price is
    refused: no free sorting.
    """

    OBSERVE = "observe"
    SORT = "sort"
    FAUX_ERASE = "faux-erase"

    def __init__(self):
        self.entries = []

    def post_act(self, name, bits=None, kind=SORT, temperature=None):
        """Book one priced act. Returns the entry as booked.

        `bits` must be a whole count. For a faux-erasure, a working
        temperature is required and the Landauer price enclosure rides
        on the entry. An act with bits missing, negative, or dressed
        as a float is refused -- the audit's own gate, not a courtesy.
        """
        if bits is None:
            raise UnpricedAct("act %r offered with no price in bits; "
                              "no free sorting" % (name,))
        if isinstance(bits, bool) or isinstance(bits, float) \
                or not isinstance(bits, int):
            raise UnpricedAct("act %r: the price must be a whole bit "
                              "count, got %s" % (name, type(bits).__name__))
        if bits < 0:
            raise UnpricedAct("act %r: a negative bit count is not an act"
                              % (name,))
        if kind not in (self.OBSERVE, self.SORT, self.FAUX_ERASE):
            raise UnpricedAct("act %r: unknown kind %r" % (name, kind))
        price = None
        if kind == self.FAUX_ERASE:
            if temperature is None:
                raise UnpricedAct("act %r: a faux-erasure is priced at a "
                                  "working temperature; none was given"
                                  % (name,))
            price = landauer_price_enclosure(bits, temperature)
        entry = {
            "index": len(self.entries) + 1,
            "act": name,
            "kind": kind,
            "bits": bits,
            "debit_bits": bits,
            "credit_bits": bits,
            "price_enclosure": price,
        }
        self.entries.append(entry)
        return entry

    def totals(self):
        """Counted totals: bits debited, bits credited, acts booked."""
        return {
            "acts": len(self.entries),
            "debit_bits": sum(e["debit_bits"] for e in self.entries),
            "credit_bits": sum(e["credit_bits"] for e in self.entries),
            "faux_erase_bits": sum(e["bits"] for e in self.entries
                                   if e["kind"] == self.FAUX_ERASE),
        }

    def balance_residual(self):
        """Debits minus credits, in bits: 0:1 when the books close."""
        t = self.totals()
        return Fraction(t["debit_bits"] - t["credit_bits"])

    def price_enclosure_total(self):
        """The summed Landauer price enclosure over all faux-erasures.

        Returns (lower, upper) exact Fractions of joules, or (0, 0) if
        no faux-erasure stands booked. Enclosures add endpoint to
        endpoint; the true total stands inside.
        """
        lo = Fraction(0)
        hi = Fraction(0)
        for e in self.entries:
            if e["price_enclosure"] is not None:
                lo += e["price_enclosure"][0]
                hi += e["price_enclosure"][1]
        return lo, hi

    def audit(self):
        """The ledger's own audit: residual and counts, on the face."""
        lo, hi = self.price_enclosure_total()
        return {
            "residual_bits": self.balance_residual(),
            "totals": self.totals(),
            "price_enclosure": (lo, hi),
            "stands": self.balance_residual() == 0,
        }

    def record_text(self):
        """The ledger as canonical text: one line per act, ratios N:D.

        Audit records never ride default JSON on this desk; they ride
        canonical bytes. This text seat is the module's record face:
        every count printed with its denominator standing.
        """
        lines = []
        for e in self.entries:
            price = "-"
            if e["price_enclosure"] is not None:
                price = "[%s, %s] J" % (dress(e["price_enclosure"][0]),
                                        dress(e["price_enclosure"][1]))
            lines.append("%d:%d act=%s kind=%s bits=%d:%d debit=%d:%d "
                         "credit=%d:%d price=%s"
                         % (e["index"], len(self.entries), e["act"],
                            e["kind"], e["bits"], 1, e["debit_bits"], 1,
                            e["credit_bits"], 1, price))
        return "\n".join(lines)


def assistant_cycle(cell, ledger, peak, trough):
    """One full assistant cycle: the cell switches, the demon pays.

    The cell runs one thermal cycle (two switches). Each switch resets
    the cell's one bit of memory; the reset is a faux-erasure of 1:1
    bit, priced at the Landauer floor at the switch temperature and
    booked before the cycle is allowed to stand. Returns the cycle's
    phase residual, 0:1.
    """
    start_up, start_down = cell.up_switches, cell.down_switches
    residual = cell.run_cycle(peak, trough)
    switches = (cell.up_switches - start_up) + (cell.down_switches - start_down)
    for entry in cell.history[-2:]:
        if entry[1] in ("switch up", "switch down"):
            ledger.post_act("memory reset at %s" % entry[1], bits=1,
                            kind=DemonLedger.FAUX_ERASE,
                            temperature=entry[4])
    if switches != 2:
        raise CycleError("the assistant cycle counted %d switches, not 2"
                         % switches)
    return residual
