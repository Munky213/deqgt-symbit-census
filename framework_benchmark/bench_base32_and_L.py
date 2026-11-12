import base64, hashlib, json, random
print("=== BASE32 SEAT ===")
alpha = set()
random.seed(7)
for i in range(2000):
    h = hashlib.sha256(f"obj-{i}".encode()).digest()
    alpha |= set(base64.b32encode(h).decode())
print("RFC4648 base32 alphabet observed over 2000 digests:", "".join(sorted(alpha)))
print("Can the printed encoder ever emit '0'? '0' in alphabet:", "0" in alpha)
print("DIGIT_MAP replaces '0'->'O'; 'O' already in alphabet natively:", "O" in alpha)
cro = set("0123456789ABCDEFGHJKMNPQRSTVWXYZ")
print("Crockford alphabet excludes I,L,O,U; observed alphabet == Crockford data chars:", alpha - {"="} <= cro)
print("Observed chars forbidden by Crockford:", sorted((alpha - {"="}) - cro))
d = base64.b32encode(hashlib.sha256(b"x").digest()).decode()
print("Sample digest contains letters I or L (Crockford-forbidden):", ("I" in d) or ("L" in d), d)

print()
print("=== L NONZERO COLLISIONS (refined) ===")
lcoll = {}
pairs = []
for n in range(2, 41):
    for m in range(1, n):
        v = n*n - m*m
        if v in lcoll:
            pairs.append((lcoll[v], (n, m), v))
        lcoll.setdefault(v, (n, m))
print("nonzero collisions on 1<=m<n<=40:", len(pairs), "first:", pairs[:3])
print("T distinct-pair collision: (2,6) and (3,4) both ->", 2*6, 3*4)
