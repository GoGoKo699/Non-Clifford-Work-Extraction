"""Exact finite checks of reversible rank-quantile work extraction."""

from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from math import comb


def mean(values):
    return sum(values) / len(values)


def bit(word, position):
    return (word >> position) & 1


def read_bits(word, positions):
    value = 0
    for position in positions:
        value = 2 * value + bit(word, position)
    return value


def write_bits(word, positions, value):
    for position in reversed(positions):
        word ^= (bit(word, position) ^ (value & 1)) << position
        value >>= 1
    return word


def spin_sum(word, size):
    return size - 2 * word.bit_count()


def unrestricted_sum(size):
    numerator = sum(comb(size, weight) * abs(size - 2 * weight)
                    for weight in range(size + 1))
    return Fraction(numerator, 2**size)


def production_limit(height, base_width):
    # bit_length(height) is ceil(log2(height + 1)) for positive height.
    return base_width + 4 * height.bit_length()


@dataclass(frozen=True)
class Block:
    size: int
    code_positions: tuple
    conditional_means: tuple
    residual: Fraction
    left: 'Block | None' = None
    right: 'Block | None' = None
    rank_positions: tuple = ()
    rank_by_pair: tuple = ()
    pair_by_rank: tuple = ()
    sorted_predictions: tuple = ()
    local_loss: Fraction = Fraction(0)

    def forward(self, word, offset=0):
        if self.left is None:
            return word
        word = self.left.forward(word, offset)
        word = self.right.forward(word, offset + self.left.size)
        positions = tuple(offset + position for position in self.rank_positions)
        pair = read_bits(word, positions)
        return write_bits(word, positions, self.rank_by_pair[pair])

    def backward(self, word, offset=0):
        if self.left is None:
            return word
        positions = tuple(offset + position for position in self.rank_positions)
        rank = read_bits(word, positions)
        word = write_bits(word, positions, self.pair_by_rank[rank])
        word = self.right.backward(word, offset + self.left.size)
        return self.left.backward(word, offset)


def block_builder(width_at_height):
    @cache
    def build(size):
        if size == 1:
            return Block(1, (0,), (Fraction(1), Fraction(-1)), Fraction(0))

        left = build(size // 2)
        right = build(size - left.size)
        positions = (*left.code_positions, *(left.size + pos for pos in right.code_positions))
        width = min(len(positions), width_at_height((size - 1).bit_length()))
        predictions = tuple(one + other for one in left.conditional_means
                            for other in right.conditional_means)
        pair_by_rank = tuple(sorted(range(len(predictions)), key=lambda pair: (predictions[pair], pair)))
        rank_by_pair = [0] * len(predictions)
        for rank, pair in enumerate(pair_by_rank):
            rank_by_pair[pair] = rank
        sorted_predictions = tuple(predictions[pair] for pair in pair_by_rank)

        interval_size = len(sorted_predictions) // 2**width
        intervals = [sorted_predictions[start:start + interval_size]
                     for start in range(0, len(sorted_predictions), interval_size)]
        conditional_means = tuple(mean(interval) for interval in intervals)
        local_loss = mean(tuple((value - center)**2 for interval, center
                                in zip(intervals, conditional_means) for value in interval))
        residual = left.residual + right.residual + local_loss
        return Block(size, positions[:width], conditional_means, residual, left, right,
                     positions, tuple(rank_by_pair), pair_by_rank, sorted_predictions, local_loss)

    return build


def verify_tables(block):
    values = block.conditional_means
    assert values == tuple(-value for value in reversed(values)) or block.size == 1
    assert mean(values) == 0
    assert block.residual == block.size - mean(tuple(value**2 for value in values))
    if block.left is not None:
        assert all(block.rank_by_pair[pair] == rank for rank, pair in enumerate(block.pair_by_rank))
        predictions = block.sorted_predictions
        assert predictions == tuple(sorted(predictions))
        assert predictions == tuple(-value for value in reversed(predictions))
        assert (block.residual - block.local_loss
                == block.left.residual + block.right.residual)
        assert mean(tuple(value**2 for value in predictions)) == (
            block.size - block.left.residual - block.right.residual)


def verify_exhaustively(block):
    size = block.size
    words = 2**size
    code_count = 2**len(block.code_positions)
    bins = [[] for _ in range(code_count)]
    work_numerator = 0
    balanced_score = 0
    for word in range(words):
        encoded = block.forward(word)
        assert block.backward(encoded) == word
        assert block.forward(block.backward(word)) == word
        code = read_bits(encoded, block.code_positions)
        value = spin_sum(word, size)
        bins[code].append(value)
        balanced_score += value if code >= code_count // 2 else -value

        # Compress the input parity into the top-rank line. Flipping that
        # line and undoing the encoder moves higher populations to lower energy.
        top_line = block.code_positions[0]
        input_parity = word.bit_count() % 2
        compressed = write_bits(word, (top_line,), input_parity)
        output = block.backward(compressed ^ (1 << top_line))
        work_numerator += (-1)**input_parity * (word.bit_count() - output.bit_count())

    assert all(len(values) == words // code_count for values in bins)
    means = tuple(Fraction(sum(values), len(values)) for values in bins)
    assert means == block.conditional_means
    direct_residual = sum((value - center)**2 for values, center in zip(bins, means)
                          for value in values) / words
    assert direct_residual == block.residual
    expected = mean(tuple(abs(value) for value in block.sorted_predictions))
    assert Fraction(balanced_score, words) == expected
    assert Fraction(work_numerator, words) == expected / 2
    assert expected <= unrestricted_sum(size)


def main():
    production = block_builder(lambda height: production_limit(height, 4))
    capped = [block_builder(lambda height, width=width: min(production_limit(height, 4), width))
              for width in (2, 3, 4)]
    small_cases = 0
    for build in (production, *capped):
        for size in range(2, 11):
            block = build(size)
            verify_tables(block)
            verify_exhaustively(block)
            small_cases += 1

    large_cases = 0
    ratios = []
    for build in capped:
        verify_tables(build(1))
        for size in (15, 16, 31, 32, 63, 64, 127, 128, 255, 256, 511, 512, 1000, 1024):
            block = build(size)
            verify_tables(block)
            expected = mean(tuple(abs(value) for value in block.sorted_predictions))
            benchmark = unrestricted_sum(size)
            assert 0 < expected <= benchmark
            ratios.append(expected / benchmark)
            large_cases += 1

    assert all(production(size).residual == 0 for size in range(2, 11))
    assert all(build(16).residual > 0 for build in capped)
    print(f"Exact reversible word, centroid, loss, and work checks passed for {small_cases} configurations.")
    print(f"Exact loss recursions and work bounds passed for {large_cases} larger configurations through 1024 spins.")
    print(f"Finite capped-width tests retained {float(min(ratios)):.4f} to {float(max(ratios)):.4f} of unrestricted work.")


if __name__ == '__main__':
    main()
