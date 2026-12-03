"""Finite checks for the parity-biased spin battery, using Python 3.10+."""

from collections import defaultdict
from itertools import combinations, product
from math import asin, comb, cos, isclose, pi, sin, sqrt
from random import Random


TOLERANCE = 1e-12


def bit(word, position):
    return (word >> position) & 1


def flip(word, position):
    return word ^ (1 << position)


def parity(word):
    return word.bit_count() % 2


def rademacher_moment(spins):
    return sum(comb(spins, weight) * abs(spins - 2 * weight)
               for weight in range(spins + 1)) / 2**spins


class CounterCircuit:
    """Boolean operations into clean wires, each expressed as reversible gates."""

    def __init__(self, first_scratch):
        self.next_wire = first_scratch
        self.gates = []

    def clean_wire(self):
        position = self.next_wire
        self.next_wire += 1
        return position

    def one(self):
        target = self.clean_wire()
        self.gates.append((target, ()))
        return target

    def xor(self, first, second):
        target = self.clean_wire()
        self.gates.extend(((target, (first,)), (target, (second,))))
        return target

    def and_gate(self, first, second):
        target = self.clean_wire()
        self.gates.append((target, (first, second)))
        return target

    def or_gate(self, first, second):
        target = self.xor(first, second)
        self.gates.append((target, (first, second)))
        return target

    def add(self, first, second):
        """Add two equally wide, little-endian words."""
        result = [self.xor(first[0], second[0])]
        carry = self.and_gate(first[0], second[0])
        for one, other in zip(first[1:], second[1:]):
            propagate = self.xor(one, other)
            result.append(self.xor(propagate, carry))
            generate = self.and_gate(one, other)
            carry = self.xor(generate, self.and_gate(propagate, carry))
        return [*result, carry]

    def weight(self, wires):
        padded_count = 1 << (len(wires) - 1).bit_length()
        words = [[wire] for wire in wires]
        words.extend([self.clean_wire()] for _ in range(padded_count - len(words)))
        while len(words) > 1:
            words = [self.add(words[i], words[i + 1]) for i in range(0, len(words), 2)]
        return words[0]

    def at_least(self, wires, threshold):
        # The old flag compares the processed lower bits. The next higher bit
        # wins when it differs from the corresponding bit of the constant.
        flag = self.one()
        for position, wire in enumerate(wires):
            if bit(threshold, position):
                flag = self.and_gate(wire, flag)
            else:
                flag = self.or_gate(wire, flag)
        return flag


def majority_sorter(spins, active_spins):
    compress = [(0, (index,)) for index in range(1, spins)]
    if active_spins == 1:
        return compress, 0

    counter = CounterCircuit(spins)
    population = counter.weight(list(range(1, active_spins)))
    predicate = counter.at_least(population, (active_spins + 1) // 2)
    fanout = [(index, (0,)) for index in range(1, active_spins)]
    gates = [*compress, *counter.gates, (0, (predicate,)),
             *reversed(counter.gates), *fanout]
    return gates, counter.next_wire - spins


def ripple_add(source, accumulator, carry_in):
    """Reversibly add source into accumulator modulo their common size."""
    carries = [carry_in, *source[:-1]]
    stages = list(zip(source, accumulator, carries))
    gates = []
    for source_bit, output_bit, carry in stages:
        gates.extend(((output_bit, (source_bit,)), (carry, (source_bit,)),
                      (source_bit, (output_bit, carry))))
    for source_bit, output_bit, carry in reversed(stages):
        gates.extend(((source_bit, (output_bit, carry)), (carry, (source_bit,)),
                      (output_bit, (carry,))))
    return gates


def logarithmic_workspace_sorter(spins, active_spins):
    compress = [(0, (index,)) for index in range(1, spins)]
    if active_spins == 1:
        return compress, 0

    width = active_spins.bit_length()
    accumulator = list(range(spins, spins + width))
    first_scratch = spins + width
    max_wire = first_scratch
    total_population = []
    for start in range(1, active_spins, width):
        block = CounterCircuit(first_scratch)
        block_wires = list(range(start, min(start + width, active_spins)))
        subtotal = block.weight(block_wires)
        subtotal.extend(block.clean_wire() for _ in range(width - len(subtotal)))
        addition = ripple_add(subtotal, accumulator, block.clean_wire())
        total_population.extend([*block.gates, *addition, *reversed(block.gates)])
        max_wire = max(max_wire, block.next_wire)

    compare = CounterCircuit(first_scratch)
    predicate = compare.at_least(accumulator, (active_spins + 1) // 2)
    max_wire = max(max_wire, compare.next_wire)
    fanout = [(index, (0,)) for index in range(1, active_spins)]
    gates = [*compress, *total_population, *compare.gates, (0, (predicate,)),
             *reversed(compare.gates), *reversed(total_population), *fanout]
    return gates, max_wire - spins


def run_basis_permutation(gates, basis_word):
    for target, controls in gates:
        if all(bit(basis_word, control) for control in controls):
            basis_word = flip(basis_word, target)
    return basis_word


def check_majority_sorter(build_sorter, t_per_spin, workspace_bound):
    cases = 0
    for spins in range(2, 13):
        for active_spins in range(1, spins + 1, 2):
            gates, workspace = build_sorter(spins, active_spins)
            # Each Toffoli has an exact seven-T decomposition checked below.
            t_count = 7 * sum(len(controls) == 2 for _, controls in gates)
            assert t_count <= t_per_spin * active_spins
            assert workspace <= workspace_bound(active_spins)
            outputs = set()
            work_numerator = 0
            for word in range(2**spins):
                output = run_basis_permutation(gates, word)
                assert output >> spins == 0, (spins, active_spins, word)
                active_weight = (output & ((1 << active_spins) - 1)).bit_count()
                assert parity(word) == (active_weight > active_spins // 2)
                work_numerator += (-1)**parity(word) * (word.bit_count() - output.bit_count())
                outputs.add(output)
            assert len(outputs) == 2**spins
            work = work_numerator / 2**spins
            assert work == rademacher_moment(active_spins) / 2
            if active_spins == spins - (spins % 2 == 0):
                assert work == rademacher_moment(spins) / 2
            cases += 1
    return cases


def single_qubit_matrix(state, position, matrix):
    result = defaultdict(complex)
    for word, amplitude in state.items():
        source = bit(word, position)
        result[word] += matrix[source][source] * amplitude
        result[flip(word, position)] += matrix[1 - source][source] * amplitude
    return {word: amplitude for word, amplitude in result.items() if abs(amplitude) > TOLERANCE}


def hadamard(state, position):
    scale = 1 / sqrt(2)
    return single_qubit_matrix(state, position, ((scale, scale), (scale, -scale)))


def phase(state, position, angle):
    factor = complex(cos(angle), sin(angle))
    return {word: factor**bit(word, position) * amplitude for word, amplitude in state.items()}


def cnot(state, control, target):
    return {word ^ (bit(word, control) << target): amplitude for word, amplitude in state.items()}


def toffoli_native(state, first, second, target):
    state = hadamard(state, target)
    state = cnot(state, second, target)
    state = phase(state, target, -pi / 4)
    state = cnot(state, first, target)
    state = phase(state, target, pi / 4)
    state = cnot(state, second, target)
    state = phase(state, target, -pi / 4)
    state = cnot(state, first, target)
    state = phase(state, second, pi / 4)
    state = phase(state, target, pi / 4)
    state = hadamard(state, target)
    state = cnot(state, first, second)
    state = phase(state, first, pi / 4)
    state = phase(state, second, -pi / 4)
    return cnot(state, first, second)


def check_toffoli_native():
    for word in range(8):
        result = toffoli_native({word: 1}, 0, 1, 2)
        expected = word ^ ((bit(word, 0) & bit(word, 1)) << 2)
        assert set(result) == {expected}
        assert abs(result[expected] - 1) < TOLERANCE


def y_rotation(state, angle, control=None):
    """Rotate spin zero around Y, with optional sign from another spin's Z."""
    result = defaultdict(complex)
    for word, amplitude in state.items():
        sign = 1 if control is None else (-1)**bit(word, control)
        result[word] += cos(angle / 2) * amplitude
        result[flip(word, 0)] += sign * (-1)**bit(word, 0) * sin(angle / 2) * amplitude
    return result


def native_yz_rotation(state, control):
    """Implement exp(-i pi Y_0 Z_control / 8) up to a global phase."""
    state = phase(state, 0, -pi / 2)
    state = hadamard(state, 0)
    state = cnot(state, control, 0)
    state = phase(state, 0, pi / 4)
    state = cnot(state, control, 0)
    state = hadamard(state, 0)
    return phase(state, 0, pi / 2)


def rotation_circuit_work(spins, rotations, angle, native=False):
    energy_change = 0
    for word in range(2**spins):
        state = {word: 1}
        for control in range(1, spins):
            state = cnot(state, control, 0)
        for control in range(1, rotations + 1):
            if native:
                state = native_yz_rotation(state, control)
            else:
                state = y_rotation(state, angle, control)
        if native:
            state = phase(hadamard(state, 0), 0, pi)
        else:
            state = y_rotation(state, -pi / 2)
        for target in range(1, rotations + 1):
            state = cnot(state, 0, target)
        assert isclose(sum(abs(amplitude)**2 for amplitude in state.values()), 1,
                       abs_tol=TOLERANCE)
        final_energy = sum(output.bit_count() * abs(amplitude)**2
                           for output, amplitude in state.items())
        energy_change += (-1)**parity(word) * (word.bit_count() - final_energy)
    return energy_change / 2**spins


def check_rotation_circuits():
    cases = 0
    for spins in range(2, 8):
        for rotations in range(1, spins):
            angle = asin(1 / sqrt(rotations))
            expected = rotations * sin(angle) * cos(angle)**(rotations - 1) / 2
            work = rotation_circuit_work(spins, rotations, angle)
            assert isclose(work, expected, abs_tol=TOLERANCE)
            assert work <= rademacher_moment(rotations) / 2 + TOLERANCE
            cases += 1
    work = rotation_circuit_work(4, 3, pi / 4, native=True)
    assert isclose(work, 3 / (4 * sqrt(2)), abs_tol=TOLERANCE)
    assert work > rademacher_moment(2) / 2
    return cases, work


def complete_graph_cz(state, spins):
    for position in range(spins):
        state = phase(state, position, pi / 2)
    for control in range(1, spins):
        state = cnot(state, control, 0)
    state = phase(state, 0, -pi / 2)
    for control in reversed(range(1, spins)):
        state = cnot(state, control, 0)
    return state


def individual_x_rotation_work(spins, angles, native=False):
    energy_change = 0
    for word in range(2**spins):
        state = {word: 1}
        for position, angle in enumerate(angles):
            if native:
                state = hadamard(state, position)
                state = phase(state, position, pi / 4)
                state = hadamard(state, position)
            else:
                same = cos(angle / 2)
                other = -1j * sin(angle / 2)
                state = single_qubit_matrix(state, position, ((same, other), (other, same)))
        state = complete_graph_cz(state, spins)
        for position in range(len(angles)):
            state = phase(state, position, pi / 2)
            state = hadamard(state, position)
        final_energy = sum(output.bit_count() * abs(amplitude)**2
                           for output, amplitude in state.items())
        energy_change += (-1)**parity(word) * (word.bit_count() - final_energy)
    return energy_change / 2**spins


def check_individual_rotations():
    cases = 0
    for spins in range(2, 8):
        for rotations in range(1, spins + 1):
            angle = asin(1 / sqrt(rotations))
            expected = rotations * sin(angle) * cos(angle)**(rotations - 1) / 2
            assert isclose(individual_x_rotation_work(spins, [angle] * rotations), expected,
                           abs_tol=TOLERANCE)
            cases += 1
    for spins in range(3, 8):
        work = individual_x_rotation_work(spins, [pi / 4] * 3, native=True)
        assert isclose(work, 3 / (4 * sqrt(2)), abs_tol=TOLERANCE)
    return cases


def check_three_t_pauli_patterns():
    """Enumerate the commutation forms on four independent Pauli labels."""
    pairs = list(combinations(range(4), 2))
    patterns_with_triples = []
    for pattern in product((0, 1), repeat=len(pairs)):
        rows = [0] * 4
        for (first, second), is_anticommuting in zip(pairs, pattern):
            if is_anticommuting:
                rows[first] ^= 1 << second
                rows[second] ^= 1 << first

        def symplectic_row(label):
            result = 0
            for generator, row in enumerate(rows):
                if bit(label, generator):
                    result ^= row
            return result

        # Store the exponent of 1/sqrt(2) in each coefficient magnitude.
        support = {1: 0}
        for axis in range(1, 4):
            next_support = {}
            for label, exponent in support.items():
                if bit(symplectic_row(label), axis):
                    next_support[label] = exponent + 1
                    next_support[flip(label, axis)] = exponent + 1
                else:
                    next_support[label] = exponent
            support = next_support

        triples = []
        for labels in combinations(support, 3):
            if all(not parity(symplectic_row(first) & second)
                   for first, second in combinations(labels, 2)):
                triples.append(labels)
        if triples:
            patterns_with_triples.append(pattern)
            assert all(support[label] == 3 for labels in triples for label in labels)
    assert patterns_with_triples == [(1, 1, 1, 0, 0, 0)]


def pauli_product(first, second):
    first_x, first_z = first
    second_x, second_z = second
    x = first_x ^ second_x
    z = first_z ^ second_z
    exponent = ((first_x & first_z).bit_count() + (second_x & second_z).bit_count()
                - (x & z).bit_count() + 2 * parity(first_z & second_x))
    return (x, z), 1j**(exponent % 4)


def conjugate_pauli_rotation(expansion, axis, angle):
    result = defaultdict(complex)
    for label, coefficient in expansion.items():
        anticommute = parity((axis[0] & label[1]) ^ (axis[1] & label[0]))
        if anticommute:
            multiplied, phase_factor = pauli_product(axis, label)
            result[label] += cos(angle) * coefficient
            result[multiplied] -= 1j * sin(angle) * phase_factor * coefficient
        else:
            result[label] += coefficient
    return {label: coefficient for label, coefficient in result.items()
            if abs(coefficient) > TOLERANCE}


def binary_rank(labels, spins):
    pivots = {}
    for x, z in labels:
        vector = x | (z << spins)
        while vector:
            pivot = vector.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = vector
                break
            vector ^= pivots[pivot]
    return len(pivots)


def check_pauli_support():
    random = Random(961)
    cases = 0
    for spins, rotations in product(range(2, 7), range(7)):
        for _ in range(24):
            expansion = {(0, (1 << spins) - 1): 1.0}
            for _ in range(rotations):
                axis = (random.randrange(2**spins), random.randrange(2**spins))
                angle = random.choice((pi / 4, .31, -.63))
                expansion = conjugate_pauli_rotation(expansion, axis, angle)
            assert binary_rank(expansion, spins) <= rotations + 1
            assert all(abs(coefficient.imag) < TOLERANCE for coefficient in expansion.values())
            assert isclose(sum(abs(coefficient)**2 for coefficient in expansion.values()), 1,
                           abs_tol=TOLERANCE)
            local_coefficients = [expansion.get((0, 1 << position), 0) for position in range(spins)]
            active = sum(abs(coefficient) > TOLERANCE for coefficient in local_coefficients)
            assert active <= min(spins, max(1, rotations))
            assert abs(sum(local_coefficients)) <= rademacher_moment(active) + TOLERANCE
            cases += 1
    return cases


def main():
    check_toffoli_native()
    majority_cases = check_majority_sorter(majority_sorter, 56, lambda spins: 16 * spins)
    logarithmic_cases = check_majority_sorter(logarithmic_workspace_sorter, 112,
                                              lambda spins: 16 * spins.bit_length())
    rotation_cases, three_t_work = check_rotation_circuits()
    individual_cases = check_individual_rotations()
    check_three_t_pauli_patterns()
    pauli_cases = check_pauli_support()
    print("Exact seven-T Toffoli passed on all eight basis inputs.")
    print(f"Reversible majority and clean workspace return passed for {majority_cases} sizes.")
    print(f"Reused block workspace and exact work passed for {logarithmic_cases} sizes.")
    print(f"Tunable rotation circuit passed for {rotation_cases} sizes.")
    print(f"Individual X-rotation circuit passed for {individual_cases} sizes.")
    print(f"Three native T gates extract {three_t_work:.9f} work at unit bias and gap.")
    print("All 64 independent-label commutation patterns verified for three T gates.")
    print(f"Pauli-support and energy bounds passed for {pauli_cases} seeded circuits.")


if __name__ == "__main__":
    main()
