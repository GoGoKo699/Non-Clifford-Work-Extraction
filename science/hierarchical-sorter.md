# Linear T count without clean workspace

For any fixed $`\varepsilon\in(0,1)`$, there is a circuit on the supplied battery spins alone that extracts at least $`1-\varepsilon`$ of the unrestricted work using $`O_\varepsilon(n)`$ T gates for all sufficiently large $`n`$. The gates have exact Clifford+T implementations. The work loss comes from keeping a finite number of conditional-mean classes at each merge. There are no measurements, retries, additional qubits, or rotation approximation.

Combined with the [Pauli-support converse](converse.md), this gives the same order of optimal work with or without clean ancillary qubits:

```math
W_k^{\mathrm{battery\ only}}
=\Theta\!\left(\eta\Delta\sqrt{\min(n,k+1)}\right).
```

The [reversible majority circuit](majority-circuit.md) reaches the exact unrestricted value with clean workspace. The circuit here gives a fixed-fraction guarantee, with a constant in its gate count that depends on the requested fraction.

## Store a conditional mean in reversible rank order

Label a computational-basis word by signs $`z_i=(-1)^{x_i}`$. The following circuit specification uses a uniform classical word to analyze the conjugated parity operator. The actual battery input is the given parity-biased state.

Build a binary tree on the $`n`$ sites by splitting each block into two blocks of as nearly equal size as possible. For a block of size $`s`$, write $`X_s=s^{-1/2}\sum_{i=1}^s z_i`$ and assign height $`h=\lceil\log_2 s\rceil`$. A leaf keeps its one bit. For an internal node, let $`J_i`$ be the code of child $`i`$, let $`q_i`$ be its number of bits, and let $`s_i`$ be the child's size. Keep a table of the conditional means $`Y_i(j_i)=\mathbb E[X_{s_i}\mid J_i=j_i]`$. At the merge the two child codes are independent and uniformly distributed, so their ordered pairs have equal probability. Their prediction for the new normalized sum is

```math
A(j_1,j_2)=\sqrt{s_1/s}\,Y_1(j_1)+\sqrt{s_2/s}\,Y_2(j_2)
=\mathbb E[X_s\mid J_1,J_2].
```

Fix an integer $`Q\ge 4`$. At height $`h`$, retain

```math
q=\min\!\left\{q_1+q_2,\;Q+4\lceil\log_2(h+1)\rceil\right\}
```

bits. Sort the $`2^{q_1+q_2}`$ code pairs by their prediction values, breaking ties lexicographically. The map from a code pair to its full rank is a permutation of the same $`q_1+q_2`$ bits. The leading $`q`$ rank bits are the new code. Lower rank bits are still present on battery lines and need no initialization. Each new code label has exactly the same number of preimages, and its conditional mean is the average of the predictions in its rank interval. The tables are computed before compiling the circuit. Sort and average the conditional means of the unnormalized sums using exact rational arithmetic. At a given block size the means share a dyadic denominator. Its bit length grows by at most the number of discarded rank bits per level along each branch, so the exact numerators and denominators have polynomial bit length in the tree height. Tables and permutations can be reused at each repeated block size.

## Bound the loss from discarding rank bits

Write $`\delta_s=\mathbb E[(X_s-\mathbb E[X_s\mid J])^2]`$ for the mean-square error of a block's code. At a merge, conditional-expectation orthogonality and independence of the two children give

```math
\delta_s=\frac{s_1}{s}\delta_{s_1}+\frac{s_2}{s}\delta_{s_2}
+\mathbb E[(A-\mathbb E[A\mid J])^2].
```

The last term vanishes when the full rank is retained. Otherwise it is the mean-square loss of sorting the equally likely values of $`A`$ into $`K=2^q`$ equal-mass intervals. By Jensen's inequality, $`\mathbb E e^{tA}\le \mathbb E e^{tX_s}\le e^{t^2/2}`$ for real $`t`$, using the Rademacher moment-generating function for $`X_s`$.

Clip $`A`$ to $`[-R,R]`$, writing the clipped variable as $`A_R`$. The tail bound gives $`\mathbb E[(A-A_R)^2]\le4e^{-R^2/2}`$. In the ordered rank intervals let $`d_j`$ be the range of the clipped values. Then $`\sum_j d_j\le2R`$, and conditional variance on interval $`j`$ is at most $`d_j^2/4`$. Thus $`\mathbb E[(A_R-\mathbb E[A_R\mid J])^2]\le R^2/K`$. Conditional-mean projection is contractive on the orthogonal residual, so adding the clipped and residual estimates with $`R=\sqrt{2\log K}`$ gives

```math
\mathbb E[(A-\mathbb E[A\mid J])^2]
\le \frac{8+4\log K}{K}\le\frac{12}{\sqrt K}.
```

At any nontrivial quantization step of height $`h`$, this is at most $`12\,2^{-Q/2}(h+1)^{-2}`$. The heights strictly decrease down each branch, so the weighted recurrence gives $`\delta_s\le12\,2^{-Q/2}`$ uniformly in the block size.

## Convert the top rank bit into work

At the root keep the upper-versus-lower half of the full rank. Let the corresponding sign $`B`$ be $`+1`$ on the upper half and $`-1`$ on the lower half. The distribution of child predictions is symmetric. Indeed, this holds for a leaf, and the sorted list of a sum of two independent symmetric predictions has opposite entries at reflected ranks. Averaging equal rank intervals inherits that symmetry, including ties. Consequently $`\mathbb E[X_nB]=\mathbb E[AB]=\mathbb E|A|`$ at the root. Since the child-code prediction has mean-square error at most $`12\,2^{-Q/2}`$,

```math
\mathbb E[X_nB]\ge \mathbb E|X_n|-\sqrt{12\,2^{-Q/2}}.
```

For a normalized Rademacher sum, $`\mathbb E X_n^2=1`$ and $`\mathbb E X_n^4\le3`$. Hölder's inequality yields $`\mathbb E|X_n|\ge1/\sqrt3`$. Choosing $`\sqrt{12\,2^{-Q/2}}\le\varepsilon/\sqrt3`$ gives the desired fraction.

Let $`V`$ be the forward circuit of rank permutations, with the top rank bit on line $`j`$. Then $`V^\dagger(-Z_j)V`$ has diagonal values $`B`$. Use a Clifford parity compressor to map the supplied parity to $`Z_j`$, flip line $`j`$ with $`X_j`$, and apply $`V^\dagger`$. This makes the final parity deviation $`V^\dagger(-Z_j)V`$. Its mean work is $`(\eta\Delta/2)\sqrt n\,\mathbb E[X_nB]`$, compared with the full $`(\eta\Delta/2)\sqrt n\,\mathbb E|X_n|`$.

## Compile the finite permutations

A permutation on $`d`$ computational-basis bits is a product of fewer than $`2^d`$ transpositions. A transposition along a Gray path of length at most $`d`$ uses at most $`2d-1`$ exchanges of adjacent words. Each adjacent exchange is a multiply controlled NOT, with Pauli X gates to handle zero controls.

The controlled NOT can be expanded with dirty scratch. For a product $`p`$ of all but the last control, toggle a borrowed bit $`a`$ by $`p`$, use it as a Toffoli control with the last control, undo its toggle, and repeat the Toffoli. The net target toggle is $`p`$ times the last control, and $`a`$ is returned for every initial value. Recursing gives $`O(2^d)`$ exact Toffolis with at most $`d-1`$ borrowed bits. All maps are computational-basis permutations without phases, so these return statements hold coherently. This elementary compiler uses $`O(d4^d)`$ exact Toffolis per rank permutation. A Toffoli in turn has a constant-size exact Clifford+T decomposition.

At height $`h`$ a rank permutation acts on at most $`2Q+8\lceil\log_2 h\rceil`$ bits. Nodes of the same height are disjoint, and each has more than $`2^{h-1}`$ sites. Thus the total cost is bounded by $`n`$ times a convergent series whose terms are polynomial in $`h`$ times $`2^{-h}`$ for each fixed $`Q`$. The initial parity compression also uses $`O(n)`$ Clifford gates.

Below the root, borrow battery lines outside the current block. The block size is at most $`\lceil n/2\rceil`$, so there are at least $`d-1`$ such lines. At the root, the rank permutation acts on only $`O_\varepsilon(\log\log n)`$ code bits. All other battery lines are available as borrowed scratch and suffice for all sufficiently large $`n`$. Each temporary use returns the borrowed lines exactly, including when they are correlated with a child code.

For a budget of $`k`$, apply the same construction to a block of $`m`$ battery sites after parity compression and leave the other sites maximally mixed. Fix a desired fraction, such as $`1/2`$, and choose $`m`$ of order $`\min(n,k+1)`$ with a constant small enough for the gate budget. For the bounded cases below the construction threshold, Clifford parity compression gives $`\eta\Delta/2`$. This proves the stated order for every $`n`$ and $`k`$.
