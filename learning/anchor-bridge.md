# From Pauli circuits to work extraction

A spin battery can be uniform on every proper subset of its spins and still
have an overall preference for even parity. Its energy depends on each spin's
local polarization. The task is to turn the supplied global bias into local
polarizations. One model limits the number of T gates. A second model
limits the depth on a noisy line and allows arbitrary local unitaries.

The educational anchor is **John Watrous, *Understanding Quantum Information
and Computation***, the author's 498-page written edition
with a July 2025 preface, accessed 22 December 2026. [Course PDF](https://jhwatrous.github.io/UQIC.pdf)

| Read in Watrous | Use in this project |
| --- | --- |
| Chapter 9 and §9.4, density matrices and reduced states | Represent a parity-biased probability distribution as a diagonal density matrix. Use the partial trace to show that every proper subset is uniform. |
| [§10.1](https://jhwatrous.github.io/UQIC.pdf#page=294) and [§10.2](https://jhwatrous.github.io/UQIC.pdf#page=302), channels | Read a spin replacement as [uniform Pauli conjugation](https://jhwatrous.github.io/UQIC.pdf#page=312). This gives the survival factor of each nonidentity Pauli. |
| §§14.1 and 14.3, Pauli observables and Clifford operations | Read $`Z_i`$ as a site observable and $`Z_1\cdots Z_n`$ as one Pauli string. Use Clifford conjugation to follow the string through a circuit. |
| §6.3, classical computations on quantum computers | Compute and uncompute a Boolean weight comparator. Use the section on invertible functions to see why the map from a word to its full rank can act reversibly on the same wires. |
| §16.2, implementing gates with magic states | Identify the T gate and its role as a non-Clifford logical operation. The native gate model counts logical T gates and allows exact Cliffords. |

## Translate the notation

| Foundation | Project notation and meaning |
| --- | --- |
| Density matrix for a composite system | $`\rho_\eta=2^{-n}(I+\eta P)`$ on the battery, with $`P=Z_1\cdots Z_n`$ and $`0\lt\eta\le 1`$. |
| Observable and its expectation | $`Z_i`$ has value $`z_i=(-1)^{x_i}`$ on bit string $`x`$. The energy on that spin is $`\Delta(1-z_i)/2`$. |
| Unitary operation and conjugation | $`U\rho_\eta U^\dagger`$ is the output state. Tracking the conjugation $`UPU^\dagger`$ follows the deviation from the uniform state. |
| Standard-basis ancillary qubits | A clean ancillary register begins in $`\lvert 0\cdots0\rangle`$ and returns to it exactly. A Clifford can change the choice of pure stabilizer basis. |
| Phase gate $`T=\mathrm{diag}(1,e^{i\pi/4})`$ | Up to a global phase, it is a Bloch-angle $`\pi/4`$ rotation about $`Z`$. Clifford conjugation gives the same rotation about any nonidentity Pauli axis. |

At input, tracing out even one spin kills the parity term because
$`\mathrm{Tr}Z=0`$. Thus every site begins with zero polarization and
mean energy $`\Delta/2`$. In the noiseless model, work equals $`\Delta/2`$ times the sum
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
z_1\,\mathrm{sgn}(1+z_1z_2+z_1z_3)
=\mathrm{sgn}(z_1+z_2+z_3).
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

## Gather parity before noise washes it out

In the [line model](../science/parity-gathering.md), start with full parity
bias $`\eta=1`$ on $`n=2^m`$ spins. There are no helpers or measurements.
Each layer contains disjoint one-spin or neighboring two-spin unitaries.
Every spin, even an idle one, is replaced by $`I/2`$ with probability
$`p=c/(nm)`$ independently after each layer. Here $`c\gt0`$ is fixed.

The uniform mixture of the four Pauli conjugations kills each traceless
one-spin Pauli. Applying that mixture with probability $`p`$ therefore
multiplies a string of weight $`w`$ by $`(1-p)^w`$. The cost of moving a
string depends on its weight at each layer.

Start with four occupied sites. Merge the first pair onto site 2 and the
second pair onto site 3. A final CNOT puts both marks on one spin. The
weights after the layers are 2 and 1. The last gate earns
$`\Delta(1-p)^2/2`$, while the remaining polarization after its noise is
$`(1-p)^3`$. The difference in polarization units is heat exchanged with
the bath. It is excluded from gate work.

On [sixteen sites](../science/parity-gathering.md#sixteen-spins-in-eight-layers),
the weights are $`8,4,4,2,2,2,2,1`$. Why can a split never reduce the
intermediate sum below 24? Follow one occupied output on each gate,
keeping marks together once they meet. A mark carrying $`s`$ inputs needs
at least $`s/2`$ layers because a site's backward cone spans at most two
sites per layer of elapsed time. Summing over mergers counts each original
site once per ancestor. A balanced binary tree minimizes the sum of these
leaf depths. Its dyadic schedule reaches the minimum at depth $`n/2`$.

The last singleton contributes one more noise factor. The surviving bias is

```math
(1-p)^{n(m-1)/2+1}\longrightarrow e^{-c/2}.
```

## Make the work loss from sorting vanish

The fixed-accuracy T-count theorem allows a constant fractional loss.
For a sharp asymptotic work ratio on the line, let the retained label
width grow with the chain. With $`q=\lceil6\log_2(m+1)\rceil`$, the
total mean-square prediction error is at most $`8m/2^{q/2}`$.
This tends to zero. In the [inverse rank circuit](../science/parity-gathering.md#the-inverse-rank-circuit),
the errors of centered child observables on disjoint blocks combine by
averaging their squared norms. A local layer acting on at most $`2q`$
active labels per block adds at most $`2qp`$ in normalized
Hilbert–Schmidt norm. The full $`O(n)`$ depth, including routing and
synthesis, therefore adds only $`O(nqp)=o(1)`$.

The circuit fits the $`\lfloor n\sqrt m\rfloor`$ budget for sufficiently
large $`m`$. The [branching bound](../science/parity-gathering.md#why-coherent-branching-has-the-same-limit)
uses a forest of tracked paths and even spectral moments to cover circuits
that never gather to a single spin. The optimal fraction of noiseless
ergotropy tends to $`e^{-c/2}`$. The local circuit uses general rotations,
so this depth estimate alone gives no native T count.

Watrous supplies the foundations in states, channels and reversible
circuits. The [milestone map](milestones.md) connects them to the
support bound with workspace return, the two sorters and the separate
cost of moving parity through a noisy line.
