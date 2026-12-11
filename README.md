# Rational-point scaling profiles for harmonically weighted periodic sums

**Research note, version 0.1.0 — 11 December 2026**

**Project initiator and repository maintainer:** afdgjop  
**AI research contribution:** ChatGPT (OpenAI), including mathematical derivations, computational checks, literature-search assistance, and drafting.

## Abstract

For a real-valued Lipschitz function of period one, we derive a quantitative scaling limit for its harmonically weighted dilates near a reduced rational point. The limiting profile is independent of the numerator of that rational. An explicit finite-n bound is obtained by residue-class averaging and quadrature. For the absolute sine function, the averaged function has a closed form, yielding an explicit local expansion of the profile. We also record a centered Fourier-series limit in L² with a quantitative error estimate.

**Status and scope.** This is an AI-assisted exploratory research note, not a peer-reviewed paper. Novelty and priority are not established. The arguments use classical methods and may be special cases of existing results. Only supporting lemmas, not the full analytic theorem, have been machine-checked. This work is not an official OpenAI publication or a claim to resolve the entirety of an open problem.

## 1. Quantitative scaling theorem

Let $\phi:\mathbb R\to\mathbb R$ be 1-periodic and $L$-Lipschitz, with $L\ge0$. For integers $n,q\ge1$, put

$$F_n(x)=\sum_{k=1}^n\frac{\phi(kx)}k,\qquad B_q(v)=\frac1q\sum_{r=0}^{q-1}\phi(r/q+v).$$

For $u\in\mathbb R$, define

$$P_q(u)=\int_0^1\frac{B_q(ut)-B_q(0)}t\,dt.$$

The integrand is continuous for positive $t$ and bounded by $L|u|$, so the improper integral exists.

**Theorem 1.** If $p\in\mathbb Z$, $\gcd(p,q)=1$, $M=\lfloor n/q\rfloor$, and $H_M=\sum_{b=1}^M1/b$ (with $H_0=0$), then

$$\boxed{\left|F_n\left(\frac pq+\frac un\right)-F_n\left(\frac pq\right)-P_q(u)\right|\le\frac{L|u|q}{n}(4H_M+2).}$$

Consequently, for fixed $q$ the finite differences converge to $P_q(u)$ uniformly on every compact interval of $u$, independently of the numerator $p$.

**Proof.** Set $C=L|u|$ and, for $t>0$, define

$$h_r(t)=\frac{\phi(r/q+ut)-\phi(r/q)}t,\qquad h(t)=\frac1q\sum_{r=0}^{q-1}h_r(t).$$

Then $|h_r(t)|\le C$. For $0<s\le t\le1$, write $a_r(t)=\phi(r/q+ut)-\phi(r/q)$. Since $|a_r(t)-a_r(s)|\le C(t-s)$ and $|a_r(s)|\le Cs$,

$$|h_r(t)-h_r(s)|\le \frac{|a_r(t)-a_r(s)|}{t}+|a_r(s)|\frac{t-s}{st}\le \frac{2C(t-s)}t.$$

The same inequality holds for $h$. At $s=0$ it also holds with each $h_r(0)=0$; the value at zero does not affect integration.

Periodicity makes the finite difference equal to

$$\frac1n\sum_{k=1}^n h_{kp\bmod q}(k/n).$$

Partition the first $Mq$ indices into $M$ blocks of $q$ indices. In block $b$ let $t_b=bq/n$. Each $k/n$ in that block is within $q/n$ of $t_b$. The replacement of all arguments by $t_b$ has normalized error at most $2Cq/(nb)$. The invertibility of $p$ modulo $q$ implies that the resulting normalized block sum is $(q/n)h(t_b)$. Comparing this sum with the integral of $h$ over $[(b-1)q/n,bq/n]$ gives another error at most $2Cq/(nb)$ by the preceding bound. Summing over blocks gives $4CqH_M/n$.

The remaining fewer than $q$ summands and the remaining interval each contribute at most $Cq/n$. This also covers $M=0$. Adding the bounds proves the theorem. Since $H_M\le1+\log M$ for $M\ge1$, the bound tends to zero uniformly for bounded $u$. QED.

## 2. The absolute sine specialization

Set $\phi(x)=|\sin(\pi x)|$, which is $\pi$-Lipschitz, and write $A_q=B_q$. Let $r=v-\lfloor qv\rfloor/q\in[0,1/q)$. The period $1/q$ of $A_q$ and the finite sine sum yield

$$A_q(v)=\frac{\cos(\pi(r-1/(2q)))}{q\sin(\pi/(2q))},\qquad A_q(0)=\frac{\cot(\pi/(2q))}{q}.$$

Indeed all sine terms are nonnegative for $0\le r<1/q$, and their sum is

$$\sum_{j=0}^{q-1}\sin(\pi(j/q+r))=\frac{\sin(\pi r+\pi(q-1)/(2q))}{\sin(\pi/(2q))}.$$

The formula also holds for $q=1$. Since $A_q(v)\ge A_q(0)$ with equality exactly at $v\in q^{-1}\mathbb Z$, the profile is strictly positive for every nonzero $u$. To see strictness, take sufficiently small positive $t$ so that $0<|ut|<1/q$. Moreover $A_q$ is even (use the evenness of the absolute sine and permutation of residues), hence $P_q$ is even.

On $0\le v\le1/q$,

$$A_q(v)=\frac{\cot(\pi/(2q))\cos(\pi v)+\sin(\pi v)}q.$$

Taylor expansion and integration give, as $u\to0$ with $q$ fixed,

$$P_q(u)=\frac{\pi|u|}{q}-\frac{\pi^2\cot(\pi/(2q))}{4q}u^2+O_q(|u|^3).$$

This describes a cusp in the limiting profile. It is not a claim about the precise size of every finite-n local-minimum neighborhood.

## 3. A centered Fourier limit

Write $f_n=F_n$ for the absolute sine and use normalized Lebesgue measure on $[0,1]$. Then

$$f_n-\frac2\pi H_n\longrightarrow G,\qquad G(x)=\frac4\pi\sum_{m\ge1}\frac{\log|2\sin(\pi mx)|}{4m^2-1}$$

in $L^2$ and almost everywhere, and

$$\left\|f_n-\frac2\pi H_n-G\right\|_2\le\frac{\sqrt2}{\pi\sqrt n}.$$

**Proof.** The absolutely convergent Fourier expansion of $|\sin(\pi x)|$ has mean $2/\pi$ and cosine coefficients $-4/[\pi(4m^2-1)]$. For each positive integer $m$, the classical logarithmic Fourier series identifies the $L^2$ limit of $\sum_{k\ge1}\cos(2\pi mkx)/k$ with $-\log|2\sin(\pi mx)|$. The squared norm of the tail is $\frac12\sum_{k>n}k^{-2}\le1/(2n)$ by orthogonality. The weights $\sum_{m\ge1}(4m^2-1)^{-1}=1/2$ telescope. The uniform $L^2$ norm bounds and summable weights justify the sum exchange in $L^2$; the triangle inequality gives the claimed error estimate.

For almost-everywhere convergence choose $n_j=j^2$. The sum of the squared $L^2$ errors is finite, so the errors vanish almost everywhere along this subsequence by Tonelli's theorem. Between $j^2$ and $(j+1)^2$, the centered finite sums differ by at most $\sum_{k=j^2+1}^{(j+1)^2}1/k\to0$ uniformly, since $||\sin(\pi kx)|-2/\pi|\le1$. The logarithmic series is absolutely summable almost everywhere by Tonelli and the uniform $L^1$ norms of the logarithms. This identifies the almost-everywhere limit. QED.

The almost-everywhere convergence assertion is also covered by general work on dilated functions. We do not assert convergence at every irrational point.

## 4. Relation to prior work

### Prior-art correction (11 December 2026)

Todd Cochrane and J. C. Peral, *An Asymptotic Formula for a Trigonometric Sum of Vinogradov*, Journal of Number Theory **91** (2001), 1–19, [doi:10.1006/jnth.2001.2679](https://doi.org/10.1006/jnth.2001.2679), Section 8, equation (20), already relates the logarithmic series to the harmonically weighted absolute-sine series. On irrational points where the series converges, their normalization gives the same centered identity as Section 3 of this note (the logarithmic series differs by a factor of 4/pi). Accordingly, the centered identity is prior art, not a new result; Section 3 is retained as an expository L² proof and explicit tail bound. The general almost-everywhere convergence conclusion is also prior art. The absolute-sine averaging formula follows from the classical finite sine sum.

The only priority question retained is whether the exact fixed-rational, fixed-displacement scaling statement and explicit finite-n bound in Theorem 1, or an equivalent or stronger theorem, have appeared previously. The derivation uses elementary residue-class Riemann sums, so absence of an identical published formula does not imply substantial mathematical novelty. No world-first claim is made.

Stefan Steinerberger's paper [An amusing sequence of functions](https://arxiv.org/abs/1610.04090) proves eventual strict local minimality at reduced rational points and already employs periodic residue classes. The present statement concerns a fixed rescaled displacement and gives a finite-n error bound. The author's [open-problem list](https://faculty.washington.edu/steinerb/openproblems.pdf) invites a more precise description of the shape of these functions.

A targeted public-literature search did not locate the identical quantitative scaling statement, but it did identify related work and general convergence theory. No exhaustive bibliographic or expert priority check has been conducted. See [NOVELTY.md](NOVELTY.md) for references and limitations. Corrections and earlier references are welcome through GitHub Issues.

## 5. Reproducibility and verification scope

Install Python dependencies using:

    python -m pip install -r requirements.txt
    python verify.py

The numerical checks specialize to the absolute sine function. They are not a proof for general Lipschitz functions and do not use certified interval arithmetic. The script also checks two exact symbolic identities.

Run the exact algebraic checks with a Z3 executable:

    z3 core_inequalities.smt2

Run two machine-checked natural-number lemmas using Lean 4.19.0:

    lean BlockArithmetic.lean

See [VERIFICATION.md](VERIFICATION.md) for the recorded results, scope, and limitations. The full analytic proof is not Lean-certified.

## 6. Attribution and citation

The project was initiated by afdgjop; the mathematical derivations, code and English manuscript were generated with ChatGPT (OpenAI). This credit does not imply that OpenAI endorses the research, that the maintainer independently derived the proofs, or that AI is a legal co-owner. Please cite the repository and its version using the citation metadata. No peer review or claim of first discovery is asserted.
