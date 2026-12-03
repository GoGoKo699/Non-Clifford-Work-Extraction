# Battery and gate budget

Consider a battery of $`n\ge2`$ qubits with equal local energy gaps $`\Delta\gt0`$. The supplied state has a single parity bias of known positive sign.

```math
H_n=\frac{\Delta}{2}\sum_{i=1}^n(I-Z_i),\qquad
\rho_{n,\eta}=2^{-n}(I+\eta Z_1\cdots Z_n),\qquad 0\lt\eta\le1.
```

Every proper marginal is maximally mixed since tracing out any qubit kills the parity term. The initial mean energy is $`n\Delta/2`$. The state is a classical probability distribution in the energy basis. It can be prepared by spreading the polarization of a single qubit among otherwise maximally mixed qubits using CNOTs. We take the state as supplied and study the mean energy extracted from it by cyclic unitary control.

The circuit acts on the battery and an optional pure stabilizer register. The register must be restored to its initial state exactly at the end. Since it returns pure, it factors from the final battery, even for the rank-deficient input at $`\eta=1`$. Controls are Clifford gates and at most $`k`$ native T gates, with unrestricted connectivity and Clifford count in the converse. The constructions price their Clifford gates and clean qubits separately. The admissible circuit is unitary and uses no measurements, feedback, or postselection. Work is gross mean battery energy decrease, with the same battery Hamiltonian before and after the circuit.

## The work law

Let $`S_m=\epsilon_1+\cdots+\epsilon_m`$ with independent uniform signs and let $`S_0=0`$. Write $`W_{n,k}`$ for the maximum achievable work in the stated gate model, allowing any finite exactly returned stabilizer workspace. The following statements hold for all admissible $`n,k,\eta,\Delta`$.

1. Cliffords achieve exactly $`\eta\Delta/2`$. Budgets of one and two T gates have the same optimum.
2. The finite upper bound is

   ```math
   W_{n,k}\le\frac{\eta\Delta}{2}\,\mathbb E|S_{\min(n,\max(1,k))}|.
   ```

3. The exact reversible majority circuit, with a logarithmic number of clean qubits, gives a matching work order

   ```math
   W_{n,k}=\Theta\!\left(\eta\Delta\sqrt{\min(n,k+1)}\right).
   ```

   The implicit constants are absolute. To see the uniform lower bound, use parity compression for bounded budgets. For larger budgets, take the largest odd active size $`m\le n`$ for which the linear T upper bound fits. Its work is $`\eta\Delta\,\mathbb E|S_m|/2`$, and $`m`$ is of order $`\min(n,k+1)`$.
4. Unrestricted work is $`W_{n,\infty}=\eta\Delta\,\mathbb E|S_n|/2`$. It is attained exactly with $`O(n)`$ T gates and $`O(\log n)`$ returned clean qubits. Any fixed positive fraction of this work requires $`\Omega(n)`$ T gates under the same return requirement. The lower-bound constant may depend on the chosen fraction.

At large $`n`$, the unrestricted expression is asymptotic to $`\eta\Delta\sqrt{n/(2\pi)}`$. For even $`n`$ the same mean energy decrease can be obtained by sorting on the first $`n-1`$ spins. A third T gate gives a strict improvement over Clifford control when $`n\ge3`$, with no auxiliary qubits. As a small example, the unrestricted optimum at $`n=3`$ is $`3\eta\Delta/4`$, the zero-, one-, and two-T optimum is $`\eta\Delta/2`$, and the explicit three-T circuit gives $`3\eta\Delta/(4\sqrt2)`$.

The [converse](converse.md) proves the finite bound for all exact-return circuits. The [majority circuit](majority-circuit.md) gives the attainable endpoint and resource counts. The [ancilla-free circuits](ancilla-free.md) treat a fixed T alphabet and continuously tunable rotations separately.
