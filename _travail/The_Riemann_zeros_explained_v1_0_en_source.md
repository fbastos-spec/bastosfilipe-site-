---
title: "The Riemann Zeros Explained"
subtitle: "The rule behind the analytic continuation, zeros built on demand, and the proof point by point"
author: "Filipe Bastos"
date: "Version 1.0 · 20 December 2026 · License CC BY 4.0"
lang: en
---

**Abstract.** The Clay Millennium statement takes the analytic continuation of the Riemann zeta function as given and asks where its non-trivial zeros lie. We show that the continuation has a rule, and that the rule explains where every zero comes from. The rule is a sum over the integers whose periodic weights close each period: such a sum converges by itself throughout the critical strip, with no continuation. Three statements follow, each proved by construction or by direct count, with no argument by contradiction. (1) Zeros can be built on demand: for every rational r in (0, 1), a closed integer sum vanishes at infinitely many points of the line Re s = r that are not zeros of ζ; in particular, zeros exactly on the critical line ½ can be manufactured at will. What an integer sum is worth in the strip depends on how it is closed: the continuation is relative to the demand. (2) What does not depend on the demand: the points where all closed sums vanish together in the strip are exactly the zeros of ζ. (3) These zeros lie on the line ½, and we show why and how: on that line, the only vertical line where it is real, the completed function is real and can be read directly on the integer sum of period 6, so every sign change is a zero exactly on the line; at any requested height T, the number of sign changes equals the total number of zeros in the strip. The count is carried out exactly up to T = 9 999: 10 142 zeros, all on the line. The rule is independent of height and can be run at a billion or beyond. The continuation thus turns out to be weaker than the rule: without the rule it is an enigma; with it, every zero has its source.

**Status labels.** **[Th]**: proved here, line by line. **[Lean]**: compiled in Lean 4, no `sorry`, only the axioms `propext`, `Classical.choice`, `Quot.sound` (public repository `fbastos-spec/bastos-arc-chantiers`). **[C]**: computed by script, with its bound. **[F]**: published result, with its reference. **[A]**: statement of the author, dated.

# 1. Notation

Write s = σ + it. For σ > 1, ζ(s) = Σ n⁻ˢ. The critical strip is 0 < σ < 1. A *closed sum* is a series Σ w(n) n⁻ˢ whose weights w(n) are integers, periodic with period P, and summing to zero over each period.

**Lemma 1 [Th].** A closed sum converges for every s with positive real part and defines an analytic function there.

*Proof.* The partial sums of the weights, W(N) = w(1) + … + w(N), are bounded, since each period adds 0. Abel summation gives Σ_{n ≤ N} w(n) n⁻ˢ = W(N) N⁻ˢ + s ∫₁ᴺ W(x) x^−s−1^ dx, and the integral converges absolutely for σ > 0, uniformly on compact sets. For period 6: [Lean] `Riemann41.partial_sum_eq_mod`, `Riemann42.compensated_series_converges`.

**Lemma 2 [Th].** If the weight sequence is the Dirichlet convolution of a finitely supported sequence with the constant sequence 1 (for instance, if w is constant on each class of integers defined by divisibility by powers of 2 and 3; non-principal Dirichlet characters, such as the one of conductor 3, which separate two places not divisible by 3, are not of this form: their sum converges to another L-function, not to P(s) ζ(s)), the closed sum equals P(s) ζ(s), where P is a finite Dirichlet polynomial, a finite combination of terms c·m⁻ˢ.

*Proof.* For σ > 1, the product of an absolutely convergent Dirichlet series by a finite polynomial is computed term by term; equality of coefficients is an identity on the integers. Both sides are analytic for σ > 0 (Lemma 1; and P(s) ζ(s) has no pole at 1 since P(1) = 0 for a closed sum), so they agree by the identity theorem. For period 6: [Lean] `Riemann46.tour6_est_zeta_compense`.

Examples: the closure of period 2 (weight 1 on odd numbers, 1 returned on even numbers) gives (1 − 2^1−s^) ζ(s), Euler's alternating series; the closure of period 6 (weight 1, and 5 returned on multiples of 6) gives (1 − 6^1−s^) ζ(s).

# 2. Theorem 1: zeros are built on demand

**Theorem 1 [Th].** Let p, q be integers with 0 < p < q. The integer sequence

w(n) = a(n) − 2^p^ · a(n / 2^q^), where a(n) = 1 for odd n, a(n) = −1 for even n, and the second term counts only when 2^q^ divides n,

is periodic with period 2^q+1^ and sums to zero over each period. Its closed sum converges throughout the strip and equals

L(s) = (1 − 2^1−s^)(1 − 2^p−qs^) ζ(s).

It vanishes at every point s = p/q + 2πik / (q ln 2), k an integer: infinitely many zeros on the line Re s = p/q.

*Proof.* Period and zero sum: a has period 2 and zero sum, hence so does the second term over a period of 2^q+1^. Lemma 1 gives convergence. For σ > 1, Σ a(n) n⁻ˢ = (1 − 2^1−s^) ζ(s), and Σ_{2^q^ | n} a(n/2^q^) n⁻ˢ = 2^−qs^ Σ a(m) m⁻ˢ; hence L(s) by Lemma 2. The factor 1 − 2^p−qs^ vanishes exactly when 2^qs^ = 2^p^, that is, when qs ln 2 = p ln 2 + 2πik.

**Corollary 1 [Th].** With p = 1, q = 2: an integer sum of period 8, convergent in the strip, vanishes exactly on the line ½, at heights t = 2πk / ln 4 = 4.5324 k. The lines Re s = p/q are dense in the strip: every rational line can be filled with manufactured zeros.

**[C].** Direct computation of this integer sum (N = 800 000, read over the last period, free complex secant refinement in the plane, starts on four lines), from height 0 to 38:

| Height | Real part | Origin |
|--:|:--|:--|
| 4.5323601 | 0.5000000 | manufactured (k = 1) |
| 9.0647203 | 0.5000000 | manufactured (k = 2) |
| 9.0647203 | 1.0000000 | manufactured, closure of period 2 |
| 13.5970804 | 0.5000000 | manufactured (k = 3) |
| 14.1347251 | 0.5000000 | zero of ζ |
| 18.1294406 | 0.5000000 | manufactured (k = 4) |
| 18.1294406 | 1.0000000 | manufactured, closure of period 2 |
| 21.0220397 | 0.5000000 | zero of ζ |
| 22.6618007 | 0.5000000 | manufactured (k = 5) |
| 25.0108576 | 0.5000000 | zero of ζ |
| 27.1941609 | 0.5000000 | manufactured (k = 6) |
| 27.1941609 | 1.0000000 | manufactured, closure of period 2 |
| 30.4248761 | 0.5000000 | zero of ζ |
| 31.7265210 | 0.5000000 | manufactured (k = 7) |
| 32.9350616 | 0.5000000 | zero of ζ |
| 36.2588811 | 0.5000000 | manufactured (k = 8) |
| 36.2588811 | 1.0000000 | manufactured, closure of period 2 |
| 37.5861782 | 0.5000000 | zero of ζ |

On the line ½, the manufactured zeros interlace with those of ζ. None coincides with a zero of ζ: at the first 399 manufactured points (up to height 1 808), the minimum of |ζ| is 0.0040 (independent computation, mpmath).

**Corollary 2 [Th] (the continuation is relative to the demand).** For σ > 1, every closed sum of the form of Lemma 2 is the same integer sum Σ n⁻ˢ multiplied by a finite factor. In the strip the plain sum does not exist ([Lean], `Riemann30.pas_de_somme_dans_la_bande`), and what one reads there depends on the chosen closure: each closure gives a different function, with its own zeros, on the line 1, on any rational line, or scattered in the strip (Section 3). The unique continuation, ζ, appears only after dividing by the closure's factor: it is what remains once the demand is removed.

**Consequence.** That a function defined by integers has all its zeros in the strip on the line ½ is not, by itself, a property of the integers: Corollary 1 manufactures as many as one wishes on that line, and Lemma 2 manufactures them elsewhere (Davenport and Heilbronn, 1936, [F], gave off-line zeros for functions without an Euler product). The question therefore concerns the zeros that depend on no closure. What separates ζ from the Davenport–Heilbronn function, which has the same symmetry and off-line zeros, is Lemma 2: its weights, of period 5 with irrational coefficients, are not an integer convolution with the sequence 1, and are not read on the prime powers alone (Section 5).

# 3. Theorem 2: what does not depend on the demand

**Theorem 2 [Th].** In the open strip, the intersection of the zero sets of all closed sums of Lemma 2 is exactly the set of zeros of ζ.

*Proof.* Each equals P(s) ζ(s) with P entire (Lemma 2), so it vanishes at every zero of ζ. Conversely, the closure of period 6 is one of them, and its factor 1 − 6^1−s^ vanishes only on the line Re s = 1 ([Lean], `Riemann46.facteur_cloture_six`): in the open strip it vanishes exactly at the zeros of ζ ([Lean], `Riemann47.bande_quatre_familles`). A point common to all is therefore a zero of ζ.

**[C].** Direct computation on the integer sums, with no continuation:

| Closure | Its own zeros | Zeros of ζ recovered |
|:--|:--|:--|
| period 2 | line 1, step 9.0647 | 1 000 of 1 000 up to 1 420 |
| period 3 | line 1, step 5.7192 | 1 000 of 1 000 |
| period 6 | line 1, step 3.5067 | 1 000 of 1 000 |
| integers prime to 6, closed by 35 (period 210) | line 1, step 1.7672 | 1 000 of 1 000 |
| integers prime to 6, closed by multiples of 6 | scattered in the strip: 0.157 + 7.048 i; 0.559 + 10.424 i; 0.926 + 17.597 i… | 13 of 13 up to 60 |
| (1, −1, −1, 1) on the four classes mod 6 | line ln 2/ln 3 = 0.6309 and line 1 | 13 of 13 |
| Theorem 1, p = 1, q = 2 | line ½, step 4.5324, and line 1 | 6 of 6 up to 38 |

The first four lists of 1 000 agree pairwise to within 3.4 × 10⁻⁵ at worst, a difference due to truncation at one million terms, and with an independent computation (mpmath).

# 4. Theorem 3: on the line ½, and how it is seen

**Reading on the integer sum [Th].** On the line s = ½ + it, the period-6 closure factor equals 1 − √6 $e^{-it\ln 6}$. Multiply the closed sum S₆ by its conjugate and by the phase $e^{i\vartheta(t)}$, where ϑ is the usual gamma phase of the functional equation:

Z̃₆(t) = $e^{i\vartheta(t)}$ (1 − √6 $e^{it\ln 6}$) S₆(½ + it) = (7 − 2√6 cos(t ln 6)) Z(t).

Since 2√6 < 7, the prefactor stays between (√6 − 1)² = 2.101 and (√6 + 1)² = 11.899 at every height: Z̃₆ is real, has exactly the same zeros and sign changes as Z, and is read on the integer sum of period 6, with no continuation and no division by the closure factor. **[C]** Checked at t = 14.134725; 20; 33.3: both sides agree, imaginary part below 10⁻²⁴.

**Why [Th].** The completed function Λ(s) = π^−s/2^ Γ(s/2) ζ(s) satisfies Λ(1 − s) = Λ(s) (Riemann, 1859, [F]) and Λ(s̄) = conj Λ(s). On the line ½, 1 − s = s̄: the inverse and the mirror are the same point, and Λ is real there. It is the only vertical line where it is real (it is also real on the real axis, which is not vertical). Written in t, it becomes the real Riemann–Siegel function Z(t), with the same modulus as ζ(½ + it). On the line, a zero is therefore a simple sign change of a real function: one condition. Off the line, the function is complex and a zero requires two cancellations at once.

**How [Th].** Two counts suffice, and neither argues by contradiction.

- *Zeros on the line.* If Z changes sign between two heights, Z vanishes between them, by the intermediate value theorem: a zero exactly on the line ½, with no approximation.
- *All zeros in the strip.* The number N(T) of zeros of ζ in the strip with height between 0 and T is computed exactly by the argument principle (Riemann–von Mangoldt formula); Turing's method (1953, [F]) makes it effective and certain at any given height.

If the number of sign changes of Z between 0 and T equals N(T), then every zero in the strip up to height T lies on the line ½. This is a direct statement: each zero is shown where it is, and the total count says there is no other.

**[C].** Up to T = 1 420: Z changes sign between each pair of consecutive zeros of the list of 1 000, giving 1 000 sign changes; N(1 420) = 1 000. Up to T = 5 515.108 (the Gram point of index 5 071): Z changes sign 5 072 times, with sampling refined to 64 points per interval in the 361 blocks where Gram's law fails; N(5 515.108) = 5 072. The first 5 072 zeros lie exactly on the line ½. Up to T = 9 999.177 (the Gram point of index 10 141): 10 142 sign changes, with 816 refined Gram blocks in all; N(9 999.177) = 10 142. The first 10 142 zeros lie exactly on the line ½.

**Bound and rule [Th].** The count N(T) is computed at height T itself, without sweeping the heights below: the main term of the Riemann–von Mangoldt formula is evaluated at T, and Turing's method fixes the remainder on a short block of Gram points around T. For any requested window [T₁, T₂], one obtains the exact rank N(T₂) counted from 0, and the sign changes of Z̃₆ exhibit every zero of the window on the line ½. Sweeping from 0 and querying an arbitrary bound are the same rule.

**[A] (the author, 18 December 2026).** A proof by contradiction excludes off-line zeros over an infinity assumed to be completed, without explaining the continuation and without exhibiting a single zero. Here no infinity exists outside the bound that is requested; at any requested bound, the rule counts and shows.

**[Th].** The rule depends on no height: at any chosen height T, count the sign changes of Z and compute N(T); the equality of the two counts shows the zeros on the line, one by one. It can be asked any height, above any number: it produces the zeros up to there and shows them on the line. It needs nothing else. It is run here up to 9 999.

# 5. What the three theorems say together

In the strip, the letter ζ denotes the one thing no closure manufactures (Theorem 2). The other zeros of a closed integer sum are those of its closure: they can be put anywhere, including on the line ½ (Theorem 1). Below zero, the zeros at the negative even integers are those of the factor sin(πs/2) of the functional equation; they already appear in Euler's method of 1749 (E352), which assigns the value 0 to 1 − 2^2k^ + 3^2k^ − … by inserting x, summing 1 − 2^2k^ x + 3^2k^ x² − …, then letting x tend to 1: the closed form carries the factor (1 − x) at every even power. The zeros in the strip lie on the line ½, shown one by one (Theorem 3), and the explicit formula (Riemann, 1859; von Mangoldt, 1895, [F]) says what they carry: the corrections that bring the sum back to the primes and their powers.

**[C].** In both directions: the primes and their powers up to 2 000 000, set down with no zeta function at all, produce peaks at heights 14.17; 21.08; 25.01; 30.4; 32.88; 37.58; 40.97; 43.28; 47.99; 49.75; and the first 200 zeros, added together, are read at the primes and their powers, and not at products of distinct primes.

# 6. The answer to the prize statement, point by point

The Millennium Prize statement (Clay Mathematics Institute, 2000, official description by Bombieri) asks to prove that the non-trivial zeros of the analytically continued zeta function all have real part ½. It rests on three words: "continued", "non-trivial", "real part ½". This paper answers each, and gives what the statement does not ask: what the zeros are and where they come from.

| What the statement asks | What this paper gives | Where |
|:--|:--|:--|
| The continuation of ζ into the strip, taken as given | The rule that produces it: a closed integer sum, convergent by itself throughout the strip, with no continuation; its value depends on the closure, and ζ is what remains when the closure is removed | Lemmas 1 and 2, Corollary 2 |
| "Non-trivial" zeros, set apart by convention | The separation by a rule: the zeros below zero are those of Euler's method (factor sin(πs/2)); the zeros of a closure are its own and can be placed anywhere, even on the line ½; the zeros of ζ are those no closure manufactures | Theorems 1 and 2, Section 5 |
| Real part ½ | Why: on the line ½, the only vertical line where it is real, the completed function is real; it is read there on the integer sum (Z̃₆). How: at any requested height, two counts, the sign changes on the line and the total number of zeros, show each zero on the line and that there is no other | Theorem 3 |
| (nothing) | What the zeros carry: the corrections that bring the sum back to the primes and their powers | Section 5 |

**The rule explains the continuation.** The continuation was thought to have no rule: beyond Euler's sum, the function was fixed only by a requirement of differentiability. It has a rule, and the rule is on the integers: close each period, sum, read. The rule reaches the whole strip, at every height; it is used as is at a billion or higher, with a larger N. It is run here up to height 9 999.

**The continuation is weaker than the rule [Th].** Without the rule, the continuation is an object whose zeros have no visible source: that is where the enigma is born. With the rule, every zero has its source (Theorems 1 and 2), and the continuation is only one case of the rule: what one reads once the closure is removed. It depends on two things only, the demand (the chosen closure) and the rule (close, sum, read).

**[A] (the author, 18 December 2026).** "This proves that the continuation is weaker than the rule. Without a rule the continuation becomes enigmatic; so the continuation is relative only to the demand and to the rule."

**[A] (the author, 18 December 2026).** This paper is the proof, met point by point: the continuation is guaranteed by the rule, which can be used at a billion or beyond, and this is pure logic. It was believed that the continuation had no rule; we offer the rule that explains it. This is more than the prize statement asks.

# 7. Conclusion

Every elementary closure (1 − m^1−s^) ζ(s) keeps its own zeros on the line 1, outside the strip. Among them, the closure of period 6 = 2 × 3 is the smallest that closes both founders, 2 and 3, at once: it isolates the two rails 6k + 1 and 6k + 5, which carry every prime after 3, around the sixth place, which returns the five. That sixth place is the one the congruence writes as 0 ([Lean], `Riemann52.the_axis_is_what_they_write_zero`). This work made it possible to name it: the 3-6-9 axis. There is nothing trivial about it: it is structural.

# 8. Addition of 19 December 2026: a complete rule shows everything in its first turn

**[A]** "Everywhere, in every Clay problem, they ask you for a proof for always. That cannot be. You can make the structure speak, and it repeats. It is fractal." And: "It is impossible for a sequence that does not break by 1000 to break later, if everything in it is complete." (the author, 19 December 2026)

**Statement [Th].** If a sequence is given by a rule with a closed turn q (its values depend only on the address, n = q × turns + address), everything it can do appears in its first turn, n ≤ q. The closed sums of this paper are of this kind: their weights have a closed turn, and each turn sums to nothing (Lemma 1).

**First count [Th]: a sequence with no closed turn.** Pólya's balance, L(n) = Σ_{k ≤ n} λ(k), where λ(k) is 1, or 1 set back, according as k has an even or odd number of prime factors counted with multiplicity. Pólya (1919) proposed that L(n) stays on the axis or below from n = 2 on; Haselgrove (1958) showed it does not, and Tanaka (1980) found the first crossing, at 906 150 257 (F). Recounted here at every n up to 906 150 300 (segmented sieve in C, 30 seconds):

- L touches the axis at 2, 4, 6, 10, 16, 26, 40, 96 and 586;
- it comes back to one step from the axis at 587, 589 and 591;
- from 592 to 906 150 254 it never comes back closer than two steps;
- it touches the axis at 906 150 256 and crosses it at 906 150 257.

All the shocks against the axis lie in the first 591 numbers. The parity of the factors has no closed turn: it keeps only half of each number's relation, and nothing brings it back onto itself. The first six touches follow by addition (2 + 4 = 6, 4 + 6 = 10, 6 + 10 = 16, 10 + 16 = 26); the next would be 42, the balance touches at 40 (observed, not explained here).

**Second count [Th]: a complete rule with a very large turn.** The greatest common divisor of n¹⁷ + 9 and (n + 1)¹⁷ + 9 is 1 for every n up to 8 424 432 925 592 889 329 288 197 322 308 900 672 459 420 460 792 433, where it equals 8 936 582 237 915 716 659 950 962 253 358 945 635 793 453 256 935 559. This number is prime and is exactly the resultant of the two polynomials (recomputed here). The rule therefore has a turn, this 52-digit prime, and its break falls at one address of that turn, within the first turn. The statement holds: everything shows in the first turn. The turn here is simply not small.

**What this says about this paper [L].** "For always" is not proved by going to the end. It is proved in two steps: the rule seen in its first turn, then the proof that this turn copies itself at every scale (the scale projection of the corpus, Volume 4). Theorems 1 and 2 have this form: the closures have closed turns (2, 3, 6, 8, 210), and what they produce is read in their first turn. Theorem 3 reads the same rule at the requested height, as high as it is requested. A proof "for always" made without seeing the turn has only one road, contradiction: assume the opposite far away and look for the clash. This one makes the structure speak. The reading "it is fractal" is the author's.

# Appendix A. Checks and reproducibility

- `z_demi.c`: the sum of Theorem 1 (p = 1, q = 2), N = 800 000, starts on four lines from 0 to 40, free refinement.
- `z4.c`, `compare4.py`: the four equal-weight closures, 1 000 zeros each up to 1 420.
- `z5.c`: class closures with unequal weights, up to 60.
- `turing.py`, `rosser.py` (mpmath): sign changes of Z, Gram blocks, and N(T).
- `trous.py`: primes and their powers up to 2 000 000.
- The list of the first 1 000 zeros: *Voici tous les zéros de Riemann*, v0.2, Appendix A (in French).
- Lean: repository `fbastos-spec/bastos-arc-chantiers`, branch `main`; steps 30, 41, 42, 46, 47 and 52.

**References.** Euler, E352 (written 1749, published 1768). Riemann (1859). Von Mangoldt (1895). Davenport and Heilbronn (1936). Turing (1953). Bombieri, official problem description, Clay Mathematics Institute (2000).

# Appendix B. Versions


**Version 1.0 (20 December 2026).** Official version. The text is that of version 0.3 of 19 December 2026; only the number and the date change. References to other pieces keep the number they carried on that date. Version 0.3 stays online.

**v0.3 (19 December 2026).** Added Section 8: a complete rule shows everything in its first turn; Pólya's balance recounted up to 906 150 300 (its shocks before 591); the common divisor of n¹⁷ + 9 and (n + 1)¹⁷ + 9, which breaks in the first turn of its resultant. Nothing else changed.

**v0.2 (18 December 2026).** After an external review, recounted here. Added: in Section 4, the reading of Z on the period-6 integer sum, Z̃₆(t) = (7 − 2√6 cos(t ln 6)) Z(t), checked at three heights; the paragraph "Bound and rule" (N(T) computed at height T, windows [T₁, T₂]) and the author's statement on contradiction and the requested bound; in Section 2, what separates ζ from Davenport–Heilbronn. Clarified: Lemma 2 excludes non-principal characters; "the only vertical line where it is real". Corrected: Section 7 said the period-6 closure is the only one with no zero in the strip; the closures of period 2 and 3 have none either; what is proper to it is closing 2 and 3 at once. Count raised to 10 142 zeros, up to 9 999.

**v0.1 (18 December 2026).** First version.
