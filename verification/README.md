# Reproduce the finite checks

Run from the repository root with Python 3.10 or later. The checks use only the standard library.

```bash
python3 verification/verify.py
python3 verification/verify_quantiles.py
python3 verification/check_gathering.py
```

## Majority and rotation circuits

- The exact Toffoli decomposition is tested on all eight basis vectors, including their output phases. A T-inverse phase costs one T gate up to a Clifford phase.
- The reversible majority tests exhaust the battery basis at each of 41 configurations with 2 to 12 spins and an odd active set. The tests verify bijectivity, the energy decrease, and the return of every clean wire. The logarithmic-workspace version explicitly reuses the addition and counting registers across blocks.
- Statevector checks cover 21 conditional-rotation circuits and 27 individual X-rotation circuits through seven spins. They include the native three-T circuits and verify the individual-rotation construction at three spins.
- The finite three-T enumeration checks all 64 binary symplectic commutation patterns of the initial parity and three independent rotation axes. The converse reduces the only case of interest to four independent labels, as explained in the scientific account.
- The seeded Pauli expansion checks 840 rotation sequences for the support-rank constraint, active output count, and energy bound.

The exhaustive basis checks use integer arithmetic for energy sorting. The statevector and seeded Pauli checks use floating-point arithmetic with absolute tolerance `1e-12`. The general resource bounds follow from the analytic arguments.

## Hierarchical rank aggregation

The second script uses exact integers and rational arithmetic throughout. For 36 configurations through ten spins, it exhausts all input words and checks both directions of the rank permutation, balanced code counts, conditional means, the loss recurrence, and the work of parity compression followed by inverse rank aggregation. It compares the work with the full Rademacher mean-absolute-sum benchmark.

The script also checks the exact table loss recursions and work in 42 configurations through 1,024 spins. Those larger cases cap the code widths at 2, 3, or 4 bits so the tables stay small and discard rank bits even in the finite tests. The observed work fractions are for those explicit schedules. The analytic proof gives the scalable production schedule and its work guarantee.

## Gathering on a line

[check_gathering.py](check_gathering.py) minimizes the sum of intermediate Pauli weights over all support masks, including paths that split. A prefix recurrence considers every layer tiling by single sites and adjacent pairs. The mask stores already selected output bits followed by the remaining input bits. A pair keeps zero support at zero and allows any nonzero input to reach any nonzero output. The recurrence charges the new weight after every layer except the last.

For 2, 4, 8 and 16 spins the check compares the minimum with the [merger bound](../science/parity-gathering.md#exact-cost-of-gathering) at the earliest possible depth and one layer later. It also tests one layer earlier when that depth is positive. At 16 spins and eight layers the only reachable singleton outputs are sites 8 and 9, both at cost 24. The script checks every transition of the displayed schedule and confirms cost 25 when the last noise step is included. The calculation tests support paths. The bound for arbitrary coherent circuits uses the separate moment argument linked in the scientific account.
