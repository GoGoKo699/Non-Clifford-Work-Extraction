# Work extraction without clean workspace

The circuit below transforms the parity bias into local energy decreases without extra qubits. The exact small-budget native example and the large-budget approximation have different angle requirements.

## A star of conditional rotations

First compress the global parity to $`Z_1`$ with CNOTs. Choose $`q`$ target battery spins, indexed by 2 through $`q+1`$, where $`1\le q\le n-1`$. Around the hub spin apply a fixed Clifford rotation about $`Y_1`$ and one rotation about $`Y_1Z_j`$ of angle $`\theta`$ per target. The convention for a rotation about $`P\,`$ is $`\exp(-i\theta P/2)`$. Choose the hub offset $`-\pi/2`$. The conditional rotations commute, so for fixed target signs the total angle is $`\theta\sum_j z_j-\pi/2`$.

In the conjugated deviation operator the diagonal hub term is $`Z_1\sin(\theta\sum_j Z_j)`$. The term involving $`X_1`$ is off-diagonal and never contributes to the energy, including after the final CNOTs from the hub to each target. Those CNOTs map $`Z_1Z_j`$ to $`Z_j`$. The coefficient for each output-site $`Z_j`$ is the uniform sign average of $`z_j\sin(\theta\sum_\ell z_\ell)`$. Factor the corresponding complex exponential over the signs to obtain

```math
\mathbb E\!\left[z_j\sin\!\left(\theta\sum_\ell z_\ell\right)\right]
=\sin\theta\,\cos^{q-1}\!\theta .
```

The hub has zero mean because the sine is odd under simultaneous inversion of the target signs. Independent untreated battery spins remain maximally mixed. The extracted work is thus

```math
W=\frac{\eta\Delta}{2}\,q\sin\theta\,\cos^{q-1}\!\theta .
```

For $`q\ge2`$, set $`\sin^2\theta=1/q`$ and take the angle in the first quadrant. The achieved work is

```math
\frac{\eta\Delta}{2}\sqrt q\left(1-\frac1q\right)^{(q-1)/2}.
```

For $`q=1`$, choose the angle $`\pi/2`$ and obtain $`\eta\Delta/2`$. The ratio of this construction's large-$`q`$ work to the [finite upper bound](converse.md) with $`q`$ Pauli rotations tends to $`\sqrt{\pi/(2e)}`$. This uses $`q`$ continuously tunable two-qubit Pauli rotations and $`O(n+q)`$ Clifford gates. The support converse also applies in this gate model.

## A strict improvement with three T gates

An alternative construction acts on the original parity without first isolating a hub. Apply single-spin $`X`$ rotations of angle $`\theta`$ on $`q`$ active spins. In the Pauli expansion of the new deviation, each term obtained by changing exactly one site from $`Z_i`$ to $`-Y_i`$ has coefficient $`\sin\theta\cos^{q-1}\theta`$. Complete-graph controlled-Z conjugation strips the other $`Z`$ factors from every such term. A one-qubit Clifford on each active spin maps $`-Y_i`$ to $`Z_i`$. No other term maps to these observables because Clifford conjugation is a bijection on Pauli labels. Inactive sites have no local $`Z`$ bias since all terms before the final Clifford have support on the active spins, and the inverse images of inactive $`Z`$ operators remain single-site.

The complete-graph phase requires only linear Clifford count. Apply $`S`$ to each spin. Use CNOTs to compute the computational-basis parity into one of the spins, apply $`S^\dagger`$ there, and undo the CNOTs. A basis string of weight $`w`$ gets phase $`i^{w-(w\bmod 2)}=(-1)^{\binom w2}`$, exactly the complete-graph controlled-Z phase. This construction gives the same yield as the star for $`q\le n`$ and uses only single-qubit non-Clifford rotations.

At $`q=3`$ take $`\theta=\pi/4`$. Each rotation is a Clifford conjugate of one T gate up to global phase. For every $`n\ge3`$ the resulting exact work is $`3\eta\Delta/(4\sqrt2)`$, strictly above $`\eta\Delta/2`$. The support bound rules out an improvement with two T gates, including when stabilizer ancillas are supplied and returned. At $`n=2`$ the Clifford optimum is already unrestricted work.

### Optimality at three T gates on the battery alone

An ancilla-free circuit with three T gates can contribute at most three active battery observables by the [support bound](converse.md). If it has two or fewer, its work is at most the Clifford optimum. With three active observables, the span of the parity label and three rotation axes must have rank four. A rank-three span would be spanned by the three inverse-Clifford energy labels, which commute, forcing every rotation to act trivially.

In rank four, label branches can be tracked exactly by four formal bits. For a label that commutes with the current axis, keep the label and its coefficient magnitude. For an anticommuting label, retain both the old label and its sum with the axis, multiplying both magnitudes by $`1/\sqrt2`$. Independence means the branches are distinct. There are 64 commutation forms on four labels, one for each six-bit assignment of their pairwise commutators.

The [finite enumeration](../verification/verify.py) applies the above three update rules to all 64 forms. The sole form with three pairwise commuting supported labels has each axis anticommute with the initial parity and all axes commute with each other. In that form every supported coefficient has magnitude $`2^{-3/2}`$. The three local means therefore sum to at most $`3\eta\,2^{-3/2}`$ and the circuit above attains the resulting work bound. This finite-case optimality claim concerns circuits on the battery alone.

## Compiling the star at larger size

One can synthesize a single common angle to operator-norm error $`\delta/q`$ and reuse the circuit, with a Clifford basis change for each Pauli axis. A telescoping bound gives operator-norm error at most $`\delta`$, after accounting for irrelevant global phases. This error estimate is needed at the circuit level to compare work.

Let $`A,A'`$ be the exact and synthesized output parity deviations on the $`q+1`$ active qubits, and let $`F=\sum_{i=1}^{q+1}Z_i`$. The normalized Hilbert–Schmidt norm of $`F`$ is $`\sqrt{q+1}`$. Unitary conjugation and the operator error bound give $`\|A-A'\|_{2,\mathrm{norm}}\le2\delta`$. Thus the work loss is at most $`\eta\Delta\,\delta\sqrt{q+1}`$, which preserves a fixed fraction of the ideal star yield for a sufficiently small absolute $`\delta`$.

Using an ancilla-free single-qubit Clifford+T approximation with logarithmic worst-case T length for the target accuracy gives $`O(q\log(2+q))`$ native T gates and work of order $`\eta\Delta\sqrt q`$. The [rank-based circuit](hierarchical-sorter.md) achieves linear native T count at this work scale by changing the circuit. The rotation count in the continuous-angle result excludes synthesis overhead.
