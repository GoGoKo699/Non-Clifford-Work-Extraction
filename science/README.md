# Scientific guide

[Battery and gate budget](model.md) defines the supplied parity-biased state, the closed-system work observable, and the return condition. It states the finite work bound and its matching native-gate scaling.

[Pauli-support converse](converse.md) tracks the span of Pauli labels through a circuit and turns the number of active local energy terms into an energy bound. The ancillary return argument applies to mixed and rank-deficient supplied batteries.

[Exact majority circuit](majority-circuit.md) gives the reversible sorter that reaches the full ergotropy and its native gate and clean workspace counts.

[Rank-based circuit](hierarchical-sorter.md) reaches any fixed fraction of the unrestricted work with linear native T count on the battery alone.

[Ancilla-free circuits](ancilla-free.md) gives the exact three-T optimum on the battery, a construction with tunable rotations, and the cost of individually synthesizing those rotations.

[Parity gathering on a noisy line](parity-gathering.md) changes the resource to local depth under repeated depolarization. It proves the exact cost of gathering, the geometric bound for branching and a circuit attaining the sharp limiting fraction.

[Prior work](../references/related-work.md) identifies the Clifford ergotropy endpoint, related control problems, and the inherited circuit primitives. [Verification](../verification/README.md) reproduces finite checks and specifies their coverage.
