# Protocol 4b as stated: 3x3 toroidal grid, Margolus 2x2 blocks, CW rotations,
# partition offset by (1,1) on odd cycles.
# SPEC ANALYSIS FIRST: a partition of the 9-cell torus into 2x2 blocks needs
# 9 = 4k blocks. No integer k exists -> no tiling exists. The hand-in's own
# word is "overlapping". Every cell lies in exactly 4 of the 9 anchored blocks.
def cells_of(S):
    return [(S >> (3*r + c)) & 1 for r in range(3) for c in range(3)]
def state_of(cells):
    S = 0
    for i, v in enumerate(cells): S |= (v & 1) << i
    return S
def block_cells(a, b):
    # positions (p00,p01,p10,p11) as flat indices, toroidal wrap
    return [3*a + b, 3*a + (b+1) % 3, 3*((a+1) % 3) + b, 3*((a+1) % 3) + (b+1) % 3]
def rotate_block(cells, a, b, cw=True):
    idx = block_cells(a, b)
    v = [cells[i] for i in idx]  # 00,01,10,11
    if cw:   # CW: new00=old10, new01=old00, new10=old11, new11=old01
        nv = [v[2], v[0], v[3], v[1]]
    else:    # CCW: new00=old01, new01=old11, new10=old00, new11=old10
        nv = [v[1], v[3], v[0], v[2]]
    out = cells[:]
    for i, x in zip(idx, nv): out[i] = x
    return out

anchors_rowmajor = [(a, b) for a in range(3) for b in range(3)]
anchors_offset = [(a, b) for a in (1, 2, 0) for b in (1, 2, 0)]  # (1,1)-offset cyclic order

def apply_seq(S, anchors, cw=True):
    cells = cells_of(S)
    seq = anchors if cw else list(reversed(anchors))
    for (a, b) in seq:
        cells = rotate_block(cells, a, b, cw)
    return state_of(cells)

def test_reading(name, anchors):
    fwd = [apply_seq(S, anchors, True) for S in range(512)]
    bij = len(set(fwd)) == 512
    inv = [apply_seq(S, anchors, False) for S in range(512)]
    rt = all(inv[fwd[S]] == S for S in range(512))
    fixed = sum(1 for S in range(512) if fwd[S] == S)
    print(f"{name}: bijective over 512 states: {bij}; R^-1(R(S))==S for all S (CCW reverse-order inverse): {rt}; fixed points: {fixed}")
    return bij, rt

print("=== READING A: all 9 anchors, row-major order from (0,0) [even-cycle dress] ===")
test_reading("A-even", anchors_rowmajor)
print("=== READING A': all 9 anchors, row-major order from (1,1) [odd-cycle dress] ===")
test_reading("A-odd", anchors_offset)
print("=== READING A'': full cycle = odd after even ===")
fwd = [apply_seq(apply_seq(S, anchors_rowmajor, True), anchors_offset, True) for S in range(512)]
print("composed pair bijective:", len(set(fwd)) == 512)

print("=== READING B: 4 anchors at spacing 2: (0,0),(0,2),(2,0),(2,2) ===")
test_reading("B", [(0,0),(0,2),(2,0),(2,2)])

print("=== READING C: simultaneous application from one snapshot ===")
conflict_states = 0
for S in range(512):
    cells = cells_of(S)
    assign = {}
    conflict = False
    for (a, b) in anchors_rowmajor:
        idx = block_cells(a, b)
        v = [cells[i] for i in idx]
        nv = [v[2], v[0], v[3], v[1]]
        for i, x in zip(idx, nv):
            if i in assign and assign[i] != x: conflict = True
            assign[i] = x
    if conflict: conflict_states += 1
print(f"states where covering blocks disagree on a shared cell: {conflict_states} of 512 -> simultaneous reading is not a function on those states")
# order dependence: same anchors, different order, different successor?
diff = sum(1 for S in range(512) if apply_seq(S, anchors_rowmajor, True) != apply_seq(S, anchors_offset, True))
print(f"states whose successor differs between the two anchor orders: {diff} of 512 -> the successor depends on an order the protocol does not state")
# hand-in's own worked initial state
print("S0 = 0b011010001 =", 0b011010001, "; Reading A-even successor:", apply_seq(0b011010001, anchors_rowmajor, True))
