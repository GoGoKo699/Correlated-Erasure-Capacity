# A one-bit helper for a Fano line

[Uniform lines](geometry-and-loss.md#2-uniform-line-channel-exact-capacity-one) · [Overlap method](model.md#3-a-two-set-entropy-inequality) · [Exact protocol](https://github.com/GoGoKo699/Coherent-Erasure-Assistance/blob/eece5a42f9760e9d4a35e9ea95303b9e07606fcc/science/fano.md)

A random Fano line carries exactly one logical qubit without assistance. Give the four missing qubits to a helper who can report one bit per block in aggregate. How much of the extra information can the receiver use?

**Result.** In logical qubits per seven-qubit block,

```math
Q_{\mathrm{CSS}}=\frac74\le Q_{\mathrm{general}}\le\frac95.
```

The first equality covers isometries onto Calderbank–Shor–Steane (CSS) code spaces with checks spanning arbitrarily many blocks. The ceiling covers arbitrary encoders. Closing the remaining $`1/20`$ gap for general codes is open.

## Model and construction

Label points 1 through 7 by their nonzero three-bit vectors. A line consists of three points with XOR zero. Each of $`m`$ blocks independently delivers a uniform line to the receiver and its complement to the helper. Both see the full classical positions. There is no coherence between masks. The sender knows the law only. The helper may measure all its outputs jointly and send one of at most $`2^m`$ messages to the receiver. There is no prior entanglement, feedback, other communication, postselection or hardware restriction. The error is one minus the final overlap with the transmitted maximally entangled state, averaged over all masks and outcomes. Require vanishing error. The report budget charges communication after the draw, separately from the [entropy of the mask law](mask-entropy.md).

The [construction](https://github.com/GoGoKo699/Coherent-Erasure-Assistance/blob/eece5a42f9760e9d4a35e9ea95303b9e07606fcc/science/fano.md) starts with the [plane code](geometry-and-loss.md#pure-encoder-and-complete-stabilizer) at $`q=2`$. A logical bit in the computational basis shifts all seven evaluations of a uniformly superposed binary linear form. The parity on the line gives the logical bit. Two independent evaluations on the line also occur as differences of values in the complement. Reversible local basis changes leave these two coherent sums as two Bell pairs, independent of the recovered qubit.

With two such blocks and one three-qubit cubing code, Fourier correction costs three bits and gives five logical qubits. A better allocation uses seven Steane blocks and one uncoded block. Four Bell pairs from the first two blocks teleport the four missing uncoded qubits. All eight report bits are used. The receiver obtains fourteen qubits exactly for every pattern. This encoder is CSS, with no checks on the uncoded sites.

## Charge the report once

Let $`k=\log_2 K`$ for logical dimension $`K`$. We use the [message argument](https://github.com/GoGoKo699/Coherent-Erasure-Assistance/blob/3238f3c75f208166d807ce119e8c923e1ed8eb11/science/converse.md#the-message-bound) before its independent-site specialization. A general encoder may discard a system. Decompose the joint state of the reference $`A`$ and all inputs into pure components before drawing any masks. Some component has at least the overall Bell overlap under the same subsequent protocol, by linearity. Use this component only to prove the upper bound. It need not be an available encoder.

All logarithms are binary. The input dimension bounds the final Schmidt number by $`2^{7m}`$, so the overlap is at most $`2^{7m}/K`$ and $`k=O(m)`$. Vanishing error implies vanishing trace distance to the target. Entropy continuity on that output and its marginals gives decoded coherent information $`k+o(m)`$ and reference entropy $`k+o(m)`$. For the selected component let $`h`$ be the joint input entropy. Let $`b,e`$ be the mean joint entropies on the receiver sites and complementary sites conditional on all the flags.

Since $`A`$ purifies the inputs, $`h=S(A)`$. The [flag entropy cancellation](model.md#1-one-channel-use-is-a-finite-block) gives coherent information $`b-e`$ before the report, with the receiver and flags denoted together by $`B`$. An unread helper measurement leaves this marginal unchanged. A classical report $`Y`$ increases coherent information by

```math
I(A:Y\mid B)=S(Y\mid B)-S(Y\mid AB)\le H(Y)\le m,
```

since the conditional entropy of a classical register is nonnegative. Decoding cannot increase coherent information. Consequently

```math
h=k+o(m),\qquad k\le b-e+m+o(m).
```

The overlap bound alone would give $`b-e\le m`$, hence only two qubits per block. We need an inequality that also charges $`h`$.

## Seven columns for arbitrary collective inputs

In **each block independently** choose a uniform invertible binary linear map of the three-bit point labels. For each abstract point collect its images in all blocks into one column of $`m`$ qubits. A fixed abstract line now samples exactly the required product law. Average entropies after evaluating each subset on the original input. Averaging the state first could change the entropy.

The group is transitive on points, pairs, lines and noncollinear triples, by extending independent vectors to bases. Complementation gives the remaining classes. Use these names for the expected entropies of the columns, with strings denoting sets.

| Columns | Example | Mean entropy |
|---|---|---|
| One or two | 1, 12 | $`a,p`$ |
| Line or noncollinear triple | 123, 124 | $`b,q`$ |
| Complement of a line or of a noncollinear triple | 4567, 1234 | $`e,r`$ |
| Five, six or seven | 12345, 123456, 1234567 | $`f,g,h`$ |

For sets $`U,V`$ strong subadditivity (SSA) bounds the sum of their entropies below by the entropies of their intersection and union. Weak monotonicity (WM) uses their two differences instead, by SSA on a purification. Both bounds apply before averaging. The following table lists nonnegative differences with their multipliers.

| Rule | Sets | Difference | Weight |
|---|---|---|---:|
| Dimension | 1 | $`m-a`$ | 5 |
| SSA | 1, 2 | $`2a-p`$ | 4 |
| SSA | 12, 13 | $`2p-a-b`$ | 3 |
| SSA | 124, 134 | $`2q-p-r`$ | 2 |
| WM | 1234, 4567 | $`e+r-b-q`$ | 1 |
| SSA | 1234, 2345 | $`e+r-q-f`$ | 3 |
| SSA | 12345, 12346 | $`2f-r-g`$ | 2 |
| SSA | 123456, 123457 | $`2g-f-h`$ | 1 |

For example, the WM row removes the common point 4, leaving the line 123 and the noncollinear triple 567. Summing the weighted differences cancels every auxiliary entropy and gives

```math
5m-h-4(b-e)\ge0.
```

Substitute $`b-e\ge k-m-o(m)`$ to obtain $`5k\le9m+o(m)`$. No reduction to a product encoded state or a separate measurement on each block was used.

## A sharp bound for collective CSS codes

For a binary matrix with columns indexed by physical qubits, write $`r(U)`$ for its restriction rank on sites $`U`$. First consider seven columns, one per point. For a uniform line $`L`$ and its complement $`C`$,

```math
3\,\mathbb E r(L)\ge 2\,\mathbb E r(C).
```

Here is a finite proof by exhaustion. Restriction ranks depend only on the row space. For dimension $`d`$ choose all increasing pivot columns. Put the identity there, fix entries before each row's pivot to zero, and range independently over both bits in every nonpivot entry to its right. This enumerates each reduced row echelon form exactly once. For each form sum $`3r(L)-2r(C)`$ over the seven lines. The [complete integer calculation](../verification/verify_fano.py) gives

| Dimension | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Spaces | 1 | 127 | 2667 | 11811 | 11811 | 2667 | 127 | 1 |
| Minimum sum | 0 | 1 | 0 | 0 | 1 | 3 | 4 | 7 |

**Pass to many blocks.** For an arbitrary matrix on all sites write $`r(V\mid U)=r(U\cup V)-r(U)`$. It is the rank of the columns in $`V`$ modulo the span of the columns in $`U`$. Replace the lines by their complements one block at a time. At step $`i`$ hold fixed the union $`U`$ of earlier complements and later lines. The current line is independent of this choice. Applying the seven-column calculation in the quotient gives

```math
\begin{aligned}
\mathbb E[r(C_i\mid U)-r(L_i\mid U)]
&\le \tfrac13\mathbb E r(C_i\mid U)\\
&\le \tfrac13\mathbb E r(C_i\mid C_{\lt i}).
\end{aligned}
```

Here $`C_{\lt i}`$ is the union of earlier complements. Dropping the later lines can only increase the rank increment. Sum the left side by telescoping, and the right by the rank chain rule. For total line set $`L_*`$ and total complement $`C_*`$ we get

```math
\mathbb E[r(C_*)-r(L_*)]\le \tfrac13\mathbb E r(C_*)\le \tfrac13 r(\mathrm{all}).
```

**Apply this twice.** A maximally mixed logical input encoded onto a CSS subspace gives its normalized projector. Let $`r_X,r_Z`$ be projection ranks of the two check matrices and $`d=7m-k`$ the total number of independent checks. Tracing out the complement of any set $`U`$ retains only stabilizers supported on $`U`$. Their number of independent generators is $`d-r_X(U^c)-r_Z(U^c)`$ by rank-nullity. The resulting normalized projector has entropy

```math
S(U)=|U|-d+r_X(U^c)+r_Z(U^c).
```

Subtract the two side entropies and use the rank bound separately on each matrix. Then $`b-e\le-m+d/3`$. Charging the report gives $`k\le(7m-k)/3+o(m)`$, proving the matching $`7/4`$ ceiling. The proof permits arbitrary helper and receiver operations. It requires the full CSS code space for the encoded maximally mixed state. A subcode selected by a further arbitrary encoding need not have that projector.

## Why the two ceilings differ

A comparison tests the scope of both arguments. **Change the law** so two seven-qubit layers share one line. Assign one binary variable to each of the seven lines, modulo a common flip. At each point store two differences between its three incident variables, using one as origin. Extend this six-bit linear injection coherently on basis states.

A received line sees the other six variables relative to its own, since each other line meets it once. The helper sees no occurrence of the received line's variable. Its four sites connect all six other variables by differences. Indeed each pair of outside points shares a line, and every other line contains two outside points. The complementary rank is therefore five. Measuring those five independent coordinates in the X basis costs five bits, and the receiver cancels the induced phase.

Combine these two layers with three ordinary Steane blocks. The result is nine qubits with five report bits in five blocks. The column bound applies to this changed law too, using the same relabeling within the paired layers and independent relabelings elsewhere. The two-layer part alone has $`(h,b,e)=(6,6,5)`$, contradicting the putative column inequality $`h+3(b-e)\le 8`$. Even the scalar rank lemma fails for two columns per point, as the [rank check](../verification/verify_fano.py) illustrates.

In the original channel, two specified lines coincide with probability only $`1/7`$. The sender cannot pair blocks using their future masks. The example shows exactly why a proof using only the seven column entropies cannot sharpen the ceiling. It supplies no independent-mask protocol at $`9/5`$.

[Scientific route](README.md) · [Verification](../verification/README.md) · [Learning guide](../learning/anchor-and-bridge.md)
