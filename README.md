# Non-Clifford Work Extraction

**How many non-Clifford gates does it take to turn a global parity correlation into local energy decreases?** For a parity-biased spin battery, Cliffords extract a constant amount of mean work. A linear number of T gates unlocks the full work, which grows as the square root of the number of spins.

The battery has $`n\ge2`$ spins, equal energy gaps $`\Delta`$, and state $`2^{-n}(I+\eta Z_1\cdots Z_n)`$ with $`0\lt\eta\le1`$. Each proper subset of spins is maximally mixed. A controller acts unitarily on the battery and may use clean stabilizer workspace that it returns exactly. The work is the decrease in mean battery energy during the cycle.

| Controls | Extractable mean work |
| --- | --- |
| Cliffords, including budgets of one or two T gates | $`\eta\Delta/2`$ exactly |
| At most $`k`$ T gates and arbitrary Cliffords | $`\Theta\!\left(\eta\Delta\sqrt{\min(n,k+1)}\right)`$ |
| Unrestricted unitary control | $`(\eta\Delta/2)\,\mathbb E\lvert S_n\rvert`$ exactly |

Here $`S_n`$ is the sum of $`n`$ independent fair signs, with $`\mathbb E|S_n|\sim\sqrt{2n/\pi}`$. Any fixed positive fraction of the unrestricted work requires $`\Omega(n)`$ T gates. A circuit that sorts conditional magnetization estimates at successive merges recovers any fixed fraction using a linear number of T gates on the battery alone. A reversible majority circuit attains the exact unrestricted work using $`O(n)`$ T gates and $`O(\log n)`$ clean qubits, all returned. On three or more spins the first improvement over Clifford extraction occurs at three T gates.

## What locality and noise cost

Keep the full parity bias and change the control budget. On a line of $`n=2^m`$ spins, arbitrary local gates can gather the parity onto one spin in $`n/2`$ layers. The [least summed intermediate Pauli weight](science/parity-gathering.md) is $`n(m-1)/2`$. On 16 spins the minimum is **24**, with one more unit charged by noise after the final gate.

When every spin, including each idle one, is independently replaced by $`I/2`$ with probability $`c/(nm)`$ after each layer, the optimal net mean gate work approaches **$`e^{-c/2}`$ times noiseless ergotropy**. This holds for fixed $`c\gt0`$, at most $`\lfloor n\sqrt m\rfloor`$ layers, and no helpers or measurements. Bath heat is excluded.

This project gives the exact gathering cost and a linear-depth inverse rank circuit. [Noise-Limited Work Extraction](https://github.com/GoGoKo699/Noise-Limited-Work-Extraction) proves the matching upper bound even for circuits that split the parity into many Pauli terms. The noisy result allows arbitrary one-spin and adjacent two-spin gates.

## Read the science

| Question | Account |
| --- | --- |
| What battery, work observable and control budget are assumed? | [Battery and gate budget](science/model.md) |
| Why can only a limited number of local energies change? | [Pauli-support converse](science/converse.md) |
| How does the exact circuit reach full work with reusable scratch? | [Reversible majority](science/majority-circuit.md) |
| How can the battery alone yield any fixed work fraction with a linear T count? | [Rank-based circuit](science/hierarchical-sorter.md) |
| What is the exact three-T result and what can tunable rotations do? | [Ancilla-free circuits](science/ancilla-free.md) |
| How much work survives on a noisy line? | [Parity gathering and the inverse rank circuit](science/parity-gathering.md) |
| Which results and circuit primitives come from prior work? | [Related work](references/related-work.md) |

## Learn and reproduce

The learning route uses John Watrous’s *Understanding Quantum Information and Computation* as its anchor. The [bridge](learning/anchor-bridge.md) connects Pauli and Clifford structure, reversible Boolean computation and workspace return to the work law. The [30-milestone map](learning/milestones.md) gives a path through the background and results. The [LLM reading guide](llms.txt) points to the authoritative pages.

The [verification guide](verification/README.md) gives standard-library Python commands for checking the reversible sorters, Pauli bounds, and small native-gate circuits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
