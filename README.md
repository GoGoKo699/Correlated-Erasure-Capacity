# Correlated Erasure Capacity

How much quantum information can survive loss if every physical qubit has the same probability of reaching the receiver, but the losses can be correlated?

For survival probability $`\alpha`$, the exact extremal rates are

```math
\inf_{n,\mu}\frac{Q(\mathcal E_\mu)}{n}=(2\alpha-1)_+,
\qquad
\sup_{n,\mu}\frac{Q(\mathcal E_\mu)}{n}=\alpha^2,
\qquad 0\leq\alpha\leq1.
```

Both optimizations require every one of the $`n`$ physical qubits to survive with probability $`\alpha`$. The channel draws an input-independent survivor set from a known law $`\mu`$, returns those qubits and their erasure flags, and resamples independently on each use of the entire block. Quantum capacity is unassisted: the sender has no realized-mask knowledge, feedback, or preshared entanglement. Encoding may entangle arbitrarily many blocks.

Independent erasures attain the lower endpoint. Correlated constructions approach the upper endpoint as their block sizes grow. Thus correlations can support quantum communication at arbitrarily small survival probabilities, while the best possible rate remains quadratic in survival. The attaining storage codes are due to Sun and Jafar; the stochastic capacity converse and its consequences are developed here with the inherited ingredients explicitly attributed.

## How much randomness do the losses need?

Let $`L=\log_2(1/\alpha)`$. Limit the Shannon entropy of the full survivor mask to $`h`$ bits **per block**, with $`h`$ at least the binary entropy of a single survival flag. As survival tends to zero with $`h/L\to\gamma`$, the best rate divided by $`\alpha^2`$ tends to

```math
\begin{cases}
0 & 0\le\gamma\le1/2,\\
(2\gamma-1)/\gamma^2 & 1/2\lt\gamma\lt1,\\
1 & \gamma\ge1.
\end{cases}
```

With three quarters of $`L`$ bits, the channel can keep **eight ninths of the best unrestricted rate** in the limit. Every nonempty mask has probability at most $`\alpha`$, so a budget below $`L`$ forces complete outages. On the other blocks a storage code recovers from every allowed set. An outer erasure code handles the outages.

As survival tends to zero, the infimum entropy for *any* positive capacity is $`L/2+1+O(\alpha L)`$ bits. At survival $`1/16`$, three bits still force zero capacity. A law with about 3.169 bits has capacity $`1/2176`$ logical qubit per physical input qubit. See the [entropy bounds and proofs](science/mask-entropy.md) and [worked example](learning/anchor-and-bridge.md#mask-entropy-and-outages).

## The overlap converse

A self-coupling $`\pi`$ of $`\mu`$ is a joint distribution of two survivor sets $`S,T`$, each individually distributed as $`\mu`$. Define

```math
C(\mu)=\min_{\pi\in\Pi(\mu,\mu)}\mathbb E_\pi|S\cap T|.
```

The general capacity bound is

```math
Q(\mathcal E_\mu)\leq C(\mu)\leq\sum_{i=1}^{n}\Pr_\mu(i\in S)^2.
```

Its proof is an entropy inequality valid for every channel input. Applying it to two coupled sequences of masks bounds inputs entangled across any number of channel uses. The transport quantity itself is additive on independent blocks; this does not assume additivity of quantum capacity.

Read the [precise model and converse](science/model.md), then the [sharp capacity envelope and achieving construction](science/capacity-envelope.md).

## Explicit geometric channels

The binary projective-plane code of Audoux and Couvreur supplies a smaller family of examples. For a power of two $`q`$, put one qubit at each of the $`q^2+q+1`$ projective points. Every complete line recovers the encoded qubit. Three loss laws give different operational conclusions:

| Loss law | Quantum capacity per block | Main consequence |
|---|---|---|
| Uniformly retained projective line | Exactly one qubit | An exact stochastic capacity from a known recovery geometry. |
| Zero set of a uniform normal vector, including zero | Between 1 and 1 + 2/q² qubits | Pairwise independent local erasures coexist with nearly optimal high-loss transmission. |
| Uniform line, then independent retention with probability t | Exactly max{0, 2t^(q+1) - 1} qubits | A complete capacity curve and a sharp additional-loss threshold. |

For the normal-vector law, the local survival probability is $`\alpha=1/q`$, and the achievable rate is

```math
\frac{1}{q^2+q+1}=\frac{\alpha^2}{1+\alpha+\alpha^2}.
```

Every one- and two-carrier reduced channel equals independent erasure noise when only those carriers and their local flags are retained. The full flag record exposes the higher-order correlations.

For the thinned uniform-line law, additional independent loss with probability $`\eta=1-t`$ destroys all capacity at

```math
\eta_c=1-2^{-1/(q+1)}.
```

The [geometry and loss account](science/geometry-and-loss.md) gives the full one-qubit CSS encoder, a decoder using $`2q`$ CNOTs on the retained line, the capacity proofs, and the normalized couplings. The thinning formula applies to uniform-line selection, not to the normal-vector mixture.

## Recovery on an installed coupler graph

If erased sites are unavailable and the receiver can select the output site from the surviving line, the minimum possible recovery cost is $`q/2`$ CNOTs. A line meets this cap exactly when its internal couplers contain a matching covering all but one point. Because every pair of projective points lies on a unique line, $`H`$ installed unit-cost couplers can serve at most $`m(H)=\min\{q^2+q+1,\lfloor 2H/q\rfloor\}`$ lines, and a matching on each chosen line attains this count.

For a uniform line followed by independent retention $`t`$, suppose the receiver keeps every accepted full line and replaces all other masks with a flagged erasure. The resulting filtered physical channel has exact unassisted capacity

```math
Q_H(t)=\left[2t^{q+1}\frac{m(H)}{q^2+q+1}-1\right]_+
```

in qubits per physical block, optimized over installed coupler graphs with at most $`H`$ edges. In the unthinned seven-qubit Fano example, four couplers first give positive capacity, $`1/7`$ qubit per block, and seven couplers serve every line. The [joint proof](science/projective-line-recovery.md) gives the exact extraction cost, matching construction, and all-encoder converse for this filter. See the [companion compiler benchmark](https://github.com/GoGoKo699/Quantum-Erasure-Recovery-Compiler/blob/main/science/benchmarks.md#projective-line-recovery) for circuit and compiler details.

## What can one report bit buy?

Give the complement of each uniform Fano line to a helper and log the positions for both parties. With one classical bit per block in aggregate, [Coherent Erasure Assistance](https://github.com/GoGoKo699/Coherent-Erasure-Assistance) shows how to recover **14 logical qubits on eight blocks** using Bell pairs left by Steane decoding. The [collective converse](science/fano-assistance.md) combines its report bound with the line geometry here. The rate is at most **9/5** for arbitrary encoders and exactly **7/4** for CSS subspace codes, even with checks spanning many independently masked blocks. This separate assisted channel has no installed-coupler filter.

## Learn the project

The single educational anchor is **Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information*, 10th Anniversary Edition (Cambridge University Press, 2010)**. The [source bridge](learning/anchor-and-bridge.md) connects its treatment of channels, error correction, stabilizers, and entropy to this project's stochastic capacity arguments. It identifies the further research ingredients and explains how their assumptions enter the proofs.

The [30-milestone map](learning/milestones.md) develops the background and then assembles the scientific argument, from individual erasures to the sharp rate envelope and its geometric examples. Each milestone gives an understanding target, earlier dependencies, conceptual connections, and source pointers. Start with the [learning route](learning/README.md), or use the direct scientific routes below to inspect a particular result.

## Read and reproduce

- [Scientific reading route](science/README.md): the question, model, proof dependencies, and physical interpretation.
- [Related work](references/related-work.md) and [bibliography](references/references.bib): source-level attribution and the scope of the comparison.
- [Verification guide](verification/README.md): exact geometry checks, encoded-state checks, and unrestricted optimal-transport calculations.
- [Reader and retrieval guide](llms.txt): where to find a particular definition, theorem, or calculation.

From the repository root, run:

```bash
python verification/verify_mask_entropy.py
python verification/verify_geometry.py --output /tmp/geometry-results.json
python verification/verify_projective_line_recovery.py
python verification/verify_fano.py
```

Python, NumPy, and SciPy are required; versions and tested cases are documented in the verification guide. The recorded calculations check geometry through 273 physical qubits, full seven-qubit recovery, and transport optimizations on the observed mask distributions. Finite calculations support the analytical arguments; they do not compute unrestricted quantum capacity numerically.

## Scope

The extremal law permits arbitrary within-block correlations and growing block sizes. Every input qubit is counted, including all qubits in a larger coding share. The entropy budget describes the distribution of loss patterns. Hardware cost and worst-case flag length are separate resources. Equal survival at every site is essential: an average-only survival budget can concentrate transmission on protected positions and permit linear rates. The supremum need not be attained by a finite channel, and the overlap bound is not claimed to equal capacity for every mask law.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
