# Face U re-verification, run once more from the record, and the corrected
# face table checked whole. Exact integers only.

faces = {
    "U": {"center": 9, "corners": {"UBL": 4, "UBR": 8, "UFL": 2, "UFR": 1},
          "edges": {"UB": 2, "UL": 1, "UR": 3, "UF": 1},
          "old_printed_sum": 32, "old_printed_root": 5,
          "corrected_sum": 31, "corrected_root": 4},
    "D": {"center": 9, "corners": {"DFL": 32, "DFR": 16, "DBL": 64, "DBR": 128},
          "edges": {"DF": 34, "DL": 55, "DR": 144, "DB": 89},
          "corrected_sum": 571, "corrected_root": 4},
    "F": {"center": 6, "corners": {"UFL": 2, "UFR": 1, "DFL": 32, "DFR": 16},
          "edges": {"UF": 1, "FL": 8, "FR": 5, "DF": 34},
          "corrected_sum": 105, "corrected_root": 6},
    "B": {"center": 6, "corners": {"UBR": 8, "UBL": 4, "DBR": 128, "DBL": 64},
          "edges": {"UB": 2, "BR": 21, "BL": 13, "DB": 89},
          "corrected_sum": 335, "corrected_root": 2},
    "L": {"center": 3, "corners": {"UBL": 4, "UFL": 2, "DBL": 64, "DFL": 32},
          "edges": {"UL": 1, "BL": 13, "FL": 8, "DL": 55},
          "corrected_sum": 182, "corrected_root": 2},
    "R": {"center": 3, "corners": {"UFR": 1, "UBR": 8, "DFR": 16, "DBR": 128},
          "edges": {"UR": 3, "FR": 5, "BR": 21, "DR": 144},
          "corrected_sum": 329, "corrected_root": 5},
}


def droot(n):
    while n >= 10:
        n = sum(int(d) for d in str(n))
    return n


corner_seen, edge_seen = {}, {}
total = 0
for fid, f in faces.items():
    vals = [f["center"]] + list(f["corners"].values()) + list(f["edges"].values())
    total += len(vals)
    s, r = sum(vals), droot(sum(vals))
    ok = (s == f["corrected_sum"] and r == f["corrected_root"])
    print(f"Face {fid}: recomputed sum {s}, recomputed root {r}; "
          f"corrected table sum {f['corrected_sum']}, root {f['corrected_root']} -> "
          f"{'PASS' if ok else 'FAIL'}")
    for k, v in f["corners"].items():
        corner_seen.setdefault(k, []).append(v)
    for k, v in f["edges"].items():
        edge_seen.setdefault(k, []).append(v)

u = faces["U"]
u_sum = u["center"] + sum(u["corners"].values()) + sum(u["edges"].values())
print(f"Face U spelled out: 9 + (4 + 8 + 2 + 1) + (2 + 1 + 3 + 1) = {u_sum}; "
      f"digital root {droot(u_sum)}; old printed sum {u['old_printed_sum']}, "
      f"old printed root {u['old_printed_root']}")
bad_c = [k for k, vs in corner_seen.items() if len(vs) != 3 or len(set(vs)) != 1]
bad_e = [k for k, vs in edge_seen.items() if len(vs) != 2 or len(set(vs)) != 1]
print(f"sticker census: {total} (6 centers + 24 corner stickers + 24 edge stickers)")
print(f"corner pieces consistent (3 faces, one value each): {'PASS' if not bad_c else bad_c}")
print(f"edge pieces consistent (2 faces, one value each): {'PASS' if not bad_e else bad_e}")
