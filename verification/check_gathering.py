"""Exact support-path check for gathering 16 spins in eight layers.

Run with Python 3.10 or later. No dependencies. Costs include the weights
after layers 1 through 7. The terminal singleton is uncharged.
"""


def advance(cost, n):
    """Minimize over all disjoint adjacent gates in one layer.

    After processing i sites, a mask records i output bits followed by
    n-i input bits. The last tile in each prefix is either a singleton,
    which leaves support unchanged, or a neighboring pair. A pair maps
    00 to 00 and each nonzero pattern to any nonzero pattern, including
    splitting. These are exactly the possible Pauli-support transitions.
    A Pauli can be mapped to any chosen nonidentity Pauli by a local
    Clifford on the pair, so a single optimizing path is realizable.
    """
    prev2 = prev1 = cost  # Prefixes of length zero and one.
    for i in range(1, n):
        current = prev1.copy()  # Singleton at position i, zero-based.
        stride = 1 << (i - 1)
        for base in range(0, 1 << n, 4 * stride):
            for low in range(base, base + stride):
                # The pair 00 -> 00 is already covered by two singletons.
                a, b, c = low + stride, low + 2 * stride, low + 3 * stride
                best = min(prev2[a], prev2[b], prev2[c])
                current[a] = min(current[a], best)
                current[b] = min(current[b], best)
                current[c] = min(current[c], best)
        prev2, prev1 = prev1, current
    return prev1


def singleton_costs(n, depth):
    """Return the minimum intermediate sum for each possible final site."""
    if n < 1 or depth < 1:
        raise ValueError("Positive n and depth required")
    cost = [float("inf")] * (1 << n)
    cost[-1] = 0  # All input sites occupied.
    for layer in range(1, depth + 1):
        cost = advance(cost, n)
        if layer < depth:
            cost = [v + mask.bit_count() for mask, v in enumerate(cost)]
    return [cost[1 << i] for i in range(n)]


def check_schedule():
    """Verify the eight layers in the worked example with one-based sites."""
    sites = (
        tuple(range(1, 17)),
        (2, 3, 6, 7, 10, 11, 14, 15),
        (3, 6, 11, 14),
        (4, 5, 12, 13),
        (5, 12),
        (6, 11),
        (7, 10),
        (8, 9),
        (8,),
    )
    masks = [sum(1 << (i - 1) for i in row) for row in sites]
    for previous, following in zip(masks, masks[1:]):
        cost = [float("inf")] * (1 << 16)
        cost[previous] = 0
        assert advance(cost, 16)[following] == 0
    assert sum(mask.bit_count() for mask in masks[1:-1]) == 24
    assert sum(mask.bit_count() for mask in masks[1:]) == 25


def main():
    """Compare exact path minima with the dyadic merger bound."""
    for m in range(1, 5):
        n = 1 << m
        earliest = n // 2
        if earliest > 1:
            assert min(singleton_costs(n, earliest - 1)) == float("inf")
        for depth in range(earliest, earliest + 2):
            values = singleton_costs(n, depth)
            assert min(values) == depth - n + n * m // 2
            if n == 16 and depth == 8:
                unreachable = [float("inf")] * 7
                assert values == unreachable + [24, 24] + unreachable
                print("Intermediate costs by final site (1 through 16)", values)
    check_schedule()
    print("Dyadic minima through 16 spins and eight-layer schedule verified.")


if __name__ == "__main__":
    main()
