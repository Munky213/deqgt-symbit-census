import hashlib
from fractions import Fraction

ZERO_FREE_MAP = str.maketrans("0", "O")  # display dress only: a Crockford zero ships as O
CROCKFORD_ALPHABET = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"


def factorize(n):
    """Exact prime factorization -> {prime: exponent}. Integers only."""
    if n <= 0:
        raise ValueError("factorize domain: positive integers")
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def bareiss_determinant(M):
    """Fraction-free Bareiss determinant. Exact integers only.

    FIX: every row exchange increments a swap counter, and the final
    determinant is multiplied by (-1) ** swaps.
    """
    n = len(M)
    A = [row[:] for row in M]
    prev = 1
    swaps = 0
    for k in range(n - 1):
        if A[k][k] == 0:
            swap_idx = None
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    swap_idx = i
                    break
            if swap_idx is None:
                return 0
            A[k], A[swap_idx] = A[swap_idx], A[k]
            swaps += 1
        pivot = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * pivot - A[i][k] * A[k][j]) // prev
        prev = pivot
        for i in range(k + 1, n):
            A[i][k] = 0
    det = A[n - 1][n - 1]
    return -det if swaps % 2 else det


def crockford_base32_encode(digest: bytes) -> str:
    """Encode bytes in true Crockford Base32, with no padding.

    The Crockford alphabet itself carries the digit zero; the zero-free
    display substitution is applied by sha256_zero_free, not here.
    """
    bits = 0
    nbits = 0
    out = []
    for byte in digest:
        bits = (bits << 8) | byte
        nbits += 8
        while nbits >= 5:
            nbits -= 5
            out.append(CROCKFORD_ALPHABET[(bits >> nbits) & 31])
    if nbits:
        out.append(CROCKFORD_ALPHABET[(bits << (5 - nbits)) & 31])
    return "".join(out)


def sha256_zero_free(data: bytes) -> str:
    """SHA-256 digest in Crockford Base32, zero-free dress.

    FIX: the digest is encoded with the Crockford alphabet named by the
    framework, then every zero character is replaced by O on output.
    Crockford has no native O, I, L, or U, so an O in the output can only
    be a substituted zero.
    """
    digest = hashlib.sha256(data).digest()
    return crockford_base32_encode(digest).translate(ZERO_FREE_MAP)


class AuditLedger:
    """Append-only hash-chained ledger. Events are never edited; new state is a new event."""

    def __init__(self):
        self.events = []
        self.head = "GENESIS"

    def append(self, kind, payload):
        body = f"{self.head}|{kind}|{payload}"
        self.head = sha256_zero_free(body.encode())
        self.events.append((kind, payload, self.head))
        return self.head


if __name__ == "__main__":
    Q = [[1, 1], [1, 0]]
    print("det_Q =", bareiss_determinant(Q))
    print("factorize(11618*1000*81) =", factorize(11618 * 1000 * 81))
    ledger = AuditLedger()
    print(ledger.append("genesis", "MOSS11618A000001"))
    print(ledger.append("visviva", "MOSS009:E=90=2^1*3^2*5^1"))
