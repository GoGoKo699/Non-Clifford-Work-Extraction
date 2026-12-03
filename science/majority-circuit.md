# Exact work extraction by reversible majority

Parity compression transfers the entire bias to one spin. The sorter then turns its sign into the majority sign of a controllable set of spins. This reaches the spectral work bound while retaining the reversibility of the underlying Boolean computation.

## From parity to the energy sign

Apply CNOTs with each qubit $`j\ge2`$ as control and qubit 1 as target. Under conjugation they send $`Z_1\cdots Z_n`$ to $`Z_1`$. This uses $`n-1`$ Clifford gates and no ancillary qubits.

Let $`m\le n`$ be odd. Write $`z_i\in\{-1,1\}`$ for the basis sign of qubit $`i`$. Use a reversible controlled flip of qubit 1 to multiply its bias sign by

```math
f(z_2,\ldots,z_m)=\operatorname{sgn}\left(1+\sum_{i=2}^m z_i\right).
```

This maps the deviation $`Z_1`$ to the diagonal function $`z_1f(z_2,\ldots,z_m)`$. Apply CNOTs from qubit 1 to the other active qubits. Their conjugation replaces each argument $`z_i`$ of $`f`$ by $`z_1z_i`$. Thus the final deviation in the active block is

```math
z_1\operatorname{sgn}\left(1+z_1\sum_{i=2}^m z_i\right)
=\operatorname{sgn}\left(\sum_{i=1}^m z_i\right).
```

The unused spins are maximally mixed and independent of the active block at output. The mean decrease is $`\eta\Delta\,\mathbb E|S_m|/2`$. For odd $`n`$ use $`m=n`$. For even $`n`$ use $`m=n-1`$. Indeed, conditional on an odd integer $`S_{n-1}`$,

```math
\tfrac12\bigl(|S_{n-1}+1|+|S_{n-1}-1|\bigr)=|S_{n-1}|.
```

The selected output therefore gives the full unrestricted mean work in both cases. The identity also explains why sorting all tied zero-energy deviations is unnecessary when the active count is even.

## A native circuit with logarithmic clean workspace

In bit notation the condition $`f=-1`$ is that the number of negative signs among qubits 2 through $`m`$ exceeds half the active count. Use the following exact arithmetic, with special case $`m=1`$ requiring only parity compression.

1. Divide the $`m-1`$ controls into blocks of at most $`B=\lceil\log_2 m\rceil`$.
2. Compute each block weight into clean workspace using a balanced tree of reversible adders. A level that adds $`\ell`$-bit partial weights has $`O(B/2^\ell)`$ adders. Each addition into an initially zero output can retain its inputs and use $`O(\ell)`$ gates and bits, by keeping a ripple carry and uncomputing it. Summing over levels uses $`O(B)`$ Toffoli and Clifford gates and $`O(B)`$ scratch bits.
3. Add the block weight to a reusable $`O(\log m)`$-bit accumulator with an in-place reversible ripple-carry adder, then undo the block weight computation. The addend is preserved by the adder, so the block scratch clears. Zero padding, when needed, costs at most $`O(\log m)`$ clean bits.
4. Compute a threshold flag by reversible comparison with the known constant, flip the hub bit on that flag, and erase the flag. Reverse the block schedule to erase the accumulator. The controls used for the arithmetic are unchanged by the hub flip.

Each block costs $`O(\log m)`$ gates and there are $`O(m/\log m)`$ blocks for $`m\ge3`$. The sorter after parity compression therefore uses $`O(m)`$ Toffoli and Clifford gates, $`O(\log m)`$ clean qubits, and exactly restores every work bit. Replacing each Toffoli by a constant-size exact Clifford+T decomposition gives $`O(m)`$ T gates. The whole circuit including parity compression uses $`O(n+m)`$ Clifford gates under the all-to-all connectivity convention. Classical circuit generation is deterministic from $`n,m`$ and needs no oracle. These bounds count gates and clean space. They do not price physical work expended by the driving apparatus or claim the same depth under nearest-neighbor routing.
