import json
import hashlib
import base64
import time

def factorize(n: int) -> dict[int, int]:
    assert n >= 1, "Domain error: Integer must be positive"
    i = 2
    exp = {}
    temp = n
    while i * i <= temp:
        while temp % i == 0:
            exp[i] = exp.get(i, 0) + 1
            temp //= i
        i += 1 if i == 2 else 2
    if temp > 1:
        exp[temp] = exp.get(temp, 0) + 1
    return exp

def bareiss_determinant(matrix: list[list[int]]) -> int:
    n = len(matrix)
    M = [row[:] for row in matrix]
    prev = 1
    for k in range(n - 1):
        pivot = M[k][k]
        if pivot == 0:
            swap_idx = -1
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    swap_idx = i
                    break
            if swap_idx == -1:
                return 0
            M[k], M[swap_idx] = M[swap_idx], M[k]
            pivot = M[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = M[i][j] * M[k][k] - M[i][k] * M[k][j]
                if k > 0:
                    num //= prev
                M[i][j] = num
        prev = pivot
    return M[n - 1][n - 1]

DIGIT_MAP = str.maketrans("0", "O")

def sha256_zero_free(obj: dict) -> str:
    s = json.dumps(obj, sort_keys=True, separators=(',', ':'))
    h = hashlib.sha256(s.encode('utf-8')).digest()
    b32 = base64.b32encode(h).decode('utf-8')
    return b32.translate(DIGIT_MAP).rstrip('=')

class AuditLedger:
    def __init__(self):
        self.prev_hash = ""
    def append_event(self, event: dict) -> str:
        event["prev_hash"] = self.prev_hash
        if "sha256" in event:
            del event["sha256"]
        digest = sha256_zero_free(event)
        event["sha256"] = digest
        self.prev_hash = digest
        return json.dumps(event, sort_keys=True, separators=(',', ':'))

if __name__ == "__main__":
    ledger = AuditLedger()
    gen = {
        "digest_mapping": {"0": "O"},
        "id": "MOSSGENESIS1",
        "notes": "DEQGT Integer Exact Reference Engine",
        "quantization": "1:1",
        "type": "genesis"
    }
    print(ledger.append_event(gen))
    Q_matrix = [[1, 1], [1, 0]]
    det_Q = bareiss_determinant(Q_matrix)
    event = {
        "det_Q": det_Q,
        "exponent_vector": {str(k): v for k, v in factorize(11618 * 1000 * 81).items()},
        "id": "MOSS11618A000001",
        "inverse_op": "H_v_inv",
        "operator": "H_v",
        "orientation_deg": 161,
        "rho": 11618,
        "type": "visviva_event",
        "V": 1000,
        "v": 9
    }
    print(ledger.append_event(event))
    print("det_Q =", det_Q)
    print("factorize(11618*1000*81) =", factorize(11618 * 1000 * 81))
