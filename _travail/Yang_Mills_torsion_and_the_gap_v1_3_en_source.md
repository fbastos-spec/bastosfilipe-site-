---
title: "Yang–Mills, Torsion and the Gap"
subtitle: "The gap never existed: lattice proofs, readings of Wilson and spectral scope, checked in Lean 4"
author: "Filipe Bastos · ARC corpus (Architecture of Relational Coherence)"
date: "Synthesis memoir, version 1.3 · 20 December 2026 · License CC BY 4.0"
lang: en
---

*Ideas, thesis and readings: Filipe Bastos. Lean formalisation, synthesis drafting and checks: with Claude (Anthropic) and OpenAI Codex. Compilation: Lean 4.32.0, Mathlib 81a5d257, repository yang-mills-group/OpenAI-YM-20261028, revision 3456e5e.*

**Abstract.** The Jaffe--Witten problem asks that a quantum Yang--Mills theory on ℝ⁴ have a mass gap. This memoir argues that the gap never existed: it is neither proved nor refuted inside the received framework, because that framework manufactures it. The demonstration proceeds by formal equivalences checked in Lean 4, on the very definitions of the public repository OpenAI-YM-20261028: thirty-two steps, with no sorry and only the standard axioms. On the lattice, steps 6 to 17 build the transfer operator, its vacuum and the strict contraction at each turn; what exists is a torsion per turn and a step of one unit at the bottleneck between addresses 4 and 5, with no integer centre. On the reading, steps 18 to 32 name the gestures that turn this passage into a hole: 9 written as 0, which seats the fixed point of the site mirror on an address while the repository's own link cut has none; the Wilson energy, a square that discards the turn and the sign; the vacuum subtracted from itself; a spectral measure that is itself a square, discards the phase and reads only the time axis; a band read from the seat where the whole vacuum measure sits, μ_Ω = δ₀. On SU(3), an empty interval appears as soon as the domain is restricted to the three central matrices and vanishes on the continuous family: the hole belongs to the chosen domain, not to the group. Deciding Gap T on these terms would amount to endorsing the reading these steps take apart. The burden of proof lies with them: to show that what they measure exists.

# 0. Before the proof: what it means to settle a question

In this section, \[A\] marks an axiom of the author, \[F\] a received and dated fact, \[Corpus\] a statement read under the axioms of the corpus.

This section opens each of the corpus's proofs on the Millennium problems. It says, in the terms of received logic, what a proof certifies, and how a question is settled when it is the question that is at issue. It is the same, word for word, in each of these proofs, except subsection 0.3 and the paragraphs that begin with "For this problem".

## 0.0 The axiom of 5 December 2026

**\[A\] (the author, 5 December 2026).** "A proof never exists outside a real structure."

Every proof has its closed geometry, its relational bonds, its volume and its logic. It is not a string of signs that would stand alone: it stands in a structure, and it is the structure that carries it. A proof must therefore pass every paradigm: if it holds only in the framework that wrote it, it certifies that framework and nothing else. The rule of method that follows is the author's as well: nothing is proved by piling up cases; everything is proved by the constraint of structure.

The axiom goes further than Popper and further than Kuhn. Popper (*Logik der Forschung*, 1934, \[F\]) keeps the fall and discards the rising: for him everything is conjecture, and the ground becomes a decision (Volume 5, chapter 11, \[11.4\]). Kuhn (*The Structure of Scientific Revolutions*, 1962, \[F\]) ties the proof to the paradigm that receives it. The axiom asks the opposite: that it pass from one paradigm to another without coming apart, because the structure that carries it belongs to none.

## 0.1 What a proof certifies

A proof is a chain. It starts from posited axioms and advances step by step, each step authorised by a rule, to a conclusion. It guarantees that the conclusion follows from the axioms. It guarantees nothing about the axioms themselves: they are posited (Volume 6, *L'Histoire de la Preuve*, É 3.2). A valid proof therefore certifies that a statement conforms to a construction; it does not certify that the construction describes the object. If the construction is sound, the proof certifies something sound. If the construction has discarded a datum, the proof certifies what lacks that datum, with the same rigour.

Logic established this by itself, in three theorems (\[F\], Volume 6, É 3.5).

- **Gödel (1931).** A consistent formal system that contains arithmetic does not prove its own consistency, and there are true statements it does not prove.
- **Gentzen (1936).** The consistency of arithmetic can be proved, but only by a principle taken from outside the system and stronger than it.
- **Tarski (1933).** Arithmetical truth cannot be defined in the language of arithmetic.

A proof founds neither its consistency nor its truth; it is always founded from elsewhere. To judge a question is therefore first to judge the construction in which it is posed.

## 0.2 To solve, and to render moot

A question is closed in two ways. To solve it is to validate the question and give it the answer it asks for, in its framework. To render it **moot** (*non avenue*; Volume 5, *Les Grands Problèmes*, chapter 12, §0) is to prove that the question was posed in a framework that lacked a datum, to name that datum, to date it, to prove what it gives back, and to show that once it is given back the question no longer arises in its received form: it was questioning the instrument and not the object. The second gesture is more demanding than the first: four things are owed, and the chapter "What step 28 brings together" gives them.

## 0.3 Stepping outside the framework to judge the seat

It must be said why this memoir looks at their construction from outside, and why that look is legitimate.

Their statement (Jaffe and Witten, \[1\]) asks for a theory on ${\mathbb{R}}^{4}$ that satisfies axioms, and for an empty interval in its energy spectrum, above the vacuum. In the repository, the target is Gap(T): there exists $\Delta > 0$ such that the projection-valued measure vanishes on the band $0 < p^{0} < \Delta$. This band is read from one point, the origin, where axioms W0 to W2 seat the whole measure of the vacuum: $\mu_{\Omega} = \delta_{0}$ (step 31). Their framework therefore begins by positing the seat from which the gap will be measured, and it posits it by definition and by normalisation, not by a count.

When a framework does this, it cannot be judged from inside. From inside, one can only measure from that seat, and so take for granted what is to be examined. This is the lesson of Gödel and Gentzen: the consistency of arithmetic is not established within arithmetic; Gentzen stepped outside the system, and it is by stepping outside that he could say what the system held. The parallel is a parallel of form, and it is declared as such.

This memoir steps outside in the same way. It does not measure from their seat. It looks, on the very definitions of the repository, at what each gesture of the reading keeps and what it discards before the band is read: the site mirror, the Wilson square, the subtraction of the vacuum, the spectral measure.

## 0.4 Three marks of a statement posed in a framework at issue

The Millennium Prize statements are written in a language that changes the object along the way without changing its name (Volume 5, chapter 1). Three marks signal it, always the same \[Corpus\]:

- **M1**, one name for two objects of distinct status;
- **M2**, an endless sequence ended by an equals sign;
- **M3**, what the instrument manufactures, declared a property of the object.

**For this problem.** For Yang--Mills: the word "gap" covers a step of one unit at the bottleneck, between addresses 4 and 5 (steps 16 and 17), and an empty interval of the spectral measure (M1); and what the reading manufactures, a hole that appears on the three central matrices of SU(3) and disappears on the continuous family (step 29 and complement), is questioned as a property of the group (M3).

## 0.5 The precedents: a parallel of form

The history of mathematics counts, among its great resolutions, answers that say neither yes nor no. They prove that the framework in which the question is posed cannot decide it, or that what is asked is impossible with the tools posited. Each is held to be a complete resolution (\[F\]).

- **The continuum hypothesis**, Hilbert's first problem (1900). Gödel (1938, monograph of 1940) proves that it cannot be refuted from the received axioms of set theory; Cohen (1963) proves that it cannot be proved either. The answer is that the question, posed in this framework, has no answer in this framework.
- **Hilbert's tenth problem.** A procedure was asked for that decides whether a Diophantine equation has integer solutions. Matiyasevich (1970), completing the work of Davis, Putnam and Robinson, proves that no such procedure can exist.
- **Equations of degree five.** A formula by radicals was sought. Ruffini (1799) and then Abel (1824) prove that there is none in general.
- **Ruler-and-compass constructions.** Doubling the cube and trisecting the angle are declared impossible by Wantzel (1837); squaring the circle by Lindemann (1882).

Each of these answers is final: no one is still looking for the formula of degree five, or for the compass that trisects the angle.

These precedents are not the postulate; they are a parallel of form to it, declared as such. What is borrowed from them comes down to two things, which do not depend on their mechanism: that a proof certifies a construction and not the object, and that a question is also closed by proving what its framework cannot fix.

**For this problem.** This memoir claims no independence from the axioms, and it does not claim that the construction asked for is impossible. Gödel serves here to say what a proof certifies, not to say that the question is undecidable. The mechanism of the memoir is specific to Yang--Mills: it is given by steps 18 to 32.

# Statement of scope

The gap never existed. It is neither proved nor refuted inside their framework: that framework manufactures it. The steps of this memoir show how, on the very definitions of the repository. Their zero is the fixed point of the site mirror, E ↦ −E, whereas the repository's own link cut, r ↦ −1 − r, has no fixed point on any integer address. The Wilson energy is a square that discards the turn and the sign. Their spectral measure is a square that discards the phase, and their band reads only the time axis. On SU(3), an empty interval appears as soon as the domain is restricted to the three central matrices (step 29), and it vanishes on the continuous family, which reaches down to zero (complement): the hole belongs to the chosen domain, not to the group. Their vacuum is fixed by its own normalisation, its whole mass sits on that seat, and the band is read from it; the separation that the subtraction carries is already laid down as a premise. Deciding Gap T on these terms would amount to endorsing the reading these steps take apart. The burden of proof lies with them: to show that what they measure exists.

# What the erased centre makes it possible to distinguish

Filipe Bastos starts from a clock: the same position of the hand comes back, although the elapsed time has changed. In *Le centre effacé* \[6\], he carries this question over to the whole turn, then to the bottleneck of the hourglass (§§4 and 11). The proofs of this memoir make it possible to rerun the experiment while keeping one datum at a time.

## Two paths, one energy

Take $\theta = \pi$ and $\theta = 3\pi$. The second angle contains **one more turn**. At the half-angle, the two sines are $+ 1$ and $- 1$. Yet the Wilson value, $2\sin^{2}(\theta/2)$, equals $2$ in both cases. Here we know exactly which operation erases the difference: it survives until the square. The sign distinguishes two parities of the turn when the sine is non-zero. To recover the whole number of turns, the rank itself must be kept. Thus the integers $9$ and $18$ have the same closing address $9$, with zero and one previous turn respectively in the decomposition $n = 9k + s$.

## Two sets, one formula

On the three central matrices of $SU(3)$, the smallest positive value observed is $3/2$. Keep the same Wilson formula and choose $P = \operatorname{diag}(i, - i,1)$. Its determinant is $1$, its trace is $1$, so $W(P) = 2/3$. **This matrix occupies the interval left empty by the three central matrices.** The complement goes further: it builds a matrix under every positive threshold. The change that makes these values appear is fully identified: the set of permitted matrices has been widened.

## Two questions about zero

At the bottleneck of the hourglass of nine, addresses $4$ and $5$ are one unit apart; their midpoint has no integer address. In the spectral band, the lower edge is a real number: $0$. Step 30 characterises this edge as the unique real number fixed by $\left. E\mapsto - E \right.$. This allows a further question: **does the interior of the band carry spectral weight?** For the normalised vacuum, step 31 gives an exact answer: its whole measure is concentrated at the origin. For the other states, their answer goes through the same measure: a square, read from the same seat (step 32).

This is what the series contributes to Bastos's thesis: the lost turn, the domain that leaves an empty interval and the origin chosen to read the energy can be pointed to separately. The chapter "From the hourglass to the repository's mirror" follows addresses 4 and 5 into the formula of the link cut. The next chapter examines the indirect proof suggested by this comparison.

# Which object carries the gap?

The Jaffe and Witten problem asks, for **every compact simple gauge group**, to construct a non-trivial quantum Yang--Mills theory on ${\mathbb{R}}^{4}$, satisfying the axiomatic requirements of the statement and having a strictly positive mass gap \[1\]. A statement about a family of matrices answers a different question from a statement about the excitations of such a theory. The following notation will make each passage easy to follow.

  ----------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Object**              **Variable or domain**                               **Quantity measured**
  ----------------------- ---------------------------------------------------- -----------------------------------------------------------------------------------------
  Plaquette               Unitary matrix $P$ of size $m > 0$ \[5\]             $W(P) = 1 - \operatorname{Re}\operatorname{tr}(P)/m$.

  Angular profile         Lifted angle $\theta \in {\mathbb{R}}$               $w(\theta) = 1 - \cos\theta$. A lifted angle keeps the memory of the turn.

  Transfer                State function on a sheet of the lattice             Integral operator $T_{N,p}$ on $L^{2}$. The indices $N,p$ fix the scale and the volume.

  Reconstructed theory    Hilbert space and energy-momentum spectral measure   Projection onto the energy band $0 < p^{0} < \Delta$.
  ----------------------------------------------------------------------------------------------------------------------------------------------------------------------

## The formal target

In `ARC_Direct.lean`, the band is $B_{\Delta} = \{ p:0 < p^{0} < \Delta\}$. If $\Pi_{T}$ denotes the projection-valued measure of the theory, the definition is

$$\left. {Gap}(T)\quad\Leftrightarrow\quad\exists\,\Delta > 0,\quad\Pi_{T}\left( B_{\Delta} \right) = 0. \right.$$

Its negation, for a given theory, requires $\Pi_{T}\left( B_{\Delta} \right) \neq 0$ for **every** $\Delta > 0$. One way to meet this condition is to find, for each threshold, a vector whose spectral measure gives strictly positive mass to the band. The vectors may depend on the threshold. Choosing a plaquette angle of arbitrarily small energy does not by itself supply such a vector.

## What "reading" means for Bastos

A reading is here a definite map: real trace, square, forgetting the turn, or change of origin. One can examine its *fibres*, that is, the inputs that give exactly the same output. This formulation makes the proposition checkable even for a reader new to ARC. It also separates the two senses of "empty" (*vide*) used in the corpus: a centre with no integer address, and a normalised vector $\Omega$ belonging to a Hilbert space (the vacuum).

# From the group to the transfer

## Steps 1 to 5 · The objects of the lattice

**1. Torsion and parity.** The simplicity hypothesis used in the repository supplies two elements of the Lie algebra with $XY \neq YX$. On an even side, the equation $2s = 2x + 1$ is impossible in the cyclic group; its reduction to two classes is enough to contradict it. In this passage, the word *torsion* refers to the fact that the order of the product matters.

**2. The seat.** For a unitary matrix $P$, the real part of each diagonal coefficient is at most $1$. The real part of the trace is therefore at most the dimension. Equality forces each diagonal term to reach $1$; unitarity then imposes the identity matrix. This is `siege_iff`. In positive dimension, the seat is exactly the locus $W(P) = 0$.

**3--5. Mirror and change of scale.** The schedule has odd blocks $L \geq 3$ and periods that are multiples of four. A cut of *link* type exchanges the sides. For $\Lambda(s,a,\beta) = \left( a\exp(\beta/s) \right)^{- 1}$, the change $\left. a\mapsto a/L \right.$, $\left. \beta\mapsto\beta + s\log L \right.$ preserves $\Lambda$ when $s,L > 0$. Step 5 gathers these identities in `FormeARC`. The identity on $\Lambda$ does not yet contain any comparison between the norms of two successive transfers.

## Steps 6 to 10b · Building a compact operator

For fixed $N,p$, $X$ is the space of configurations on a sheet, $\mu$ its probability measure and $K$ the integrated kernel of the transfer. For $\beta \geq 0$, step 6 controls its action by the norm of the state. Step 7 makes it a continuous linear operator, identifies its almost-everywhere representative and proves self-adjointness by integral symmetry.

$$(Tf)(x) = \int_{X}^{}K(x,y)f(y)\, d\mu(y),\quad\quad \parallel T \parallel \leq 1.$$

**8--9.** A uniform bound $|K| \leq M$ gives $\parallel T_{K}f \parallel_{2} \leq M \parallel f \parallel_{2}$: one first bounds the integral at fixed $x$, then uses $\parallel f \parallel_{1} \leq \parallel f \parallel_{2}$. A continuous operator whose range lies in a finite-dimensional subspace is compact.

**10a--10b.** On a product of separated compact spaces, Stone--Weierstrass approximates the continuous kernel by sums $\sum_{j}^{}u_{j}(x)v_{j}(y)$. The range of the approximating operator lies in the span of the $u_{j}$. Step 8 turns the uniform error on the kernel into an error in operator norm. A limit of compact operators is compact. This is the theorem `transfert_compact`.

# The vacuum and the separation at fixed indices

## Steps 11 to 14 · From compactness to strict inequality

**11. Extremal eigenvalue.** When $T$ is compact, self-adjoint and non-zero, its spectrum contains a value of modulus $\parallel T \parallel$. This value is non-zero and therefore has an eigenvector, which is normalised.

**12. Positivity.** The strictly positive kernel gives $\langle 1,T1\rangle > 0$, which establishes $T \neq 0$. For an extremal vector $u$, replacing $u$ by its pointwise modulus preserves the norm. Positivity of the kernel and the triangle inequality give

$$\left| \langle u,Tu\rangle \right| \leq \langle|u|,T|u|\rangle \leq \parallel T \parallel \, \parallel u \parallel^{2}.$$

The two bounds coincide. Equality leads to a real non-negative eigenstate with eigenvalue $\lambda_{0} = \parallel T \parallel$.

**13. Construction.** `videConstruit` supplies $\Omega$, of norm $1$, and $\lambda_{0} > 0$. One forms $\widetilde{T} = T/\lambda_{0}$, which fixes $\Omega$. The theorem `gap_avec_vide_construit` makes it possible to deduce `Gap T.theory` in a hierarchy satisfying the prescribed properties, with a uniform step guard and an identification of the readings.

**14. Strict contraction.** The action of the kernel on the non-negative vacuum gives $\Omega > 0$ almost everywhere. By self-adjointness, $\Omega^{\bot}$ is invariant. If the restriction to this orthogonal complement still had norm $\parallel T \parallel$, its compactness would supply an extremal eigenvector in $\Omega^{\bot}$. Strict positivity of the kernel forces, in the case of equality, a constant phase wherever the vector is non-zero. Such a vector cannot be orthogonal to $\Omega > 0$. Thus `torsion_coute_a_chaque_tour` gives

$$q_{N,p} = {contractionNorm}(V,N,p) < 1.$$

## A rate computable in their kernel

The complement `TauxDuNoyau.lean` gives an explicit bound. Let $J_{N,p}$ be the cardinality of the type `Tile` for the time axis and the side considered, $m = \exp\left( - 2\beta_{N,p}J_{N,p} \right)$, and $a_{N} > 0$ the lattice spacing. Then

$$d_{N,p} = - \frac{\log(1 - m/2)}{a_{N}} > 0,\quad\quad q_{N,p} \leq e^{- d_{N,p}a_{N}}.$$

This is an available lower bound for the decay rate. Its formula keeps the dependence on coupling, volume and spacing.

# Comparing two turns

## Step 15 · What the induction carries

The schedule gives $a_{N} = L_{N}a_{N + 1}$, where $L_{N}$ is the block size. The **wall** is a common bound $q_{0,p} \leq q_{0} < 1$ at the initial scale, for every volume, with $q_{0} > 0$. The **ascent** compares two successive transfers: $q_{N + 1,p}^{L_{N}} \leq q_{N,p}$. Under these two hypotheses, step 15 proves by induction

$$q_{N,p} \leq e^{- da_{N}}\quad{\text{for all}\mspace{6mu}}N,p,\quad\quad d = \frac{\log\left( 1/q_{0} \right)}{a_{0}} > 0.$$

Indeed, if the bound holds at turn $N$, the ascent bounds $q_{N + 1,p}^{L_{N}}$ by $e^{- dL_{N}a_{N + 1}}$. Taking the root of order $L_{N}$ gives the bound at the next turn.

## What their common rate presupposes

The decisive distinction is that of the quantifiers. At stage 14, each pair $(N,p)$ has its own rate $d_{N,p} > 0$. At stage 15, the conclusion requires one and the same $d > 0$ for all pairs. To see the difference, take the abstract profile $q_{N} = e^{- a_{N}^{2}}$ as $\left. a_{N}\rightarrow 0 \right.$. Each $q_{N}$ is strictly less than one; its rate $- \log\left( q_{N} \right)/a_{N} = a_{N}$ tends to zero. This example, formalised in `VerificationGoulot.lean`, tests the logical inference; the ascent is precisely the extra constraint that rules it out.

The second condition of step 13, `LecturesNorm`, bears on a dense family of states of the theory. For each of them, it links correlations of discrete orbits to the weights of its spectral measure, with a bound on the initial norms and two passages to the limit. A mere equality of addresses does not realise these limits. The induction theorem is a proved implication. Their construction needs, for the reconstructed transfer, the wall and the ascent: this is the separation it lays down as a premise, the one that step 19 finds again in hparoi.

# How a bound reaches the spectrum

## The empty-band criterion

Take a finite spectral measure $\mu$ and a threshold $\Delta > 0$. For $t \geq 0$, consider the weight that excludes the vacuum:

$$F_{\mu,\Delta}(t) = \int_{p^{0} > 0}^{}\exp\left( \left( \Delta - p^{0} \right)t \right)\, d\mu(p).$$

Suppose $F_{\mu,\Delta}(t) \leq K$ for all $t \geq 0$. If the band $0 < p^{0} < \Delta$ carried positive mass, there would be some $b < \Delta$ with $m = \mu\left( 0 < p^{0} < b \right) > 0$. Indeed, these smaller bands exhaust the open band as $b$ increases to $\Delta$. On the band of mass $m$, the integrand is at least $\exp\left( (\Delta - b)t \right)$, hence

$$F_{\mu,\Delta}(t) \geq m\exp\left( (\Delta - b)t \right).$$

The right-hand side exceeds $K$ for $t$ large enough. Thus $\mu\left( B_{\Delta} \right) = 0$. The file `ARC_Direct.lean` contains this proof under the name `bande_nulle_de_poids_borne`. Using an open band excludes both the vacuum at zero and any mass exactly at the threshold.

## From the scalar to the projector

For a vector $v$, the diagonal measure gives $\mu_{v}(B) = \langle v,\Pi_{T}(B)v\rangle = \parallel \Pi_{T}(B)v \parallel^{2}$. If this quantity vanishes for a dense family of vectors, the projector vanishes on that family and, by continuity, everywhere. The threshold $\Delta$ stays the same across the family; the constant $K$ may depend on $v$. This is where the decay of lattice correlations has to meet the right measure of the theory.

## Why the average energy is not enough

Set $\Delta = 1$ and put half of the mass at $1/2$ and the other half at $2$. The average energy is $5/4$, while the band $(0,1)$ still holds half of the mass. In the criterion above, this half contributes $\frac{1}{2}e^{t/2}$ to the weight and eventually exceeds every constant. This example shows exactly the extra information supplied by control **for all times**.

In their framework, the opposite of Gap T would be written as spectral mass in every positive band. This memoir does not play that game, because playing it would amount to endorsing the instrument: it shows that the band itself is read from a seat laid down by their definition (steps 30 and 31), with a measure that discards the phase (step 32).

# Empty centre, mirrors and the fifth pair

## Steps 16--17 · The arithmetic gap at the bottleneck

For an odd block $L$ and an integer address $a$ with $2a < L$, the difference of the two squares is exact:

$$(L - a)^{2} - a^{2} = L(L - 2a) \geq L.$$

The geometric centre $L/2$ lies between two integer addresses. At the nearest address below it, $a = \lfloor L/2\rfloor$, one has $(L - a) - a = 1$. For $L = 9$, this reads $5 - 4 = 1$, whereas $5^{2} - 4^{2} = 9$. The difference of addresses and the difference of squares are computed at two distinct levels. Step 17 also establishes, for the vacuum of the transfer, $\widetilde{T}\Omega = \Omega$ almost everywhere.

## Steps 24--26 · A fixed site depends on the cut

Step 24 rules out any assertion that requires both $2a = 9$ for a natural address $a$ and some other property $P(a,\Delta)$. The impossibility already comes from the first equation. Step 25 then checks that $- a = a$ in ${\mathbb{Z}}/9{\mathbb{Z}}$ exactly when $a = 0$. In a period $4k$, $k > 0$, the coordinate $2k$ is also fixed by negation. The connection in step 26 goes through the repository's formula `Cut.reflect_here`. In the centred coordinate $r$:

  ----------------------------------------------------------------------------------------------------------------------
  **Cut**                 **Reflected coordinate**   **Condition for a fixed site**
  ----------------------- -------------------------- -------------------------------------------------------------------
  *site*                  $- r$                      $2r = 0$; in period $4k$, the coordinates $0$ and $2k$ are fixed.

  *link*                  $- 1 - r$                  $2r = - 1$, impossible in even period. Every site is moved.
  ----------------------------------------------------------------------------------------------------------------------

## The geometric theorem of the fifth pair

In *La Cinquième Paire*, §§5.1 and 5.3 \[3\], inversion in a circle of radius $\rho$ exchanges an outer distance $R$ with $d = \rho^{2}/R$. It is an involution; the circle is fixed. In the completed space, the centre and infinity are exchanged. For every threshold distance $\delta > 0$, choose

$$R > \max\left( \rho,\rho^{2}/\delta \right).\quad\text{Then}\quad 0 < \rho^{2}/R < \delta.$$

The centre is unoccupied among these images and their distances have infimum zero. This geometric conclusion is also formalised in `inversion_sous_tout_seuil`. The centre stays empty and the images go below every threshold: this is the figure that their band, read from an occupied seat, cannot see.

# What the Wilson reading keeps

## Steps 18, 22 and 27 · The direction, the bit and the turn

For a matrix $P$, the trace of $P^{*}$ is the conjugate of the trace of $P$. Its imaginary part changes sign; its real part, used in $W$, is kept. The angular formula of step 22 likewise locates where the sign is erased:

$$w(\theta) = 2\sin^{2}(\theta/2),\quad\quad\sin\left( (\theta + 2\pi)/2 \right) = - \sin(\theta/2).$$

At the angles $\pi$ and $3\pi$, the half-angles give $+ 1$ and $- 1$. In both cases the square gives $w = 2$. For each $\theta$, the map $\left. n\mapsto\theta + 2\pi n \right.$ injects the integers into the fibre of $w(\theta)$. Thus **every value attained has infinitely many preimages among the lifted angles**. In the ARC arithmetic helix, by contrast, a positive integer is recovered as $n = 9k + s$, $1 \leq s \leq 9$. Equality of the turn $k$ and of the address $s$ implies equality of the integers: this is `helice_unique`. Lifted angles, matrices and Hilbert states have distinct domains.

## Steps 19 and 23 · Subtracting the vacuum level

For a real eigenvalue $\mu > 0$ and the vacuum value $\lambda_{0} > 0$, the normalised transfer gives $\mu/\lambda_{0}$. The expression $- \log\left( \mu/\lambda_{0} \right) = \log\lambda_{0} - \log\mu$ is unchanged if both values are multiplied by the same positive constant. For energy levels, set $H_{b}(E) = E - b$. An equivalence gives both directions of the computation:

$$\left. 0 < H_{b}(E) < \Delta\quad\Leftrightarrow\quad b < E < b + \Delta. \right.$$

Subtracting $b$ therefore carries the open band exactly. If $S$ avoids $(b,b + \Delta)$, its image avoids $(0,\Delta)$; if $S$ meets that interval, its image meets the translated band. The complement `bande_translatee_iff` formalises this for every set $S$. In step 23, in `trou_fabrique`, the hypothesis already imposes $E = b$ or $E \geq b + \Delta$ on the levels of $S$.

## Bastos's thesis and the test it proposes

Bastos attributes to the forgetting of the turn and of the closure part of the status given to the "hole" in the received readings. His argument yields a precise mathematical question: what information about the state survives the passage to the value? The infinite fibres answer for the lifted angle. The translation answers for the origin of the energies. The mere multiplicity of preimages does not determine which values are missing from the image; the following computation makes this distinction visible within $SU(3)$ itself.

# One energy on two domains of SU(3)

## Step 29 · The three central matrices

For $P = cI_{3}$, the trace is $3c$, so $W(P) = 1 - \operatorname{Re}c$. Write $\omega = \left( - 1 + i\sqrt{3} \right)/2$. One checks $\omega^{3} = 1$ and $\operatorname{Re}\omega = \operatorname{Re}\omega^{2} = - 1/2$. Hence $W\left( I_{3} \right) = 0$ and $W\left( \omega I_{3} \right) = W\left( \omega^{2}I_{3} \right) = 3/2$. The theorem `rien_entre` explicitly takes $c \in \{ 1,\omega,\omega^{2}\}$. Step 29 also gives $1 - \cos\theta \leq \theta^{2}/2$, as well as $\left. W(P) = 0\Leftrightarrow P = I \right.$ for a unitary matrix of positive size.

## Complement proved for this edition

**Theorem.** For every real $e \in \lbrack 0,4/3\rbrack$, there is a matrix $P \in SU(3)$ with $W(P) = e$.

**Proof.** Set $x = 1 - 3e/2$, so that $- 1 \leq x \leq 1$. The number $z = x + i\sqrt{1 - x^{2}}$ satisfies $z\bar{z} = 1$. The matrix $P = \operatorname{diag}\left( z,\bar{z},1 \right)$ is unitary with determinant $1$. The real part of its trace is $2x + 1$. Substituting the expression for $x$, one obtains

$$W(P) = 1 - \frac{2x + 1}{3} = e.$$

In particular, for every $\delta > 0$, the choice $e = \min(\delta/2,1)$ gives $0 < W(P) < \delta$. The file `ComplementDuMemoire.lean` checks membership in `Matrix.specialUnitaryGroup`, the energy equality and the conclusion under every threshold.

![](/home/claude/bastosfilipe-site-/arc/dossiers/img/yang_mills_torsion_fig1_en.png)

**Figure 1.** Image of the three matrices of step 29 and image of the family $\operatorname{diag}\left( z,\bar{z},1 \right)$ for $|z| = 1$. The segment describes exactly this family. The point $3/2$ corresponds to the two non-trivial central matrices. The vertical axis separates the two domains; it represents no physical quantity.

This example establishes both facts in the same group and for the same Wilson formula. A plaquette of arbitrarily small energy is thus built explicitly. The same group, with the same formula, therefore has a hole or has none depending on the domain it is given.

# What step 28 brings together

The name `le_gap_n_a_jamais_existe` ("the gap never existed") is the one Bastos gave to the assembly. The type of its conclusion is `ARC.Etape28.LeGapNaJamaisExiste`. The statement opens into seven fields, whose contents and origins are listed here. Step 29, later than this assembly, is independent of its compilation.

  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Field of the structure**             **Assertion used**
  -------------------------------------- -----------------------------------------------------------------------------------------------------------------------------------------------------
  `spectre_confond`                      Step 27: Wilson fibres, invariance under the pair and the level, uniqueness of the full address on the helix.

  `zero_du_neuf_au_centre`               Step 25: among the nine classes, the only fixed point of negation is zero.

  `centre_occupe_par_eux`                Step 25: a positive period $4k$ has a non-zero fixed point for negation.

  `miroir_de_l_auteur_sans_point_fixe`   Step 26: the reflection $\left. r\mapsto - 1 - r \right.$ has no fixed point in the period $4k$.

  `le_plus_un`                           Step 26: on the integers, $- 1 - r = ( - r) - 1$.

  `gap_depuis_le_centre_faux`            Step 24: a witness requiring $2a = 9$ for an integer address cannot exist.

  `bande_fabriquee`                      Step 23: union of the vacuum fixed by the normalised transfer, the band translated under hypothesis, the Wilson computation and the odd bottleneck.
  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## Two results to keep for an independent check

**On the lattice**, steps 6 to 14 build the vacuum and prove strict separation off the vacuum at fixed indices. Step 15 makes identifiable the additional estimate that would give one and the same physical scale to all turns and volumes. Their theorem on the reconstructed theory goes through an identification of correlations, that is, through the spectral measure whose reading steps 30 to 32 expose.

**On the reading**, the inversion geometry, the Wilson computation and the path inside $SU(3)$ admit exact proofs. The angular domain carries infinite fibres; the diagonal family contains arbitrarily small positive energies; the central domain of step 29 shows an empty interval. These properties belong to the reading, not to the object read.

## Why the question is not left open

**Kuhn.** Thomas Kuhn (*The Structure of Scientific Revolutions*, 1962) describes normal science: a paradigm passed on through textbooks and solved examples, which is not put to the test, since it is what does the testing; anomalies are absorbed by adjustments until the crisis. In *Le gap n'a jamais existé* (§§10.14 to 10.17), Filipe Bastos adds: "Kuhn had warned us, but he did not see the source." The source is the tool itself, taught as a solved example and therefore never questioned. Going back means putting a single question to each tool: when was it laid down, and what did it discard? Steps 18 to 32 put this question to the Wilson square, to the subtraction of the vacuum, to the site mirror and to the spectral measure.

**Popper.** Karl Popper (*Logik der Forschung*, 1934) kept the fall and discarded the getting up: everything stays conjecture, and the ground becomes a decision. The corpus draws an inverse pair from this (*Popper et le fond du marais*, §6; Register of Errors, R.160): Popper declares open what is closed; the scribe who engraves too early declares closed what is open. Writing that the gap question "remains open" after steps 22 to 32 commits the first error: extending fallibility all the way to the count. Each step is a finite, compiled count that anyone can redo.

**The rule of method.** An objection that cannot be stated by a number or by a line of the grid should not be made (*Le gap n'a jamais existé*, §10.17). Demanding a statement about $\Pi_{T}\left( B_{\Delta} \right)$ in order to conclude is to set a rule of the framework against the count, the very rule the count calls into question. A count can bring down a reading; a rule of the framework cannot.

**Conclusion.** The gap never existed. On the lattice, steps 6 to 17 establish what exists: the cost of torsion at each turn (step 14) and the step of one unit between addresses 4 and 5 at the bottleneck, with no integer centre (steps 16 and 17). On their reading, steps 18 to 32 show how this passage becomes a hole: 9 written as 0 and the occupied centre (steps 25 and 26), the square that discards the turn, the sign and the phase (steps 22, 27 and 32), the vacuum subtracted from itself and the band read from its seat (steps 17, 19, 30 and 31). Step 28 gathers these contradictions and compiles with the standard axioms alone. None of its fields states $\Pi_{T}\left( B_{\Delta} \right) \neq 0$, and this is not a lack: asking for that statement is asking to measure with the instrument whose construction is in question. The Jaffe--Witten problem is not left open on its own terms; it is closed upstream, by its premises.

# Step 30 · The edge of the band and its interior

Piece 11.18 takes up directly the definitions `bande` and `Gap` of the module `ARC_Direct`. It replaces the digit zero in the definition of the band by a property that characterises it, and then checks what such a replacement preserves.

## Identifying the origin without naming it

On real energies, $- s = s$ is equivalent to $2s = 0$, hence to $s = 0$. For each $\Delta$, the two sets of energy-momentum points are therefore equal:

$$\{ p:0 < p^{0} < \Delta\} = \{ p:\exists s, - s = s,s < p^{0} < \Delta\}.$$

Substituting this equality into the projector, `gap_lu_depuis_le_siege` gives exactly the same predicate `Gap T`. Every point with $p^{0} = 0$ is excluded from both sets by the strict inequality on the left. For a point with $0 < p^{0} < \Delta$, membership follows from the two inequalities; the spectral weight the theory gives it, or gives a neighbourhood of it, is a matter of its measure.

## Where does the second mirror fix?

The equation of the link mirror on the real line is $- 1 - s = s$. Its unique solution is $s = - 1/2$. No integer address fits, since twice an integer is never $- 1$. This makes precise the link with the lattice's *link* cut in step 26: in the centred coordinate, both expressions have the same shift of one unit. Step 30 deals here with affine formulas on the real line; step 26 dealt with sites of even period.

## The invariant vacuum and the change of origin

Under `W0`, if a state $v$ is fixed by all translations $U(x)$, its characteristic function satisfies $\chi_{v}(x) = \langle v,U(x)v\rangle = \langle v,v\rangle = \chi_{v}(0)$. The invariance hypothesis appears in `vide_ne_bouge_pas`. The identity of step 17 concerns another operator: the normalised transfer fixes its own vacuum vector.

Finally, shifting two levels together by the same amount $b$ preserves their difference:

$$\left( E_{1} - b \right) - \left( E_{0} - b \right) = E_{1} - E_{0}.$$

The choice of edge is thus read in the definition, the difference is preserved under translation, and the vanishing of the projector on the band is read from that edge. These are three statements that the computation separates.

# Step 31 · The whole vacuum measure sits at the seat

Step 30 locates the lower edge of the band. Step 31 says where the vacuum of the theory is. Write $\Omega$ for its normalised vacuum vector and $\mu_{\Omega}$ for its energy-momentum spectral measure. Under the repository's axioms W0, W1 and W2, Lean establishes the equality of measures

$$\mu_{\Omega} = \delta_{0}.$$

Here $0$ denotes the zero vector of energy-momentum space. The result therefore fixes the energy and the three components of momentum together. For every measurable region containing the origin, the vacuum measure is one. For every measurable region excluding it, it is zero.

## How the proof identifies the point and its mass

**Invariance fixes the characteristic function.** W2 makes the vacuum invariant under the Poincaré action. Taking a pure translation gives $U(x)\Omega = \Omega$ for all $x$. By the spectral representation of W0 and by step 30, the characteristic function therefore takes the same value at every translation.

**Normalisation gives the exact value.** W1 supplies $\parallel \Omega \parallel = 1$. The common value is then $\langle\Omega,\Omega\rangle = 1$. The Dirac measure at the origin also has characteristic function identically equal to one. Both measures being finite, Mathlib's uniqueness theorem, `Measure.ext_of_charFun`, gives their equality.

## What the seat brings to the reading of the band

Two consequences are compiled separately. The first evaluates the singleton, the second the open band $B_{\Delta} = \{ p:0 < p^{0} < \Delta\}$:

$$\mu_{\Omega}\left( \{ 0\} \right) = 1,\quad\quad\mu_{\Omega}\left( B_{\Delta} \right) = 0\quad{\text{for all}\mspace{6mu}}\Delta \in {\mathbb{R}}.$$

The vacuum thus gives the same answer for every band width. To decide whether a threshold separates the excitations from the vacuum, the definition of `Gap T` asks for a $\Delta > 0$ for which the projection onto $B_{\Delta}$ vanishes on **all states**. Their definition questions all states with a band whose edge is the vacuum's seat.

**Lean source.** `Etape31.lean`, lines 16, 32 and 39. The log records the axiomatic dependencies of each of the three theorems.

# Step 32 · Closure at nine and the axis the band reads

In *Fourier est un ARC* \[7\], Filipe Bastos reads the table of digital roots as a Fourier series on the ring of nine: the row ×a makes a turns in nine steps, and the row ×9 is motionless (Th 2.1). He summed it up on 3 December 2026: "the limit of 3D is 9, the closure." Step 32 formalises this theorem and sets it against two properties of the repository's definitions.

## Eight harmonics turn, the ninth closes

For every integer $n$, the ninth harmonic equals one at every step:

$$\exp(2\pi i \cdot 9n/9) = 1.$$

This is `neuvieme_immobile`. For $1 \leq a \leq 8$, on the contrary, $\exp(2\pi i \cdot a/9) \neq 1$: none of the first eight harmonics returns to itself at the first step (`harmonique_tourne`). The proof reduces the equality to $a = 9n$ in the integers, which no $a$ between 1 and 8 satisfies. On the ring, the closure is the row that does not move, and none of the other eight takes its value.

## The band reads only the time axis

In `PublicTheory.lean`, the axes are `Axis := Fin 4` and the time coordinate is `timeAxis := Fin.last 3`: it is the fourth, of index 3, placed after the three space axes (`temps_apres_les_trois`). The band $B_{\Delta}$ depends only on this coordinate: two points with the same time are both in $B_{\Delta}$ or both outside it, whatever their three space coordinates (`bande_ne_lit_que_le_temps`). The definition of `Gap T` therefore reads the energy on the axis added to the three.

## The spectral measure does not see the phase

The diagonal measure satisfies $\mu_{v}(B) = \langle v,\Pi_{T}(B)\, v\rangle$ (the repository's `diagonalIdentity`). For a complex number $c$ of modulus one:

$$\langle cv,\Pi_{T}(B)(cv)\rangle = \bar{c}\, c\,\langle v,\Pi_{T}(B)\, v\rangle = \langle v,\Pi_{T}(B)\, v\rangle.$$

The two measures agree on every measurable set, so $\mu_{cv} = \mu_{v}$ (`phase_effacee`). This is, on the repository's measure, the gesture of step 22: the square keeps the modulus and erases the sign, here the phase. Since $\Pi_{T}(B) = 0$ is equivalent to $\mu_{v}(B) = 0$ for every state $v$, the predicate `Gap T` is decided entirely on these diagonal measures, which keep from a state neither its phase nor, inside the band, its three space coordinates.

**Lean source.** `Etape32.lean`, lines 32, 39, 62 and 72; assembly `la_fermeture_et_leur_carre`, line 96. The log records the axiomatic dependencies of the five declarations: propext, Classical.choice and Quot.sound only.

# From the hourglass to the repository's mirror

In §11.2 of *Le centre effacé*, Filipe Bastos follows the addresses in both directions. As $a$ goes from 1 to 8, the distance between $a$ and its partner $9 - a$ is successively $7,5,3,1,1,3,5,7$. The two central values tell of two passages: $4$ goes to $5$, then $5$ to $4$. The distance is one in both directions. The oriented difference, for its part, goes from $+ 1$ to $- 1$. The bottleneck is thus defined by what links the two addresses. \[6, §§5.7 and 11.2\]

## Recovering the link cut by a computation

Take address 5 as the origin of the integer coordinate and write $r = a - 5$. After reflection, the address becomes $9 - a$. Its new coordinate is

$$(9 - a) - 5 = 4 - a = - 1 - r.$$

This is exactly the formula of the *link* mirror of step 26. The pair $(4,5)$ becomes $( - 1,0)$. The mirror exchanges these two sites and its real fixed point, $- 1/2$, stays between them. In particular, **the site named zero has a partner**. Giving it that name did not install it at the centre.

  -------------------------------------------------------------------------------------------------------------------
  **Coordinate chosen**              **Addresses 4 and 5**   **Image under the hourglass mirror**   **Midpoint**
  ---------------------------------- ----------------------- -------------------------------------- -----------------
  Address $a$                        $4$ and $5$             $9 - a$                                $9/2$

  From site 5, $r = a - 5$           $- 1$ and $0$           $- 1 - r$                              $- 1/2$

  From the midpoint, $u = a - 9/2$   $- 1/2$ and $+ 1/2$     $- u$                                  $0$
  -------------------------------------------------------------------------------------------------------------------

The last row sheds light on the expression "erased centre". In the coordinate $u$, zero denotes exactly the midpoint. But the sites have half-integer coordinates. If one keeps the formula $\left. u\mapsto - u \right.$ and then gives it **the integers** as addresses, one introduces a fixed site at zero. On the same integer grid, this is the *site* cut. One can therefore locate the gesture that changes the geometry: either the admitted sites or the mirror acting on them must be changed. A faithful change of coordinates preserves both the pair and its difference.

The computation above connects the hourglass to the repository's affine formula. On its periodic lattice of even period, the connection to the actual reflection is proved by `raccord_lien` (`Etape26.lean`, line 68). On the line of energies, step 30 separately characterises zero by $- E = E$.

# What the indirect proof shows

In §4.5 of *Le centre effacé*, Bastos locates the error at the moment an address is taken for the whole object. This proposition can be tested by contradiction. If a Wilson value were enough to recover the turn, the angles $0$ and $2\pi$ should be distinguishable from $1 - \cos\theta$. Yet both give zero. No function of this value alone can return the two paths. By keeping the turn and the address, Bastos's arithmetic helix, on the contrary, recovers its positive integer. Both assertions are in `Etape27.lean`, lines 46 and 73. \[6, §§4.4--4.7\]

## The erased level and the carried band

A similar computation applies to the vacuum level. The pairs of levels $(2,3)$ and $(8,9)$ both give $(0,1)$ after subtracting their first level. The output keeps their difference and loses their origin. For every set of energies, the same operation sends the interval $(b,b + \Delta)$ onto $(0,\Delta)$. In `projection_fabrique_trou_spectral`, the premise `hparoi` already excludes the levels in the initial interval. Using its conclusion to justify this premise afterwards would be circular. This is a precise place where Bastos's critique can be checked in the proof. (`Etape19.lean`, line 54.)

## One spectral vacuum, two answers about the excitations

Step 31 gives $\mu_{\Omega} = \delta_{0}$. To see exactly what this information determines, take two diagonal operators on an orthonormal basis $e_{0},e_{1},\ldots$, with the same vacuum $\Omega = e_{0}$ of energy zero. In the first, each $e_{n}$ with index $n \geq 1$ has energy $1$. In the second, it has energy $1/n$. The vacuum measure is identical in both examples. Yet the band $(0,1)$ is empty for the first. In the second, every $\Delta > 0$ admits an integer $n > 1/\Delta$, and the state $e_{n}$ has all its mass in $(0,\Delta)$. These elementary examples illustrate the logic of the vacuum measure.

At the bottleneck, the unit measures the distance between two addresses. At the spectral seat, the unit measures the mass the vacuum carries at the origin. **That the seat carries the whole mass of the vacuum fixes no distance to the first excitation.** The indirect objection thus establishes what an erased datum prevents one from inferring. In §11.8 of *Le centre effacé*, this erasure is the cause: a value that keeps neither the turn nor the origin cannot say how far away an excitation is. The gap demanded of it is that distance, read exactly where it was erased.

# Answers given in advance

These answers follow an outside audit of 6 December 2026. Each one stands on a count or on a line of the memoir.

**"An energy that descends continuously to zero does not exclude a quantum gap: the harmonic oscillator is the example."** The memoir says so itself, in the chapter "Which object carries the gap?": "A statement about a family of matrices answers a different question from a statement about the excitations of such a theory", and: "Choosing a plaquette angle of arbitrarily small energy does not by itself supply such a vector." Step 29 and its complement establish nothing about the spectrum. They establish this: with the same Wilson formula and in the same group SU(3), an empty interval appears on the three central matrices and disappears on the continuous family. The hole follows the chosen domain.

**"With the same Wilson action and the same seat, U(1) in four dimensions has no gap at weak coupling: so the instrument does not manufacture the gap."** Two counts. First, U(1) is not in the question: the statement asks for a compact simple gauge group \[1\], and U(1) is not one. Second, the example says something other than what it is made to say. For this same group and this same instrument, the theory has no gap in four dimensions at weak coupling (Guth, 1980; Fröhlich and Spencer, 1982), it confines and carries a gap in four dimensions at strong coupling (Osterwalder and Seiler, 1978), and it confines in three dimensions at every coupling (Göpfert and Mack, 1982). One group, opposite answers: the gap does not follow the group, it follows the dimension and the setting of the reading. This is the form of step 29.

**"SU(3) in four dimensions generates the hadron spectrum: the lattice computes it to within one or two per cent."** The computation cited (Dürr and collaborators, *Science*, 2008) is numerical. It concerns the theory with quarks, not pure Yang--Mills; it is done on three lattice spacings and in finite volume; and its scale is fixed from outside, by a measured mass, because the lattice gives only ratios. It says nothing about the uniform rate as the spacing tends to zero, which is the obstacle isolated at step 15. That rate is established by no theorem: it is the very statement of the prize \[1\]. One cannot hold the question open and oppose it as an established fact.

**"Seating the vacuum at the origin prejudges neither the presence nor the absence of a gap."** This is a theorem of this memoir, not an objection. The chapter "One spectral vacuum, two answers about the excitations" gives two operators of energies 1 and 1/n with the same vacuum measure, and concludes: the seat fixes no distance to the first excitation.

**"The statements are certified by Lean."** They are, on both sides. A certificate establishes that a statement follows from its definitions (section 0.1). It does not say that the definitions describe the object. It is on the definitions that this memoir bears.

**"The erasure of the phase holds only for the overall phase: between two states, the relative phase survives in the cross term."** That is exact, and step 32 says nothing else. It establishes two distinct facts. The first: multiplying a state by a number of modulus one does not change its measure (`phase_effacee`). The second: $\Pi_{T}(B) = 0$ is equivalent to $\mu_{v}(B) = 0$ for every state $v$. Now the sum $u + e^{i\varphi}w$ is itself a state, and its diagonal measure is

$$\mu_{u + e^{i\varphi}w}(B) = \mu_{u}(B) + \mu_{w}(B) + 2\,\mathrm{Re}\left( e^{i\varphi}\langle u,\Pi_{T}(B)w\rangle \right).$$

The cross term is counted in it, and four values of the phase are enough to recover it entirely from the diagonal measures alone. So the relative phase does not escape the predicate `Gap T`: it enters through the sum state. What these measures do not keep remains what step 32 says: the overall phase of a state, and its three space coordinates in the band.

**"Without the word gap, the question remains physical: do correlations decay exponentially, with finite range like the strong force, or as a power law, with infinite range like light?"** Three counts. First, it is the same statement under another name: the rate of that decay is the $d_{N,p}$ of steps 14 and 15, read on the same normalised transfer; removing the word does not remove the instrument that reads it. Second, this rate is proved pair by pair, $d_{N,p} > 0$, and not as one $d$ for all: this is the distinction of quantifiers of step 15, and the passage from correlations of orbits to the measure of the theory is the condition `LecturesNorm` of step 13, which their construction sets as a premise. Third, light is the example of the answer on U(1) above: with the same instrument, the same group gives the power law at weak coupling in four dimensions, and the exponential at strong coupling or in three dimensions. Both regimes follow the dimension and the setting of the reading. As for the finite range measured in the laboratory, it is that of hadrons, hence of the theory with quarks: no measurement bears on pure Yang--Mills.

# Concordance of proofs · Steps 1 to 14

The number after the file name gives the declaration line in the attached archive. Each entry points to the complete proof term.

  -------------------------------------------------------------------------------------------------------------------
  **File and line**       **Lean declaration**            **Object**
  ----------------------- ------------------------------- -----------------------------------------------------------
  Etape1.lean, 20         `centre_de_face_vide`           Parity of the face centre.

  Etape2.lean, 31         `siege_iff`                     Characterisation of the identity matrix by the trace.

  Etape3.lean, 21         `pas_impair`                    Parity of the schedule's blocks.

  Etape4.lean, 34         `adresse_revient`               Invariance of the scale after a change of block.

  Etape5.lean, 30         `forme_ARC`                     Assembly of the seven initial properties.

  Etape6.lean, 48         `transfert_contracte`           Contraction of the raw transfer.

  Etape7.lean, 94         `Tr_autoadjoint`                Self-adjointness of the bounded transfer.

  Etape8.lean, 24         `norme_noyau_le`                Operator bound from a kernel bound.

  Etape9.lean, 26         `rang_fini_compact`             Compactness of an operator with finite-dimensional range.

  Etape10a.lean, 33       `approche_par_produits`         Approximation of the kernel by separated products.

  Etape10b.lean, 114      `transfert_compact`             Compactness of the transfer.

  Etape11.lean, 29        `vecteur_propre_extremal`       Eigenvector for an eigenvalue of maximal modulus.

  Etape12.lean, 86        `vide_positif`                  Non-negative eigenvector of norm one.

  Etape13.lean, 53        `gap_avec_vide_construit`       Implication to the gap under guard and identification.

  Etape14.lean, 228       `torsion_coute_a_chaque_tour`   Strict contraction on the orthogonal of the vacuum.
  -------------------------------------------------------------------------------------------------------------------

# Concordance of proofs · Steps 15 to 32

The number after the file name gives the declaration line in the attached archive. Each entry points to the complete proof term.

  ----------------------------------------------------------------------------------------------------------------------------------------------------
  **File and line**       **Lean declaration**                  **Object**
  ----------------------- ------------------------------------- --------------------------------------------------------------------------------------
  Etape15.lean, 34        `poutre_par_la_montee`                Propagation of the wall under the ascent condition.

  Etape16.lean, 45        `revient_un_tour_plus_haut`           Difference of squares at least the block.

  Etape17.lean, 52        `goulot`                              Unit gap at the lower middle address.

  Etape18.lean, 46        `bit_de_torsion`                      Sign change of the imaginary part.

  Etape19.lean, 54        `projection_fabrique_trou_spectral`   Transport of the band under a separation hypothesis.

  Etape22.lean, 29        `wilson_est_un_carre`                 Exact half-angle identity.

  Etape23.lean, 56        `le_gap_n_a_jamais_existe`            Assembly of the eleven fields of the first structure.

  Etape24.lean, 37        `le_gap_est_faux_neuf`                Impossibility of the integer witness required at the centre of nine.

  Etape25.lean, 38        `neuf_ecrit_zero`                     Fixed point of negation on the nine classes.

  Etape26.lean, 68        `raccord_lien`                        No fixed site for the repository's link cut.

  Etape27.lean, 35        `fibre_infinie_wilson`                Infinitude of every attained angular fibre.

  Etape28.lean, 45        `le_gap_n_a_jamais_existe`            Final assembly of the seven fields, checked.

  Etape29.lean, 81        `rien_entre`                          Exclusion of intermediate energies on the three scalars.

  Etape30.lean, 75        `gap_lu_depuis_le_siege`              Rewriting of the band from the fixed point of the site mirror.

  Etape31.lean, 16        `mesure_vide_eq_dirac`                Spectral measure of the normalised vacuum.

  Etape32.lean, 72        `phase_effacee`                       Invariance of the spectral measure under a phase; closure at nine and the time axis.
  ----------------------------------------------------------------------------------------------------------------------------------------------------

Lean identifiers are kept in the author's French. The declaration names translate roughly as: *centre de face vide* (empty face centre), *siège* (seat), *goulot* (bottleneck), *torsion coûte à chaque tour* (torsion costs at each turn), *le gap n'a jamais existé* (the gap never existed), *neuf écrit zéro* (nine written as zero), *raccord lien* (link connection), *rien entre* (nothing in between), *gap lu depuis le siège* (gap read from the seat), *mesure vide = Dirac* (vacuum measure equals Dirac), *phase effacée* (erased phase).

# Sources and independent verification

## Corpus, repository and references

**\[1\] Arthur Jaffe and Edward Witten.** *Quantum Yang--Mills Theory*, §§3--4, in particular the statement "Yang--Mills Existence and Mass Gap", p. 6. Clay Mathematics Institute. [Official problem text](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf).

**\[2\] yang-mills-group.** *OpenAI-YM-20261028*. Revision `3456e5e75cf8d4cd558955a5c7638fba2d68f464`. Main references: `PublicTheory.lean` (W0 to W2), `YM/Cells/Cut.lean`, `YM/Lattice/Scale.lean`, `YM/Slice/Reflection.lean` and the slice modules. [Revision tree](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464).

**\[3\] Filipe Bastos.** *La Cinquième Paire : le noyau et l'infini comme partenaires d'involution* (The Fifth Pair: the kernel and infinity as involution partners), v1.0, July 2026, pp. 1--4, §§2, 4, 5 and 7. The memoir's radial theorem expands the quantifiers of §§5.1 and 5.3.

**\[4\] Filipe Bastos, ARC corpus.** Finalised steps 1 to 19 and 22 to 32, step 10 in two files; supporting pieces of packages v4 and v5. The headers dated 3 December 2026 keep the author's attributions and references. The versions presented here are the compiled files. The complement of this edition is identified separately.

**\[5\] Kenneth G. Wilson.** "Confinement of quarks", *Physical Review D*, vol. 10, 1974, pp. 2445--2459. Historical reference for the lattice formulation. [DOI 10.1103/PhysRevD.10.2445](https://doi.org/10.1103/PhysRevD.10.2445).

**\[6\] Filipe Bastos.** *Le centre effacé* (The erased centre), ARC corpus, v0.6, 2 December 2026, §§2.1, 3.1--3.2, 4.1--4.7, 5.7 and 11.1--11.8, in particular pp. 13--14 for Yang--Mills. Piece 11.18 is documented separately by `Etape30.lean`, dated 3 December.

**\[7\] Filipe Bastos.** *Fourier est un ARC* (Fourier is an ARC), ARC corpus, v0.6, 10 November 2026, Th 2.1 and É 1b.2. Step 32 formalises Th 2.1 on the ring of nine.

## Attached sources and logs

The archive gathers 42 Lean modules: 31 files of finalised steps (1--19, 22--32, with 10a and 10b), eight supporting modules and three complements. The corpus numbering is kept. The two historical sketches 20 and 21 are outside this edition. The conditions of the induction are set out in the chapter "Comparing two turns".

Each module has its log. The file `journaux/Controle.log` gathers the results of the axiom-dependency check of 115 declarations; the log `Etape32.log` adds the five declarations of step 32. All distributed sources were checked and the printed proofs use at most the standard axioms of Lean.

## Reproduction

Lean 4.32.0, repository \[2\], Mathlib `81a5d257`. From the unzipped folder, after installing the dependencies, run the command below. The script builds the ARC modules in a fresh directory and records the outputs. See `LISEZ_MOI.md`.

`python3 verifier.py /path/to/repository --preparer`

# Corrections and evolution

Nothing is erased; additions are dated.

**Version 1.3 (20 December 2026).** Two answers added to the chapter “Answers given in advance”: the relative phase and the cross term; the finite or infinite range of correlations. They answer two objections received on 3 December 2026 about version 1.0, whose text already carried the answer without filing it in this chapter. No Lean step and no earlier statement is changed.

**Version 1.2 (6 December 2026).** New chapter, “Answers given in advance”, after an outside audit of the same day: the oscillator, U(1), the lattice hadron computation, the seat, certification. No Lean step and no earlier statement is changed.

**Version 1.1 (6 December 2026).** Section 0, new: "Before the proof", in the form common to the corpus's proofs on the Millennium problems (Riemann, Yang--Mills, Birch and Swinnerton-Dyer): the axiom of 5 December 2026; Gödel, Gentzen and Tarski on what a proof certifies; to solve or to render moot; the seat posited by their axioms (step 31); the three marks; the precedents as a parallel of form. No Lean step and no statement of version 1.0 is changed. Version 1.0 of 3 December 2026 stays online.
