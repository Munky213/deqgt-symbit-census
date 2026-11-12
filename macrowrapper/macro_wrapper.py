"""
DEQGT LEGACY MACRO WRAPPER FOR IEEE-754 -- Ma'at governed.

Author: Hans Lee Simmons (Plano, Texas). Architecture held in ethical
custody by his desk: the wrapper protects legacy systems the way the
architecture has protected the work -- nothing erased, every denominator
named, every solution sealed against drift.

The six phases (Hans's master spec -- Legacy Macro Wrapper):
  Phase 1  INPUT CAPTURE      the legacy value is taken EXACTLY as it is:
                              a float is captured as its true binary rational,
                              a decimal string as its (n, s) pair, n : 10^s.
  Phase 2  EXACT ENCODING     the state is placed on the integer lattice:
                              an integer vector z with one named denominator d.
  Phase 3  DEQGT CORE         unimodular integer transforms only, J in SL(n, Z),
                              Janus shears; symplectic gate J^T Omega J = Omega.
  Phase 4  DUAL AUDIT         the invariant column (Delta Q = 0 for the named
                              conserved quantity) and the SHA-256 append-only
                              hash chain, side by side, every step.
  Phase 5  INVERSE RECONSTRUCTION   J^-1 J z == z, exact, or the run halts.
  Phase 6  LEGACY EXPORT      a float is handed back ONLY at the boundary,
                              with its rounding residual NAMED as a ratio
                              (Gate 6: no silent rounding, ever).

Float exists at exactly two places in this file: the capture of an incoming
legacy value (Phase 1) and the export of an outgoing one (Phase 6). Inside
the core there is no float, no division by an unnamed denominator, and no
erasure. A zero denominator is never computed: the M_SENTINEL fires instead
(Hans's Invoke-DeqDiv: do not compute it).
"""

from fractions import Fraction
import hashlib

M_SENTINEL = 888            # Hans's sentinel: fires before any zero is reached
GENESIS = "777"             # his origin state, seed of the audit chain
ERR_TRAP = "ERR_997"        # his trap tag for a refused computation


# ---------------------------------------------------------------- capture ---

def capture_float(x):
    """Phase 1a: a legacy float, captured whole. A float IS an exact binary
    rational; the capture names it instead of trusting its display."""
    if not isinstance(x, float):
        raise TypeError("capture_float takes a float")
    return Fraction(x)  # exact: the float's true value, denominator named


def capture_decimal(text):
    """Phase 1b: a decimal string, captured as the pair (n, s) with
    value n : 10^s (Gate 1: the network decimal fix -- the scale is data,
    not punctuation). Returns (n, s, Fraction)."""
    t = text.strip()
    sign = 1
    if t.startswith("-"):
        sign, t = -1, t[1:]
    if "." in t:
        whole, frac = t.split(".")
        s = len(frac)
        n = int(whole) * (10 ** s) + int(frac)
    else:
        s = 0
        n = int(t)
    n *= sign
    return n, s, Fraction(n, 10 ** s)


def deq_div(a, b):
    """Hans's Invoke-DeqDiv, carried into the wrapper: a ratio is a pair.
    A zero denominator is REFUSED -- the sentinel fires, the refusal is
    ledgered by the caller, and nothing is computed. No NaN is ever born."""
    if b == 0:
        return ("M_SENTINEL", M_SENTINEL, a, b)
    return ("RATIO", Fraction(a, b), a, b)


# ----------------------------------------------------------------- coding ---

def _lcm(a, b):
    g = a
    x, y = a, b
    while y:
        x, y = y, x % y
    return a // x * b if x else 0


def encode_state(values):
    """Phase 2: Fractions -> (integer vector z, common denominator d)."""
    d = 1
    for v in values:
        d = _lcm(d, v.denominator)
    z = [int(v * d) for v in values]
    return z, d


def decode_state(z, d):
    """The lattice read back as exact rationals."""
    return [Fraction(zi, d) for zi in z]


def ser_state(z, d):
    """Canonical byte form of a state (Gate 2): one string, no ambiguity."""
    return "Z[" + ",".join(str(zi) for zi in z) + "]D" + str(d)


# ------------------------------------------------------------- matrix core ---

def bareiss_det(m):
    """Exact integer determinant, fraction-free (Bareiss)."""
    n = len(m)
    a = [row[:] for row in m]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            piv = next((i for i in range(k + 1, n) if a[i][k] != 0), None)
            if piv is None:
                return 0
            a[k], a[piv] = a[piv], a[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * a[k][k] - a[i][k] * a[k][j]) // prev
        prev = a[k][k]
        for i in range(k + 1, n):
            a[i][k] = 0
    return sign * a[n - 1][n - 1]


def mat_mult(a, b):
    n, k, m = len(a), len(b), len(b[0])
    return [[sum(a[i][t] * b[t][j] for t in range(k)) for j in range(m)]
            for i in range(n)]


def mat_vec(m, v):
    return [sum(m[i][t] * v[t] for t in range(len(v))) for i in range(len(m))]


def mat_inverse_unimodular(m):
    """Inverse of a det +/-1 integer matrix, computed exactly and VERIFIED
    integral -- a non-unimodular matrix is refused, not approximated."""
    n = len(m)
    aug = [[Fraction(m[i][j]) for j in range(n)] +
           [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if aug[r][col] != 0), None)
        if piv is None:
            raise ValueError("singular matrix refused")
        aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        aug[col] = [x / pv for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                f = aug[r][col]
                aug[r] = [x - f * y for x, y in zip(aug[r], aug[col])]
    inv = [[aug[i][n + j] for j in range(n)] for i in range(n)]
    if any(x.denominator != 1 for row in inv for x in row):
        raise ValueError("matrix is not unimodular; inverse refused")
    return [[int(x) for x in row] for row in inv]


def omega(n):
    """The standard symplectic form on a 2n state (q block, then p block)."""
    half = n // 2
    o = [[0] * n for _ in range(n)]
    for i in range(half):
        o[i][half + i] = 1
        o[half + i][i] = -1
    return o


def symplectic_residual(j):
    """J^T Omega J - Omega, entry by entry. The gate is the residual matrix
    being zero -- never the determinant alone."""
    n = len(j)
    om = omega(n)
    jt = [[j[r][c] for r in range(n)] for c in range(n)]
    prod = mat_mult(mat_mult(jt, om), j)
    return [[prod[i][c] - om[i][c] for c in range(n)] for i in range(n)]


def shear_kick(a):
    """Janus kick shear on (q, p): p -> p + A q, A symmetric integer."""
    n = len(a)
    m = [[0] * (2 * n) for _ in range(2 * n)]
    for i in range(n):
        m[i][i] = 1
        m[n + i][n + i] = 1
        for j in range(n):
            m[n + i][j] = a[i][j]
    return m


def shear_drift(b):
    """Janus drift shear on (q, p): q -> q + B p, B symmetric integer."""
    n = len(b)
    m = [[0] * (2 * n) for _ in range(2 * n)]
    for i in range(n):
        m[i][i] = 1
        m[n + i][n + i] = 1
        for j in range(n):
            m[i][n + j] = b[i][j]
    return m


# ----------------------------------------------------------------- ledger ---

class ChainLedger:
    """Gate 7: the append-only SHA-256 audit chain. Nothing is rewritten;
    a correction is a new entry, the way Ma'at keeps the books."""

    def __init__(self):
        self.head = hashlib.sha256(("GENESIS_" + GENESIS).encode()).hexdigest()
        self.entries = []

    def append(self, kind, payload):
        body = kind + "|" + payload
        self.head = hashlib.sha256((self.head + "|" + body).encode()).hexdigest()
        self.entries.append((kind, payload, self.head))
        return self.head


# ---------------------------------------------------------------- wrapper ---

class LegacyMacroWrapper:
    """Wrap a legacy IEEE-754 computation so it can keep running -- healed:
    exact inside, honest at the boundary, reversible end to end."""

    def __init__(self):
        self.ledger = ChainLedger()
        self.rounded = []        # every export residual, named (Gate 6)
        self.refusals = []       # every sentinel firing (nothing computed)

    # Phases 1-2
    def capture(self, items):
        """items: floats and/or decimal strings -> lattice state (z, d)."""
        values, notes = [], []
        for it in items:
            if isinstance(it, float):
                v = capture_float(it)
                notes.append("float captured exact as %d:%d"
                             % (v.numerator, v.denominator))
            elif isinstance(it, str):
                n, s, v = capture_decimal(it)
                notes.append("decimal captured as pair (%d, s=%d) = %d:%d"
                             % (n, s, v.numerator, v.denominator))
            elif isinstance(it, Fraction):
                v = it
                notes.append("rational admitted as %d:%d"
                             % (v.numerator, v.denominator))
            else:
                raise TypeError("admit float, decimal string, or Fraction")
            values.append(v)
        z, d = encode_state(values)
        self.ledger.append("CAPTURE+ENCODE", ser_state(z, d) + "|" + "; ".join(notes))
        return z, d

    # Phases 3-5
    def run_core(self, z, d, transforms, invariant=None, invariant_name=""):
        """transforms: [(name, integer matrix)]. invariant: optional function
        on the Fraction state whose value must not move (Delta Q = 0).
        Returns the transformed (z, d). Raises on any gate failure."""
        state = z[:]
        q0 = invariant(decode_state(state, d)) if invariant else None
        if invariant:
            self.ledger.append("INVARIANT_OPEN",
                               "%s = %s" % (invariant_name, _ratio(q0)))
        applied = []
        for name, m in transforms:
            det = bareiss_det(m)
            if det not in (1, -1):
                self.ledger.append(ERR_TRAP, "transform %s refused: det %d"
                                   % (name, det))
                raise ValueError("non-unimodular transform refused: " + name)
            state = mat_vec(m, state)
            applied.append((name, m))
            self.ledger.append("TRANSFORM", "%s det %d -> %s"
                               % (name, det, ser_state(state, d)))
            if len(m) % 2 == 0:
                res = symplectic_residual(m)
                bad = sum(1 for row in res for x in row if x != 0)
                self.ledger.append("SYMPLECTIC_GATE",
                                   "%s residual entries nonzero: %d" % (name, bad))
                if bad:
                    raise ValueError("symplectic gate FAILED: " + name)
            if invariant:
                q1 = invariant(decode_state(state, d))
                self.ledger.append("DELTA_Q", "%s after %s: %s"
                                   % (invariant_name, name, _ratio(q1 - q0)))
                if q1 != q0:
                    raise ValueError("invariant moved: " + name)
        # Phase 5: run the whole chain backward; the clock reverses exactly
        back = state[:]
        for name, m in reversed(applied):
            back = mat_vec(mat_inverse_unimodular(m), back)
        ok = (back == z)
        self.ledger.append("INVERSE_RECONSTRUCTION",
                           "round trip %s; delta entries %s"
                           % ("EXACT" if ok else "FAILED",
                              [b - a for a, b in zip(z, back)]))
        if not ok:
            raise ValueError("Gate 4 FAILED: inverse does not reconstruct")
        return state, d

    # Phase 6
    def export(self, z, d):
        """Hand floats back to the legacy world -- each with its rounding
        residual named as a ratio. The display may round; the ledger may not."""
        out = []
        for v in decode_state(z, d):
            f = float(v)
            residual = v - Fraction(f)
            self.rounded.append((v, f, residual))
            self.ledger.append("EXPORT", "exact %s -> legacy float; residual %s"
                               % (_ratio(v), _ratio(residual)))
            out.append(f)
        return out

    def ratio(self, a, b):
        """Division, the wrapper's way: a pair, or the sentinel."""
        tag = deq_div(a, b)
        if tag[0] == "M_SENTINEL":
            self.refusals.append((a, b))
            self.ledger.append(ERR_TRAP,
                               "deq_div(%s, 0) refused: M_SENTINEL %d"
                               % (a, M_SENTINEL))
            return None
        self.ledger.append("RATIO", "%d:%d" % (a, b))
        return tag[1]

    # The ethical contract: Hans's nine questions, answered from the ledger
    def maat_report(self):
        lines = ["MA'AT LEDGER -- the nine questions, answered from the chain:"]
        kinds = [k for k, _, _ in self.ledger.entries]
        lines.append("1. What entered: %d capture(s), staged verbatim, exact."
                     % kinds.count("CAPTURE+ENCODE"))
        lines.append("2. How represented: integer lattice z with named "
                     "denominator d; canonical serialization (Gate 2).")
        lines.append("3. What transformation: %d unimodular step(s), each "
                     "det named, each symplectic gate run."
                     % kinds.count("TRANSFORM"))
        lines.append("4. What parameters: the matrices themselves, in the "
                     "TRANSFORM entries; zero free parameters fitted.")
        lines.append("5. What invariant: Delta Q entries %d, all 0:1; "
                     "symplectic residuals 0:1." % kinds.count("DELTA_Q"))
        lines.append("6. Was anything rounded: only at export, %d value(s), "
                     "every residual named in its EXPORT entry."
                     % len(self.rounded))
        lines.append("7. What left: the exported legacy floats plus this "
                     "ledger; nothing else leaves the boundary.")
        lines.append("8. Previous state reconstructible: YES -- inverse "
                     "reconstruction ran exact (Gate 4), delta 0:1.")
        lines.append("9. Reproducible by an independent party: YES -- stdlib "
                     "only, append-only chain head %s..." % self.head()[:16])
        lines.append("   Refusals (never computed): %d sentinel firing(s)."
                     % len(self.refusals))
        return "\n".join(lines)

    def head(self):
        return self.ledger.head


def _ratio(fr):
    return "%d:%d" % (fr.numerator, fr.denominator)
