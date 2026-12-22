# Parity gathering on a noisy line

On a line, gathering a parity onto one spin has an exact cost in summed Pauli weight. A reversible circuit can spend that cost once and convert almost all the surviving bias into work. For the noise and depth below, arbitrary coherent branching gives the same limiting optimum.

## Work under local noise

Take $`n=2^m`$ spins, $`m\ge1`$, in the [parity battery](model.md) with $`\eta=1`$. Write $`M=\sum_i Z_i`$. The Hamiltonian and initial state are

```math
\begin{aligned}
H&=\frac{\Delta}{2}(nI-M),\\
\rho_0&=2^{-n}(I+Z^{\otimes n}).
\end{aligned}
```

Here $`\Delta\gt0`$. We allow disjoint one-site and adjacent two-site unitaries on the open line. Each layer is followed by independent replacements of each spin by $`I/2`$ with probability $`p`$, including idle sites. The circuit has no other spins, measurements, resets or error record. The resource here is depth with arbitrary local unitaries. The [native T bounds](converse.md) concern a separate gate model.

Fix $`c\gt0`$ and take $`m`$ large enough for $`p\lt1`$. The noise probability and layer budget are

```math
p=\frac{c}{nm},\qquad
T=\lfloor n\sqrt m\rfloor .
```

**Work limit.** The optimum net mean work from gates alone satisfies

```math
\lim_{m\to\infty}\frac{W^*_{\mathrm{gates}}}{W_{\mathrm{erg}}}
=e^{-c/2}.
```

A circuit of depth $`O(n)`$ attains this limit. We give the construction and the geometric bound used in the [all-unitary converse](https://github.com/GoGoKo699/Noise-Limited-Work-Extraction/blob/7b1b563eb9ee7151bf2cb4ebd3dd0494f1581557/science/parity-work.md).

Let $`\tau`$ denote normalized trace and $`A=2^n\rho-I`$ the deviation. Initially $`A`$ has equally many eigenvalues of each sign $`\pm1`$, and $`\tau(MA)=0`$. Assigning the positive deviations to the upper half of the magnetization spectrum, splitting zero ties evenly, gives the unrestricted noiseless ergotropy

```math
W_{\mathrm{erg}}=\frac{\Delta}{2}\tau|M|
=\frac{\Delta}{2}\mathbb E|S_n|.
```

Here $`S_n`$ is a sum of $`n`$ independent fair signs. The central limit theorem and the bounded second moment of $`S_n/\sqrt n`$ give $`\mathbb E|S_n|\sim\sqrt{2n/\pi}`$.

Let $`\widetilde L_s`$ and $`L_s`$ be the polarization $`\tau(MA)`$ just before and after the noise on layer $`s`$. Since $`L_s=(1-p)\widetilde L_s`$ and $`L_0=0`$, a circuit of depth $`D\le T`$ gives

```math
\begin{aligned}
\frac{2W_{\mathrm{gates}}}{\Delta}
&=\sum_{s=1}^D(\widetilde L_s-L_{s-1})\\
&=L_D+p\sum_{s=1}^D\widetilde L_s .
\end{aligned}
```

The second term removes the energy change caused by the bath. Replacement is a uniform Pauli twirl, so all steps contract the normalized Hilbert–Schmidt norm $`\|A\|_2=\sqrt{\tau(A^\dagger A)}`$. By Cauchy–Schwarz, $`|\widetilde L_s|\le\sqrt n`$. The correction therefore has magnitude at most $`pT\sqrt n=o(\sqrt n)`$. Identity padding preserves gate work exactly.

## Exact cost of gathering

A support path starts with all sites occupied. On each gate, the path takes the identity restriction to itself and a nonidentity restriction to any nonidentity restriction on the same gate. This follows from preservation of the identity and traceless subspaces by conjugation. Each allowed transition of a single Pauli can also be realized by a Clifford on the gate. The rule permits a mark to split into two or move to its neighbor.

Write $`w_t`$ for the occupied count after layer $`t`$. **Gathering bound.** A singleton at depth $`D`$ requires $`D\ge n/2`$. For every such $`D`$, the minimum over singleton positions and support paths is

```math
\min\sum_{t=1}^{D-1}w_t
=D-n+\frac{n}{2}\log_2 n.
```

To prove this, track all original marks. In each gate with tracked inputs, choose one occupied output for all those inputs. Marks that meet then stay together. The tracked count never exceeds the actual weight. At a singleton it has produced a binary merger tree with $`n`$ leaves.

One site at time $`t\ge1`$ has a backward cone contained in at most $`2t`$ consecutive sites. The first step reaches at most two sites and each further step extends each end by at most one. Thus the root requires $`D\ge n/2`$ and a merger $`v`$ of $`s_v`$ original leaves occurs at time $`t_v\ge s_v/2`$. Each merge contributes one extra tracked mark until its own layer, exclusive. Consequently

```math
\begin{aligned}
\sum_{t=1}^{D-1}w_t
&\ge D-1+\sum_v(t_v-1)\\
&\ge D-n+\tfrac12\sum_v s_v .
\end{aligned}
```

The last sum of leaf counts equals the sum of the leaf depths. For depths $`h_i`$, Kraft's equality $`\sum_i 2^{-h_i}=1`$ and Jensen's inequality give average depth at least $`\log_2 n`$.

For equality, gather any dyadic interval of length $`b\ge2`$ to either central site in $`b/2`$ layers. At $`b=2`$ choose the CNOT direction so that the product of two Z factors becomes the desired single Z. For $`b\ge4`$, gather both halves in parallel, each ending at the central site of its half nearer the shared boundary. Move both factors inward by $`b/4-1`$ SWAP layers and merge by CNOT. Every merge attains its earliest time and the tree is balanced. On the full chain, append idle layers for any $`D\gt n/2`$.

## Sixteen spins in eight layers

Number sites from the left. The recursive construction gives the following example.

| Layer | Occupied sites | Weight |
| --- | --- | --- |
| 0 | All 16 | 16 |
| 1 | 2, 3, 6, 7, 10, 11, 14, 15 | 8 |
| 2 | 3, 6, 11, 14 | 4 |
| 3 | 4, 5, 12, 13 | 4 |
| 4 | 5, 12 | 2 |
| 5 | 6, 11 | 2 |
| 6 | 7, 10 | 2 |
| 7 | 8, 9 | 2 |
| 8 | 8 | 1 |

The seven intermediate weights total **24**. Noise after the final CNOT raises the exponent to **25**. The [support dynamic program](../verification/check_gathering.py) independently minimizes over all support transitions including splits. Only sites 8 and 9 can finish in eight layers, with the same minimum.

In general a Pauli of weight $`w`$ acquires the factor $`(1-p)^w`$ in one noise step. At the shortest gathering depth the state deviation on the full battery is therefore

```math
\begin{aligned}
A_{n/2}&=\alpha_n Z_j,\\
\alpha_n&=(1-p)^{n(m-1)/2+1}\\
&\longrightarrow e^{-c/2},
\end{aligned}
```

where $`j`$ is the chosen central site.

## The inverse rank circuit

The [battery-only rank sorter](hierarchical-sorter.md) predicts magnetization from reversible labels. Here we let its precision grow with $`m`$ so that the relative work loss vanishes. The forward direction below defines a permutation. We run its inverse on the gathered battery.

### Predict the sign of the sum

Analyze a uniform basis word with signs $`z_i=(-1)^{x_i}`$. For a block of size $`b`$, write $`X_b=b^{-1/2}\sum_i z_i`$ on that block. A leaf keeps its one bit. At a merge of equal blocks use their labels $`J_1,J_2`$, their conditional means $`f_i=\mathbb E[X_{b/2}\mid J_i]`$, and the prediction

```math
F=\frac{f_1+f_2}{\sqrt2}
=\mathbb E[X_b\mid J_1,J_2].
```

Order all label pairs by increasing $`F`$, breaking ties lexicographically. Replace the pair by its full binary rank starting at zero. Retain as the next label $`J`$ the leading $`q`$ bits, or all bits if fewer are present, where

```math
q=\lceil6\log_2(m+1)\rceil,\qquad K=2^q .
```

Each full rank map is a permutation. Retired bits stay on the battery and subsequent forward gates move them only by SWAPs. Labels on disjoint blocks are independent and uniform, so the conditional means are averages of consecutive equal-size rank bins. Tables may be computed exactly from unnormalized sums using rational arithmetic at each height.

When bits are retired, conditional Jensen gives $`\mathbb E F^4\le\mathbb E X_b^4\le3`$. Clip $`F`$ to the interval $`[-K^{1/4},K^{1/4}]`$ for the analysis. The expected squared clipping error is at most $`3/\sqrt K`$. The clipped ranges in the $`K`$ ordered bins sum to at most $`2K^{1/4}`$. Each within-bin variance is at most one quarter of the squared range. Averaging therefore gives at most $`1/\sqrt K`$. Since the residual of conditional expectation is a contraction, the squared triangle bound gives

```math
\mathbb E(F-\mathbb E[F\mid J])^2
\le 8/\sqrt K.
```

With no retired bits this loss is zero. The two child residuals are independent and centered, and their normalized sum is orthogonal to every function of the joint labels. Thus each merge adds the displayed loss to the average of the two child mean-square errors. Over $`m`$ heights the error is at most $`8m/\sqrt K=o(1)`$.

At every height the sorted prediction list has opposite values at reflected ranks, by symmetry at the leaves and preservation under addition and equal-bin averaging. Let $`B`$ be positive one on the upper rank half at the root and negative one on the lower half. It agrees with the sign of the root prediction apart from zeros. Hence

```math
\begin{aligned}
\mathbb E[X_n B]&=\mathbb E|F_{\mathrm{root}}|\\
&\ge\mathbb E|X_n|-o(1).
\end{aligned}
```

Finish the forward permutation by routing its most significant rank bit to $`j`$ and flipping it. This makes the value of $`Z_j`$ on the forward output equal to $`B`$.

### Local depth and noisy execution

Within each parent block of size $`b`$, route the retained wires to a contiguous segment by odd-even transposition sorting of fixed destination labels. This takes at most $`b`$ disjoint SWAP layers and runs in parallel on equal blocks. Summing over heights and routing the final bit costs $`O(n)`$ layers.

A rank permutation on $`u\le2q`$ wires uses fewer than $`2^u`$ transpositions. Exchange the endpoints of a Gray path by swapping consecutive words along it and retracing all but the last swap. Each such word swap is a multiply controlled X surrounded by any needed flips of zero controls. Hadamards on its target convert the all-ones controlled phase into this controlled X. The phase is

```math
\exp\!\left(i\pi\prod_{i=1}^u\frac{I-Z_i}{2}\right).
```

Expanding gives at most $`2^u`$ commuting Z-string rotations. Omit the global phase. Compute each nonempty string parity onto one of its own wires, rotate and uncompute, using internal SWAPs as needed. This costs $`O(4^u\,\mathrm{poly}(u))`$ layers per height without helpers. The total synthesis depth is polynomial in $`m`$, hence $`o(n)`$.

Let $`\mathcal E`$ be the physical inverse circuit with noise after every layer. Its final polarization on the gathered state is

```math
\alpha_n\sqrt n\,\tau\!\left[Z_j\mathcal E^\dagger(X_n)\right],
```

where $`X_n=M/\sqrt n`$ as a diagonal operator. In the adjoint, the forward layers act in order with noise **before** each layer. In the ideal circuit the coefficient of $`Z_j`$ equals $`\mathbb E[X_n B]`$.

To bound its change, take normalized partial trace over each retired label as soon as it leaves the active set. This is a projection used in computing the coefficient. It commutes with all subsequent operations on the retained labels, tracking SWAPs as relabelings, and independent noise on retired labels preserves their trace. It is valid even for correlated, nondiagonal observables. In the ideal calculation this projection averages each rank bin.

All reduced observables are centered. The incoming observable of a parent is the sum of its child observables divided by $`\sqrt2`$. The child errors on disjoint blocks are orthogonal, so the incoming squared error is their average. In each block the ideal reduced observable has 2-norm at most one. At every routing or synthesis step at most $`2q`$ labels are active in that block. Product noise differs from the identity on them by at most

```math
1-(1-p)^{2q}\le2qp
```

in induced 2-norm, by its Pauli eigenvalues. Each noisy step contracts the existing error and adds at most this much new error. The final route and flip obey the same bound. Summing over depth gives coefficient error $`O(nqp)=o(1)`$. In particular, replacements on idle spins are included.

The gather and inverse sorter together fit in $`O(n)`$ layers. Their polarization is at least $`\alpha_n(\mathbb E|S_n|-o(\sqrt n))`$. The heat estimate above yields the claimed limiting work fraction as a lower bound.

## A forest bound for capped weights

A circuit can branch and leave many occupied sites at the end. To constrain such behavior, consider a strip of length $`\ell`$ initially fully occupied and a horizon $`d`$. Its core omits $`d`$ sites at either end. Write $`w_t`$ for the weight in the core only.

Fix integers $`R\gt4`$ and $`a\ge1`$ with $`Ra\le d`$. Exclude $`d+Ra`$ sites at either end and mark every $`2a`$-th site of the remaining nonempty interval starting at the first one. The number marked is

```math
K_a=\left\lceil\frac{\ell-2d-2Ra}{2a}\right\rceil.
```

**Forest bound.** Every support path obeys

```math
\sum_{a\lt t\le Ra}\min(w_t,K_a)
\ge aK_a(\log_2 R-2).
```

Track just these marks by the merger rule. Up to time $`Ra`$ they stay in the core. To merge $`s_v`$ marks, a backward cone must span at least $`2a(s_v-1)+1`$ sites, forcing $`t_v\ge a(s_v-1)+1`$. In particular all marks are distinct at time $`a`$.

Write $`K=K_a`$ and let $`f`$ be the number of trees remaining at $`Ra`$. The tracked count never exceeds either $`w_t`$ or $`K`$. Its sum over the interval is

```math
a(R-1)f+\sum_v(t_v-a-1).
```

The forest has $`K-f`$ mergers. Kraft's sum over its leaf depths equals $`f`$, so $`\sum_v s_v\ge K\log_2(K/f)`$. The count sum is therefore at least

```math
a\big[(R+1)f+K\log_2(K/f)-2K\big].
```

Using $`x-\log_2 x\ge0`$ at $`x=(R+1)f/K`$ proves the bound. This argument needs no assumption on final support.

## Why coherent branching has the same limit

A bound on a single gathered Pauli alone cannot control a superposition. The [proof for arbitrary unitaries](https://github.com/GoGoKo699/Noise-Limited-Work-Extraction/blob/7b1b563eb9ee7151bf2cb4ebd3dd0494f1581557/science/parity-work.md) uses the forest bound in three steps.

1. Split the chain into $`2^{\lfloor\log_2 m\rfloor}`$ equal strips of length $`\ell`$ and take $`d=\lfloor\ell/m\rfloor`$. Condition on the first $`d`$ layers of Pauli errors outside their cores. Pulling the remaining errors back through the fixed unitary prefixes confines each to its own strip. Up to one final conjugation the conditioned deviation factors, so its normalized even moments multiply.
2. Couple squared Pauli coefficients across each layer by the occupied gate pattern, whose total mass is conserved under conjugation. Noise removes mass. For surviving paths apply the forest bound at $`a=1,R,R^2,\ldots`$ up to $`Ra\le d`$. A spectral estimate combines these capped weights with a small multiple of the quadratic loss to bound the loss of each fixed even moment. The caps keep the error controlled on strips whose deviations are nearly of unit magnitude.
3. The resulting bound is $`\limsup_m\|A_T\|_r\le e^{-c/2}`$ for every fixed even $`r\ge2`$, with $`\|A\|_r=(\tau|A|^r)^{1/r}`$. Use Hölder against $`M/\sqrt n`$ with exponent $`r/(r-1)`$. First let $`m`$ grow and then let $`r`$ grow. The conjugate norm tends to the absolute first moment $`\sqrt{2/\pi}`$ of the standard normal, exactly the ergotropy constant.

Together with the heat estimate this gives the matching upper bound. The result leaves open finite-size improvements over gathering followed by sorting.
