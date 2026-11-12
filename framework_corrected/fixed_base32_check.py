import hashlib
from collections import Counter

from fixed_python_reference import CROCKFORD_ALPHABET, crockford_base32_encode, sha256_zero_free

N = 2000
raw_chars = Counter()
out_chars = Counter()
outputs_with_substitution = 0
substituted_zero_characters = 0
all_outputs_match = True

for i in range(N):
    data = f"obj-{i}".encode()
    digest = hashlib.sha256(data).digest()
    encoded = crockford_base32_encode(digest)
    shipped = sha256_zero_free(data)
    if shipped != encoded.replace("0", "O"):
        all_outputs_match = False
    zeros_here = encoded.count("0")
    if zeros_here:
        outputs_with_substitution += 1
        substituted_zero_characters += zeros_here
    raw_chars.update(encoded)
    out_chars.update(shipped)

print("digests examined:", N)
print("Crockford alphabet carried by the fixed encoder:", CROCKFORD_ALPHABET)
print("raw Crockford characters observed:", "".join(sorted(raw_chars)))
print("outputs matching encode-then-substitute:", all_outputs_match)
print("outputs in which the 0 -> O substitution fires:", outputs_with_substitution)
print("zero characters substituted in total:", substituted_zero_characters)
print("'O' characters in shipped output:", out_chars["O"])
print("every shipped O is a substituted zero:", out_chars["O"] == substituted_zero_characters)
print("'0' characters in shipped output:", out_chars["0"])
print("'I' characters in shipped output:", out_chars["I"])
print("'L' characters in shipped output:", out_chars["L"])
print("'U' characters in shipped output:", out_chars["U"])
print("shipped characters observed:", "".join(sorted(out_chars)))
print("digest length in characters:", len(sha256_zero_free(b"obj-0")))
