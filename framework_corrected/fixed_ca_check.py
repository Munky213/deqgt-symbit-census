# Protocol 4b, completed by the desk with ONE canonical order.
# Even step: all 9 anchors in row-major order from (0,0), counterclockwise.
# Odd step: all 9 anchors in row-major order from (1,1), clockwise.
# Each block rotation is applied sequentially, in the named order.
# Inverse: anchors in reverse order, each rotation reversed.

EVEN_ANCHORS = [(a, b) for a in range(3) for b in range(3)]
ODD_ANCHORS = [(a, b) for a in (1, 2, 0) for b in (1, 2, 0)]


def cells_of(S):
    return [(S >> (3 * r + c)) & 1 for r in range(3) for c in range(3)]


def state_of(cells):
    S = 0
    for i, v in enumerate(cells):
        S |= (v & 1) << i
    return S


def block_cells(a, b):
    return [
        3 * a + b,
        3 * a + (b + 1) % 3,
        3 * ((a + 1) % 3) + b,
        3 * ((a + 1) % 3) + (b + 1) % 3,
    ]


def rotate_block(cells, a, b, cw):
    idx = block_cells(a, b)
    v = [cells[i] for i in idx]  # 00, 01, 10, 11
    if cw:  # CW: new00=old10, new01=old00, new10=old11, new11=old01
        nv = [v[2], v[0], v[3], v[1]]
    else:  # CCW: new00=old01, new01=old11, new10=old00, new11=old10
        nv = [v[1], v[3], v[0], v[2]]
    out = cells[:]
    for i, x in zip(idx, nv):
        out[i] = x
    return out


def apply_step(S, anchors, cw):
    cells = cells_of(S)
    for a, b in anchors:
        cells = rotate_block(cells, a, b, cw)
    return state_of(cells)


def apply_inverse_step(S, anchors, cw):
    cells = cells_of(S)
    for a, b in reversed(anchors):
        cells = rotate_block(cells, a, b, not cw)
    return state_of(cells)


def even_step(S):
    return apply_step(S, EVEN_ANCHORS, cw=False)  # counterclockwise, as stated


def odd_step(S):
    return apply_step(S, ODD_ANCHORS, cw=True)  # clockwise, as stated


def even_inverse(S):
    return apply_inverse_step(S, EVEN_ANCHORS, cw=False)


def odd_inverse(S):
    return apply_inverse_step(S, ODD_ANCHORS, cw=True)


def full_cycle(S):
    return odd_step(even_step(S))


def full_cycle_inverse(S):
    return even_inverse(odd_inverse(S))


def grade(name, fwd, inv):
    image = [fwd(S) for S in range(512)]
    bij = len(set(image)) == 512
    rt = all(inv(image[S]) == S for S in range(512))
    fixed = sum(1 for S in range(512) if image[S] == S)
    print(f"{name}: bijective over 512 states: {bij}; "
          f"R^-1(R(S)) == S for all S: {rt}; fixed points: {fixed}")
    return bij, rt, fixed


print("even anchors:", EVEN_ANCHORS)
print("odd anchors:", ODD_ANCHORS)
grade("even step (0,0) row-major, CCW", even_step, even_inverse)
grade("odd step (1,1) row-major, CW", odd_step, odd_inverse)
grade("full cycle (odd after even)", full_cycle, full_cycle_inverse)
print("S0 = 0b011010001 =", 0b011010001,
      "; even successor:", even_step(0b011010001),
      "; full-cycle successor:", full_cycle(0b011010001))
