# How much randomness must the loss pattern have?

At small survival probability, the best correlated losses allow a rate close to $`\alpha^2`$ per physical qubit. A receiver can approach this rate even when the entire mask has only about $`\log_2(1/\alpha)`$ bits of entropy. With a smaller budget, **complete outages can help**. They concentrate the probability of each surviving qubit into the remaining blocks. The price is that an outer code must correct the outages.

## 1. Two limits at high loss

Use the [flagged block channel](model.md). Each of the $`n`$ qubits survives with probability $`0\lt\alpha\lt1`$. The mask $`S`$ is independent of the input and drawn afresh on each block. The receiver sees the mask. The sender knows the law, receives no feedback or realized mask, and shares no prior entanglement with the receiver. All blocks count, including complete outages.

Let $`L=\log_2(1/\alpha)`$ and let $`h_2`$ denote binary entropy. Optimize the unassisted rate per physical qubit subject to a **Shannon entropy budget in bits per block**,

```math
R(\alpha,h)=\sup_{n,\mu:\ H_\mu(S)\le h}
\frac{Q(\mathcal E_\mu)}{n},
\qquad \Pr_\mu(i\in S)=\alpha\quad\text{for every }i.
```

One flag alone has entropy $`h_2(\alpha)`$. Keeping the whole block or erasing it realizes this minimum, so we take $`h\ge h_2(\alpha)`$. The budget describes the law of the observed set. It imposes no bound on the number of possible masks, worst-case flag length, or complexity of the apparatus generating losses.

**Rate theorem.** As $`\alpha\to0`$, if $`h/L\to\gamma`$, then

```math
\frac{R(\alpha,h)}{\alpha^2}\longrightarrow
\begin{cases}
0 & 0\le\gamma\le 1/2,\\
(2\gamma-1)/\gamma^2 & 1/2\lt\gamma\lt 1,\\
1 & \gamma\ge1.
\end{cases}
```

For example, $`h=3L/4`$ retains a limiting fraction $`8/9`$ of the [unconstrained ceiling](capacity-envelope.md). Every law that always delivers a nonempty set needs at least $`L`$ bits. At this budget, some blocks must lose every qubit.

**Positive capacity.** Let $`h_*(\alpha)`$ be the infimum of mask entropies over all finite blocks and laws at this survival probability with $`Q\gt0`$. Then

```math
h_*(\alpha)=\tfrac12 L+1+O(\alpha L)
\qquad(\alpha\to0).
```

Thus a zero *fraction* at $`\gamma=1/2`$ leaves room for a smaller positive rate. The last section proves the additive one-bit term and gives explicit finite bounds.

These are limits of ordinary capacities. For each finite channel first allow arbitrarily many independent block uses, then optimize over finite blocks at each budget, then take survival to zero. The achieving blocks can be very large.

## 2. The probability of a complete outage

Write $`s=\Pr(S\ne\varnothing)`$. A nonempty mask has probability at most $`\alpha`$ because it entails survival of any one of its members. Each such outcome contributes at least its probability times $`L`$ to Shannon entropy. Hence $`h\ge sL`$.

Compare two draws of the mask. For a uniform random number in the unit interval, declare the first mask nonempty on the leftmost interval of length $`s`$ and the second on the rightmost interval of the same length. Sample each required nonempty mask independently from its conditional law. Both marginals are correct. Both masks are nonempty with probability $`[2s-1]_+`$, where $`[x]_+=\max\{x,0\}`$.

If both draws are nonempty, the conditional probability that a given site survives both is $`(\alpha/s)^2`$. This calculation needs independence *between* the conditional draws only. By the [overlap converse](model.md#4-optimal-overlap-transport),

```math
\frac{Q(\mathcal E_\mu)}{n}\le
\alpha^2\,g(s),\qquad
g(s)=\frac{[2s-1]_+}{s^2}.
```

The converse allows arbitrary encoding across blocks. For $`1/2\le s\le1`$, write $`g(s)=1-((1-s)/s)^2`$. Thus $`g`$ is nondecreasing, and $`s\le\min\{1,h/L\}`$ gives the claimed upper limit. For $`\gamma\le1/2`$ nonnegativity completes the rate proof.

## 3. A finite channel with an exact rate

Choose integers $`2\le m\lt\Delta`$. Use the [Sun–Jafar code and field-size condition](capacity-envelope.md#2-the-exact-storage-code-input). The nodes are the $`m`$-subsets of $`[\Delta]`$. Star $`a`$ consists of the nodes containing $`a`$. The number of nodes and the number of logical field symbols are

```math
N=\binom{\Delta}{m},\qquad K=\binom{\Delta-2}{m-2}.
```

Each node has dimension $`2^r`$ and its $`r`$ qubits travel together. Count all $`n=Nr`$ input qubits. With probability $`s`$ retain a uniform star, otherwise retain nothing. The stars are distinct. Each node belongs to $`m`$ stars, so

```math
\alpha=\frac{sm}{\Delta},\qquad
H(S)=h_2(s)+s\log_2\Delta.
```

Every nonempty mask identifies a star and allows perfect recovery of the $`Kr`$ logical qubits. The decoder therefore produces a flagged erasure of the entire logical block with survival $`s`$. Apply the [ordinary erasure capacity formula](https://arxiv.org/pdf/quant-ph/9701015) separately to each logical qubit across independent block uses. The outage flags are common to the lanes, but for fixed $`Kr`$ a union bound on their entanglement infidelities suffices. Indeed, on a product of logical Bell pairs the commuting tests of correct transmission on all lanes fail with probability at most the sum of the individual failure probabilities.

For the converse use the nonempty indicators of Section 2. When both are set, draw an ordered pair of *distinct* stars uniformly. Each is still uniform, and the intersection has exactly $`K`$ nodes. When only one indicator is set, draw a uniform star on that side. The overlap bound matches the achievable rate,

```math
\frac{Q}{n}=[2s-1]_+\frac{K}{N}
=[2s-1]_+\frac{m(m-1)}{\Delta(\Delta-1)}.
```

For $`\Delta=8`$, $`m=2`$ and $`s=4/7`$, each qubit survives with probability $`1/7`$. The mask has entropy about 2.700 bits and the rate is $`1/196`$. Keeping the same stars but setting $`s=1/2`$ makes the capacity zero. The receiver still recovers on every nonempty block.

## 4. Meeting the budget at every small survival probability

For $`\gamma\gt1/2`$ choose, for sufficiently small $`\alpha`$,

```math
m=\lceil L\rceil,\qquad
b=\min\left\{1,\frac{h-1}{L+\log_2 m}\right\},
```

```math
\Delta=\left\lfloor\frac{mb}{\alpha}\right\rfloor,
\qquad s=\frac{\alpha\Delta}{m}.
```

Eventually $`\Delta\gt m\ge2`$. Adjusting $`s`$ after rounding gives the exact marginal even for irrational $`\alpha`$. We have $`0\le b-s\lt\alpha/m`$ and $`s\to\min\{1,\gamma\}`$. Since $`\Delta\le m/\alpha`$,

```math
H(S)\le 1+b(L+\log_2 m)\le h.
```

Dividing the exact rate in Section 3 by $`\alpha^2`$ gives

```math
g(s)\,\frac{1-1/m}{1-1/\Delta}.
```

Both integer parameters diverge. This reaches the upper limit including at $`\gamma=1`$, where subleading terms in the budget can still force occasional outages.

## 5. How positive capacity first becomes possible

For $`0\lt\alpha\le1/16`$ every law with positive capacity has $`H(S)\gt L/2+1`$. A law with positive capacity exists at entropy at most

```math
1+\frac{1+\alpha}{2}\bigl(L+\log_2(1+\alpha)\bigr).
```

To see sufficiency, use Section 3 with $`m=2`$, $`\Delta=\lfloor1/\alpha\rfloor+1`$ and $`s=\alpha\Delta/2`$. Then $`1/2\lt s\le(1+\alpha)/2`$. The rate is positive and the entropy formula gives the stated bound.

### Why a family of intersecting masks is necessary

Write $`p_A=\mu(A)`$ and $`x=p_{\varnothing}`$. Positive capacity requires $`x\lt1/2`$ by Section 2. More strongly, there can be no self-coupling supported on disjoint mask pairs, since that would give zero overlap.

Use a bipartite network with one copy of the mask support on each side. Arcs from the source to each left mask and from each right mask to the sink have capacity $`p_A`$ for mask $`A`$. Join each left mask to every disjoint right mask by a directed arc of capacity one. A unit flow would saturate all boundary arcs and give exactly such a coupling.

By the [max-flow min-cut theorem](https://doi.org/10.4153/CJM-1956-045-5), there is a cut of capacity below one. Let $`U`$ be the left masks on the source side and $`V`$ the right masks on the sink side. No unit arc crosses the cut. Every mask in $`U`$ therefore meets every mask in $`V`$. The two boundary contributions to the cut give

```math
(1-\mu(U))+(1-\mu(V))\lt1.
```

Both families are nonempty and exclude the empty mask. Identifying the two copies of the support, $`\mu(U\cup V)\le1-x`$. Hence the pairwise intersecting family $`I=U\cap V`$ has mass $`b=\mu(I)\gt x`$.

### The entropy cost of intersection

If $`x\le2\alpha`$, then $`H(S)\ge(1-2\alpha)L\gt1+L/2`$ since $`L\ge4`$. Otherwise $`b\gt2\alpha`$. For distinct members of $`I`$ their probabilities sum to at most $`\alpha`$, because both contain a common site.

Let $`u`$ be the largest probability in $`I`$. Then

```math
\sum_{A\in I}p_A^2\le b\alpha/2.
```

This follows termwise if $`u\le\alpha/2`$. Otherwise the remaining probabilities in the family are at most $`\alpha-u`$, and the excess of the resulting upper bound over $`b\alpha/2`$ is

```math
u^2+(b-u)(\alpha-u)-b\alpha/2
=(u-\alpha/2)(2u-b)\le0,
```

since $`u\le\alpha\lt b/2`$. Jensen's inequality for $`-\log_2`$ with weights $`p_A/b`$ on $`I`$ now gives

```math
\sum_{A\in I} p_A \log_2(1/p_A)
\ge b\log_2\frac{b}{\sum_{A\in I}p_A^2}
\ge b(L+1).
```

Every other nonempty outcome contributes at least $`L`$ bits per unit probability. Summing and using $`b\gt x`$,

```math
H(S)\gt x\log_2(1/x)+(1-x)L+x.
```

The right side is concave on $`[2\alpha,1/2]`$. At the left endpoint it exceeds $`1+L/2`$ by the earlier small-outage estimate, and at the right endpoint it equals $`1+L/2`$. This proves the strict lower bound for each positive-capacity law. The two finite bounds yield the asserted expansion of the infimum, leaving its exact finite value open.

[Worked example](../learning/anchor-and-bridge.md#mask-entropy-and-outages) · [Finite checks](../verification/README.md#mask-entropy) · [Scientific reading route](README.md)
