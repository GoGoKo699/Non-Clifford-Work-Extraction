# From Pauli circuits to work extraction

A spin battery can be uniform on every proper subset of its spins and still
have an overall preference for even parity. Its energy depends on each spin's
local polarization. The task is to turn the supplied global bias into local
polarizations using a limited number of T gates.

The educational anchor is **John Watrous, *Understanding Quantum Information
and Computation***, the author-hosted written edition dated July 2025. Section
numbers refer to that edition. [Course PDF](https://jhwatrous.github.io/UQIC.pdf)

| Read in Watrous | Use in this project |
| --- | --- |
| Chapter 9 and §9.4, density matrices and reduced states | Represent a parity-biased probability distribution as a diagonal density matrix. Use the partial trace to show that every proper subset is uniform. |
| §§14.1 and 14.3, Pauli observables and Clifford operations | Read $`Z_i`$ as a site observable and $`Z_1\cdots Z_n`$ as one Pauli string. Use Clifford conjugation to follow the string through a circuit. |
| §6.3, classical computations on quantum computers | Compute and uncompute a Boolean weight comparator. Use the section on invertible functions to see why the map from a word to its full rank can act reversibly on the same wires. |
| §16.2, implementing gates with magic states | Identify the T gate and its role as a non-Clifford logical operation. This project counts logical T gates, with exact ideal Cliffords available. |

## Translate the notation

| Foundation | Project notation and meaning |
| --- | --- |
| Density matrix for a composite system | $`\rho_\eta=2^{-n}(I+\eta P)`$ on the battery, with $`P=Z_1\cdots Z_n`$ and $`0<\eta\le 1`$. |
| Observable and its expectation | $`Z_i`$ has value $`z_i=(-1)^{x_i}`$ on bit string $`x`$. The energy on that spin is $`\Delta(1-z_i)/2`$. |
| Unitary operation and conjugation | $`U\rho_\eta U^\dagger`$ is the output state. Tracking the conjugation $`UPU^\dagger`$ follows the deviation from the uniform state. |
| Standard-basis ancillary qubits | A clean ancillary register begins in $`\lvert 0\cdots0\rangle`$ and returns to it exactly. A Clifford can change the choice of pure stabilizer basis. |
| Phase gate $`T=\operatorname{diag}(1,e^{i\pi/4})`$ | Up to a global phase, it is a Bloch-angle $`\pi/4`$ rotation about $`Z`$. Clifford conjugation gives the same rotation about any nonidentity Pauli axis. |

At input, tracing out even one spin kills the parity term because
$`\operatorname{Tr}Z=0`$. Thus every site begins with zero polarization and
mean energy $`\Delta/2`$. The battery work equals $`\Delta/2`$ times the sum
of the output $`Z_i`$ expectations. The endpoint asks for mean energy decrease
under cyclic unitary control of the supplied battery. [Battery model](../science/model.md)

## The three-spin majority circuit

For three spins, the initial deviation is $`Z_1Z_2Z_3`$. Two CNOTs, with spins
2 and 3 as controls and spin 1 as target, transform it into $`Z_1`$. The
first spin now has mean polarization $`\eta`$, so this Clifford circuit
extracts $`\eta\Delta/2`$.

For the full three-spin sorter, follow the compressed $`Z_1`$ through two
more steps. A Toffoli flips spin 1 when both other spins are $`1`$ in the
computational basis. This multiplies the sign tracked by $`Z_1`$ by $`-1`$
only when both control signs are $`-1`$. Then two CNOTs controlled by spin 1
put the control signs into coordinates relative to spin 1. In the final
coordinates the bias has become

```math
z_1\,\operatorname{sgn}(1+z_1z_2+z_1z_3)
=\operatorname{sgn}(z_1+z_2+z_3).
```

The positive bias now lies on the four lowest-energy strings. Under uniform
counting of the eight strings, the absolute sum of the three signs averages
$`3/2`$. Multiplying this by $`\eta\Delta/2`$ gives $`3\eta\Delta/4`$ in
extracted work, the unrestricted three-spin value. This small sorter has a
single Toffoli in addition to its Clifford gates. For a larger odd active
block, compute a majority comparator coherently on the relative signs.
[Majority circuit](../science/majority-circuit.md)

## From the foundations to the theorem

- **Track the Paulis a circuit can reach.** Remove phases from the labels of
  Pauli strings, so their products correspond to binary addition. A
  Clifford permutes these labels linearly. A Pauli rotation either leaves a
  term alone or mixes it with its product by the rotation axis. Its axis
  can add at most one binary direction to the current span. The returned
  stabilizer directions must fit in the final span alongside the polarized
  battery sites. This supplies the finite-budget constraint.
  [Support bound](../science/converse.md)
- **Convert the count of reachable sites into a work bound.** Even when a
  circuit can polarize several sites, the spectrum of the battery state is
  unchanged by unitary control with exact pure workspace return. The best
  spectral assignment to the active magnetization gives a work bound
  proportional to the average absolute sum of that many fair signs. Its
  square-root growth yields the T-count requirement.
  [Energy bound](../science/converse.md)
- **Realize the optimal assignment without a large temporary register.**
  Count relative controls in blocks of logarithmic size. Reuse a temporary
  block counter and add each block's contribution to a logarithmic-width
  total. After the comparator controls the flip, reverse the weight
  computation. The construction keeps linear T count and returns the
  logarithmic-size clean workspace exactly.
  [Reversible weight and majority](../science/majority-circuit.md)
- **Read the workspace-free circuits in their correct gate models.** The
  tunable-rotation constructions work directly on the battery. One uses
  conditional rotations around a hub spin. Another rotates three active
  spins and uses Cliffords to expose their one-site polarizations. At
  $`\pi/4`$ the local rotations are exact T equivalents, giving a three-T
  improvement on a battery of at least three spins. For a general angle the
  native T cost depends on synthesis.
  [Ancilla-free circuits](../science/ancilla-free.md)

## Rank without any clean qubits

A full rank is a reversible encoding. Given a fixed order of all words on
$`d`$ bits, the map from a word to its $`d`$-bit rank is a permutation. During
extraction, the circuit can keep every rank bit on the same battery lines and
consult only the leading bits at the next merge. The leading bits partition
the uniform set of words into groups of equal size. Each label therefore has
exactly the same probability under uniform counting. Uniform counting is
used to analyze the parity deviation. The supplied battery retains its
specified parity bias.

Start with a balanced tree of battery blocks. A block's leading rank bits
form its code. Associate each code value with the conditional mean of the
block's normalized spin sum. At a parent, the child codes come from disjoint
sets of uniformly counted words. They are independent and uniform, so all
child-code pairs are equally likely. Sort these pairs by their conditional
mean for the parent sum and retain the leading rank bits as the parent's code.

For illustration, compress two single-spin codes to one rank bit. Their
normalized sum takes the ordered values $`-\sqrt{2},0,0,\sqrt{2}`$.
Each value in this list comes from one pair of signs. The leading rank bit
groups the first two and last two pairs, giving conditional means
$`-1/\sqrt{2}`$ and $`1/\sqrt{2}`$. The lower rank bit retains the identity of
the pair inside each group. The actual circuit keeps more bits at such small
blocks according to its accuracy schedule.

At a merge, the error in predicting the normalized sum comes from two parts.
The child codes have already lost some information about their individual
sums. Grouping the ordered pairs adds the mean-square spread within the new
rank intervals. These parts add in mean square by conditional-expectation
orthogonality. The number of retained bits grows slowly with the tree height.
The resulting within-interval errors are summable along any branch, so the
root prediction can be made uniformly accurate in the battery size. Its top
rank bit assigns opposite signs to the upper and lower halves. Symmetry turns
the resulting work calculation into the mean absolute value of the root
prediction. Bounding its difference from the true sum gives the prescribed
fraction of unrestricted work.

To compile a local rank permutation, a controlled flip can borrow a battery
bit whose initial value $`a`$ is arbitrary. Toggle it by a Boolean control
product $`p`$. Use the toggled value with the final control to toggle the
target. Undo the borrowed bit's toggle and then apply the target toggle once
more using the original value. The two target controls combine as
$`(a\oplus p)\oplus a=p`$. The borrowed bit returns for every basis input.
The gates are exact permutations, so the return is also valid on correlated
quantum states. The merges with larger codes occur less often toward the root.
This is what permits linear total T count even when each rank permutation is
compiled as a general finite reversible map.

The rank circuit gives any fixed fraction $`1-\varepsilon`$ of unrestricted
work with $`O_\varepsilon(n)`$ exact T gates on the battery alone. The
majority circuit gives the exact unrestricted work with $`O(n)`$ T gates and
$`O(\log n)`$ clean qubits returned in their initial states.
[Battery-only rank circuit](../science/hierarchical-sorter.md)

Watrous supplies density matrices, Pauli and Clifford operations, and
reversible simulation. The support count with exact workspace return, its
spectral conversion, and the majority and rank circuits are developed in
the project. The [milestone map](milestones.md) joins these steps into one route.
