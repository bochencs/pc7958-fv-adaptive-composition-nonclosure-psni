"""Exact support bounds in thousandths and the binary refinement for PC-007958."""

from itertools import product
from fractions import Fraction


def check_geometry():
    # In each u=x-t or v=x+t projection, a point is m*L + b, with b in [lo,hi].
    # L is measured in 0.001 units. All strict order checks are for L >= 10000.
    def above(a, b):
        slope = a[0] - b[0]
        gap = slope * 10000 + a[1] - b[2]
        assert slope >= 0 and gap > 0, (a, b, gap)

    def reflect(region):
        u, v = region
        return ((-v[0], -v[2], -v[1]), (-u[0], -u[2], -u[1]))

    def to_right(a, b):
        above(a[0], b[0])
        above(a[1], b[1])

    def in_future(a, b):
        above(b[0], a[0])
        above(a[1], b[1])

    slab = ((0, -1060, -830), (0, -1170, -940))
    diamond = ((0, -965, -925), (0, -1075, -1035))
    process = ((0, -1010, -990), (0, -1010, -990))
    source = ((0, -2420, -1380), (0, 380, 1420))
    incoming = ((0, -970, -930), (-2, -990, -910))
    outgoing = ((-2, 330, 470), (0, 350, 450))
    final_diamond = ((-2, 300, 500), (0, 300, 500))
    # Ordinary past rectangle and its open causal hull have identical null projections.
    past_hull_v_max = (0, 610, 610)
    past_hull_u_min = (-2, 190, 190)
    past_hull_u_max = (2, 610, 610)
    in_future(source, slab)
    in_future(process, diamond)
    in_future(source, process)
    in_future(outgoing, incoming)
    in_future(outgoing, slab)
    to_right(reflect(incoming), incoming)
    to_right(reflect(outgoing), outgoing)
    to_right(reflect(incoming), outgoing)
    to_right(reflect(diamond), incoming)
    to_right(reflect(diamond), outgoing)
    to_right(reflect(source), outgoing)
    to_right(reflect(slab), slab)
    above(reflect(incoming)[1], past_hull_v_max)
    above(reflect(incoming)[0], past_hull_u_max)
    above(final_diamond[0], past_hull_u_min)
    above(past_hull_v_max, final_diamond[1])
    coupling = ((0, -960, -930), (0, -1070, -1040))
    readout = ((0, -1005, -995), (0, -1005, -995))
    in_future(readout, coupling)
    for coordinate in range(2):
        assert diamond[coordinate][1] < coupling[coordinate][1]
        assert coupling[coordinate][2] < diamond[coordinate][2]
    assert incoming[0][1] < coupling[0][1] < incoming[0][2]
    assert outgoing[1][1] < source[1][1] < outgoing[1][2]
    kernel_lower = (1 - Fraction(7, 100)**2 / 4) / 2
    integral_bound = Fraction(1, 2) * Fraction(1, 2)
    solution_bound = Fraction(1, 2) / (1 - integral_bound)
    assert kernel_lower > Fraction(49, 100) > integral_bound * solution_bound
    # Parts of the late node are strictly spacelike to the opposite readout.
    to_right(reflect(process), ((0, -2400, -2400), (0, 400, 400)))


def check_pr():
    rows = {}
    for i, j in product(range(2), repeat=2):
        values = [Fraction(0)] * 4
        local_a, local_b = [0]*4, [0]*4
        for r_a, r_b in product(range(2), repeat=2):
            a = r_a ^ r_b
            b = a ^ (i * j)
            values[2 * a + b] += Fraction(1, 4)
            local_a[2 * r_a + a] += 1
            local_b[2 * r_b + b] += 1
        assert local_a == local_b == [1, 1, 1, 1]
        rows[i, j] = values
        assert sum(values[:2]) == values[0] + values[2] == Fraction(1, 2)
    chsh = sum((-1) ** (i*j + a + b) * rows[i, j][2*a + b]
               for i, j, a, b in product(range(2), repeat=4))
    assert chsh == 4


if __name__ == "__main__":
    check_geometry()
    check_pr()
    print("Exact support inequalities for all L >= 10 and binary PR refinement passed.")

