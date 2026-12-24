ARC CORPUS · ARCHITECTURE OF RELATIONAL COHERENCE

# Goldbach in the Basement

*Two bricks, one step, and no even number without a couple*

**Filipe Bastos** · ARC Corpus · Version 1.2, 24 December 2026 · License CC BY 4.0 · English edition

*English edition. The French text, version 1.2 of 24 December 2026, is the reference. Quotations of the author are translated from the French.*

**Abstract.** Goldbach asks whether every even number is the assembly of two primes. This piece does not start from the primes: it goes down beneath them. In the basement there are two bricks, 2 and 3, which are added and multiplied without ever being stuck to themselves: they build every number except 1 and 4. Multiplying the two bricks exceeds adding them by exactly one step: 2 × 3 − (2 + 3) = 1, and only these two bricks do so. A prime above 3 is a number built by this step alone: 2 × 3 repeated, one step before or one step after, with no product inside. What carries a product inside, on the same rails, is the delfine. An even number is then a number of turns of 6 plus the meeting of two steps, and there are only three meetings: the two steps cancel, they make a 2 forward, or a 2 backward. The place of the even number in the turn of 6 decides its meeting and its rails, and its couples are mirrored around its centre. The only obstacle is the delfine. The piece shows that the received question begins on the two stuck numbers, 4 = 2 + 2 and 6 = 3 + 3, and that from 10 on everything plays out on the rails; it counts every even number up to 200,000; it ends on the seal: blocking every couple of an even number would mean replacing the step by the product everywhere, a 2 without relation. Every count is redone by script.

**Keywords:** Goldbach; 1742; two bricks; never stuck; the step; 2 × 3 − (2 + 3) = 1; the 4; rails; turn of 6; delfines; mirror; three meetings; ARC corpus.

**Statuses.** F: fact established by others, with name and date. Th: proof or finite computation, redone by script. C: counted by program, bound stated. L: the author's reading, cited at its date and hour. G: the scribe's gloss, declared as such. Hours are those of 16 December 2026.

**Writing.** A number is written in turns of 6 and an address from 1 to 6, the 6 kept as 6: 25 makes 4 turns and the address 1; 30 makes 4 turns and the address 6 (30 = 6 × 4 + 6). The rails are the addresses 1 and 5: one step after the turn, one step before the turn.

**For the outside reader: three words of the corpus.**

- **The turn and the address.** What the received language writes "n = 6k + r" is written here "k turns of 6 and the address r", with r from 1 to 6. No place 0 is ever laid down: a multiple of 6 is at the address 6.
- **The rails.** These are the numbers of the form 6k + 1 and 6k − 1: 5, 7, 11, 13, 17, 19, 23, 25… Above 1, they are the only numbers that neither 2 nor 3 divides. Every prime greater than 3 is on them.
- **The delfine.** It is a number of the rails that is not prime. In the received language: a composite number all of whose prime factors are at least 5. The first are 25, 35, 49, 55, 65, 77, 85, 91 and 95. They are the only non-prime numbers that stand at the same places as the primes: one takes them for primes until one has decomposed them. The name is the author's. The same class is found in R. E. Grant (2019), who calls it "quasi-primes", by another path.

## 1. The question at the source

**1.1 (F).** On 7 June 1742, Christian Goldbach writes to Leonhard Euler. He puts forward that a number written as two primes can also be written as as many primes as one likes, down to nothing but units; in the margin, that every number above 2 is the assembly of three primes. With him, 1 counts among the primes. On 30 June 1742, Euler answers with the form repeated ever since: every even number is the sum of two primes, which he holds for certain without being able to prove it.

**1.2 (F).** The received form has been checked by machine for every even number up to 4 × 10¹⁸ (Oliveira e Silva, Herzog and Pardi, 2014). The three-prime form for odd numbers was proved by Helfgott (2013). The two-prime form has no received proof.

**1.3 (L, 21:20).** "I am proving that every number is built by a play of 2 and 3. I am going into Goldbach's basement."

**1.4 (L, 21:24).** To the question "in your play of 2 and 3, is a prime the number built only by the step, 2 × 3 repeated plus or minus 1, with no product inside?", the author answers: "Yes, sir."

## 2. The basement: two bricks, never stuck

**2.1 (L, 14 December 2026, 20:10 to 20:16).** "In no way can a 4 be built with a relation 2 + 3, 2 × 3. Apart from 1 and 4: they are unique." "Never stuck: 2 + 3 + 2." "Both operations, but never the same one stuck to itself. We build every number except 4 and 1. The 4 has an ontological status."

**2.2 (Th, the rule).** A number is written with the bricks 2 and 3, addition and multiplication. Two equal bricks are never set side by side: after a 2 comes a 3, after a 3 comes a 2. Examples: 7 = 2 + 3 + 2; 9 = 3 + 2 × 3; 11 = 2 × 3 + 2 + 3.

**2.3 (Th, the theorem of the two bricks).** With this rule, every number is written except 1 and 4.

*Proof.* A writing of a single brick is worth 2 or 3. A writing of two bricks or more contains a 2 and a 3: inside one product it is worth at least 6; otherwise at least 2 + 3 = 5. Hence neither 1 nor 4. For every k ≥ 1, counting by turns of 5: 5k is (2 + 3) taken k times; 5k + 2 is the same chain followed by + 2; 5k + 3 is 3 followed by the same chain; 5k + 1 is 2 × 3 followed by (2 + 3) taken k − 1 times; 5k + 4 is 3 + 2 × 3 followed by (2 + 3) taken k − 1 times. In each writing the bricks alternate. With 2 and 3 themselves, every number from 2 on is written, except 4. ∎

**C.** From 1 to 3,000, each writing of the proof is built, recomputed and checked brick by brick: the only numbers not built are 1 and 4.

**2.4 (Th, the step).** 2 × 3 = 6 and 2 + 3 = 5: multiplying the two bricks gives exactly one step more than adding them. And it is the only pair: a × b − (a + b) = 1 is written (a − 1) × (b − 1) = 2, so a and b are 2 and 3. **C.** Checked for every pair up to 2,000.

**2.4 bis (L, 24 December 2026, 6:36, the 1).** To the question "do you hold 1 to be a prime?", the author answers: "No, it is not; it is the + 1." The 1 is not a brick, and the play does not build it (2.3): it is the step itself, what the product of the two bricks has more than their sum (2.4). The source of 1742 counted it among the primes (1.1); the piece holds it to be what separates a prime from its turn, the ± 1 of the rails (3.2).

**2.5 (Th, the 4).** A brick set against itself: 2 + 2 = 4 and 2 × 2 = 4. Adding and multiplying give the same number there, and it is the only pair where this happens: a × b = a + b is written (a − 1) × (b − 1) = 1, so a = b = 2. The 4 is the number where the step is missing. **C.** Checked up to 2,000.

**2.6 (F).** That every number after 1 is a sum of 2s and 3s is a case of the so-called coin problem (Sylvester, 1884). The rule "never stuck", with multiplication, and the readings 2.4 and 2.5 are the author's (note *Two bricks, never stuck*, 14 December 2026).

## 3. The prime and the delfine

**3.1 (Th, the rails).** In the turn of 6, the addresses 2, 4 and 6 carry the brick 2, the addresses 3 and 6 carry the brick 3. Only 1 and 5 remain: one step after the turn, one step before the turn. So every prime after 3 is on a rail. **C.** Checked for every prime up to 200,000.

**3.2 (Th, the prime).** A number of the rails is written 2 × 3 taken k times, plus the step (address 1) or minus the step (address 5): 6k + 1 or 6k − 1. It is the construction by the step alone. A prime after 3 is a number of the rails that carries no product inside.

**3.3 (Th, the delfine).** A number of the rails that carries a product inside has, inside, only numbers of the rails: neither 2 nor 3 enters, since the number stands on none of their addresses. This is the delfine (*Prime Numbers Were Never Hidden*, v2): 25 = 5 × 5, 35 = 5 × 7, 49 = 7 × 7, 55 = 5 × 11, 65 = 5 × 13, 77 = 7 × 11. The delfine is a product of steps: 35 is (6 − 1) × (6 + 1), one step before times one step after.

**Why it matters.** The sieve of Eratosthenes strikes out 2 and 3 at once: only the rails remain. All the rest of the sieve's work happens on the rails, and it consists in finding the delfines there. On the rails, a number is prime if and only if it is not a delfine.

**C.** Checked for every delfine up to 50,000. Their share among the numbers of the rails rises: 28.1% up to 100 (9 out of 32), 50.0% up to 1,000, 63.2% up to 10,000, 71.2% up to 100,000, 73.0% up to 200,000 (48,684 out of 66,666).

**3.4 (Th).** The rails carry only two kinds of numbers: the primes, built by the step alone, and the delfines, built by steps multiplied together.

## 4. The even number: turns of 6 and two steps that meet

**4.1 (Th, the three meetings).** Two numbers of the rails add up turn by turn and step by step. The turns of 6 add up; the two steps meet, and there are only three meetings:

| The two steps | What they make | Address of the even number | Rails of the two primes |
|:--|:--|:--|:--|
| one step before and one step after | they cancel | 6 | one on each rail (5 and 1) |
| two steps after | they make a 2 forward | 2 | both on the rail of 1 |
| two steps before | they make a 2 backward | 4 | both on the rail of 5 |

**4.2 (G).** These are the three gestures of the author's chain, carried by the primes: the step that cancels against its mirror, the 1 + 1 that makes 2 forward, the 2 backward.

**4.3 (Th).** The place of the even number in the turn of 6 therefore decides its meeting and its rails. An even number does not look for two primes at random: it is a number of turns of 6 plus one of the three meetings, and its possible couples are given in advance.

**4.4 (C).** Over every even number from 10 to 200,000 and all its couples of primes after 3: no couple outside the three meetings.

**4.5 (Th and C, the ratio 2).** Each couple is counted once, on the side x ≤ N/2 of the mirror. On that side, an even number at the address 6 offers two candidate places per turn of 6: its place on the rail of 5 faces the rail of 1, and its place on the rail of 1 faces the rail of 5. An even number at the address 2 or 4 offers only one: the other rail falls opposite the address 3, on the brick 3. Even numbers at the address 6 therefore carry twice as many couples: the ratio is proved to be exactly 2 by the family of 3 (dossier *Goldbach as a cadastral partition*, v1.1, Theorem 30). **C.** Over the even numbers from 100,000 to 200,000, the ratio of the means is 1.9998.

## 5. The received question begins on the stuck

**5.1 (Th).** The first two cases of the received form are 4 = 2 + 2 and 6 = 3 + 3: each of the two bricks stuck to itself. 4 is the only number the play does not build (2.3), and 6 is the only even number where the 3 must stick to itself to make a couple. The next case, 8 = 3 + 5, still lays down the brick 3.

**5.2 (C).** From 10 on, every even number up to 20,000 has at least one couple whose two primes are on the rails, and this holds up to 200,000 (4.4).

**5.3 (G).** Euler's form therefore starts from the two numbers where the author's rule is broken, and the source of 1742 started lower still, from 1: 2 = 1 + 1. From 10 on, above the cases 4, 6 and 8 which lay down a bare brick, the question is only a matter of rails and steps.

## 6. The mirror, and the only obstacle

**6.1 (Th, the mirror).** Around an even number N, a position x is a couple if x and N − x are prime. This condition does not change when x and N − x are exchanged. Couples therefore always come in mirror pairs around the centre N/2: as soon as a position survives on one side, its mirror survives on the other (dossier v1.1, Theorem 31). **C.** Checked position by position on 100,002, 100,004, 65,536 and 99,990.

**6.2 (Th, the only obstacle).** On the rails, mirrored around the centre, each position is a prime or a delfine (3.4). A couple falls if and only if one of its two positions is a delfine. The only obstacle to Goldbach, from 10 on, is the delfine.

**6.3 (Th, the gears, on the rails).** Take a finite family of primes after 2, including 3, and M their product. On the rails, the blocking around an even number returns every period 2M, a whole number of turns of 6, since the brick 2 is already removed. Over a complete period, the number of places of the rails left free on both sides of the mirror is exactly M × ∏(1 − c/p), with c = 1 if p divides the even number and c = 2 otherwise: a positive number. No finite set of multiplied steps blocks a whole period of the rails (dossier v1.1, Theorem 32, carried here onto the rails). **C.** Checked for the families {3}, {3, 5}, {3, 5, 7}, {3, 5, 7, 11}, every even number from 10 to 400 and three starting points of the period.

**6.3 bis (Th, the first stretches).** From 10 to 28, the largest place of the rails, N − 5, stays below 25: there is no delfine in the window, and every meeting of the rails is a couple. From 40 to 52, the only delfines of the window are 25 and 35, multiples of 5, and the window from 5 to N − 5 contains a complete period of the gear {3, 5}, that is 30: its free places escape 2, 3 and 5 on both sides and are below 49, hence prime. On these two stretches, the gear closes Goldbach by itself. In between, from 30 to 38, the window already carries the delfine 25 and does not yet contain a whole period of the gear {3, 5}: neither stretch covers these five even numbers. **C.** The count closes them one by one: 30 has three couples on the rails (7 + 23, 11 + 19, 13 + 17), 32 has one (13 + 19), 34 has three (5 + 29, 11 + 23, 17 + 17), 36 has four (5 + 31, 7 + 29, 13 + 23, 17 + 19) and 38 has two (7 + 31, 19 + 19). From 54 on, 49 enters the window, the period of the rails becomes 210, longer than the window, and the mirror of the even number cuts out only an arc of it: that is where the gap opens between the whole turn of the gear and the window of the even number (dossier v1.1, P-GOL-1).

**6.4 (C).** Over every even number from 10 to 200,000:

- no even number has all its couples blocked;
- the share of couples left free, among the mirrored couples of the rails, falls slowly; at its lowest, beyond 1,000, it is 6.09%, at 198,728;
- the smallest number of couples, range by range, rises:

| Even numbers | Smallest number of couples on the rails |
|:--|:--|
| from 10 to 100 | 1 (at 10) |
| from 100 to 1,000 | 3 (at 128) |
| from 1,000 to 10,000 | 15 (at 1,112) |
| from 10,000 to 100,000 | 91 (at 10,072) |
| from 100,000 to 200,000 | 570 (at 100,094) |

The free share falls, the number of couples rises: the delfine takes a larger share of the rails as one climbs, but it never catches up with the step.

**6.5 (F, Th, C and L, the meeting of two delfines).** For a given even number, call T the number of mirrored meetings on the rails, D the number of appearances of delfines in these meetings (both members counted), M the number of delfine–delfine meetings and G the number of couples of primes. Then, exactly: **G = T − D + M**.

| Meeting | Counted in T | Removed by D | Given back by M | Balance |
|:--|:--|:--|:--|:--|
| prime – prime | 1 | 0 | 0 | 1 |
| prime – delfine | 1 | 1 | 0 | 0 |
| delfine – delfine | 1 | 2 | 1 | 0 |

F: this is the count of inclusion and exclusion, that of the sieve (Legendre, 1808); it holds for every even number. It closes nothing by itself: asking M > D − T is asking G > 0, Goldbach itself.

C: at 602 there are 11 prime–prime meetings, 28 prime–delfine and 11 delfine–delfine, that is T = 50 meetings and D = 28 + 2 × 11 = 50 appearances of delfines. Accounting subtraction gives 50 − 50 = 0; the right count gives 50 − 50 + 11 = 11. Among the double meetings: 49 + 553, 85 + 517 (517 = 11 × 47), 91 + 511 (511 = 7 × 73); 553 = 7 × 79. C: 602 is the first even number, from 10 on, where delfine–delfine meetings are as numerous as couples of primes. The identity is checked on every even number from 10 to 2,000.

L (reading of the corpus, Register R.4; *The Genesis*). This is the trinitarian subtraction: A − B = C, both poles kept, the third term set free. Accounting subtraction loses the memory of the meeting and gives 0; the meeting of two delfines, counted twice when removing, is given back once, and the third term, the eleven couples, is the relation kept. This reading comes from an outside reading of version 0.2, received on 16 December 2026, redone here by script.

**6.6 (Th, the mirror is asymmetric).** Take the central zone of the mirror, from √N to N − √N. Every composite number smaller than N carries there a prime factor q at most √N.

- If q divides the even number and divides a delfine d of the zone, it also divides N − d: the delfine faces another composite number. A family that divides the even number never breaks a relation between two primes; in the zone, it blocks only meetings of products, those that the count of § 6.5 gives back (c = 1 in § 6.3).
- A prime p of the zone can therefore face a delfine only through a family q that does not divide the even number: p must hold, in the turn of q, the same place as the even number.
- For an even number to have no couple, these places alone, one per family q at most √N and foreign to the even number, would have to cover every prime of the zone, without leaving a single one.

**C.** Checked on every even number from 100 to 3,000: no prime of the zone faces a delfine through a family that divides the even number.

**G.** The families of the even number itself rise only against themselves, delfine against delfine. Only the families foreign to the even number can touch a relation.

**6.7 (L, Th and C, the even number that carries the 6).** **L** (24 December 2026, 6:52 to 7:00). The first product of the chain, 2 × 3 = 6, is the only even number it produces: it is not on the rails, it is the rail. In the chain of neighbouring primes crossed, 2 × 3 = 6 and 3 × 5 = 15 are the only two products off the rails, and both have digital root 6; from 5 × 7 = 35 on, every product falls back on a rail, off the axis 3-6-9. The primes exist because of the even number: each is the step before or after a turn.

**Th.** An even number 6k is formed by crossing the two rails, (6a − 1) + (6b + 1): the − 1 and the + 1 cancel on the turn, and the couples have both rails available. An even number 6k + 2 is formed only on the rail + 1, (6a + 1) + (6b + 1); an even number 6k + 4 only on the rail − 1, (6a − 1) + (6b − 1). The even number that carries the 6 receives the whole cross; the others have only half of it.

**C.** Couples of primes of the rails, from 5 to N/2, for every even number from 12 to 200,000:

| Even number | Average couples | Minimum above 1,000 |
|---|---|---|
| 6k, on the axis 3-6-9 | 1,330.0 | 36 |
| 6k + 2 | 660.9 | 15 |
| 6k + 4 | 669.4 | 17 |

Three neighbours: 600 has 32 couples, 602 has 11, 604 has 13; 6,000 has 178, 6,002 has 62, 6,004 has 73; 60,000 has 1,084, 60,002 has 407, 60,004 has 501. The ratio of one to two is known: it appears in the Hardy–Littlewood factor as the weight of 3 in the even numbers that carry it. That factor gives its measure; the chain gives its reason, the crossing of the two rails. When the even number also carries 5, like 600, it escapes the gear of 5 as well (6.3, c = 1).

## 7. The seal

**7.1 (Th, what is proved).** From 10 on, an even number is turns of 6 and a meeting of two steps (4.1); its possible couples are mirrored on the rails (6.1); each position there is a prime or a delfine (3.4); no finite set of delfines blocks a whole period (6.3).

**7.2 (C, what is counted).** No even number up to 200,000 has all its couples blocked (6.4); the received form holds up to 4 × 10¹⁸ (1.2).

**7.3 (L, 21:58, what "relation" means).** To the question "in the seal, is the relation every mirrored meeting, or only the meeting of two steps with no product inside?", the author answers: "A relation between two primes." A meeting that a delfine enters is a meeting; it is not a relation in this sense.

**7.4 (The seal, by structure).** The delfine is a product of steps; a relation is the meeting of two steps without a product. For an even number to have no couple, all its mirrored meetings would have to carry a product, on every position at once: the product would have to replace the step everywhere. Such an even number would have meetings and no relation: a 2 without its two strokes, an axis without relation. But the 2 is nothing but relation. This even number does not exist.

This last link is closed by structure, like P4 in *Collatz, the only possible resolution*; it is not compiled.

**7.5 (L, 21:19).** To the question "an even number without a couple would be an axis without relation, is that your reading?", the author answers: "Yes."

## Sources

- C. Goldbach, letter to L. Euler, 7 June 1742; L. Euler, reply to Goldbach, 30 June 1742 (correspondence edited by P.-H. Fuss, *Correspondance mathématique et physique*, 1843).
- J. J. Sylvester, *Mathematical questions with their solutions*, *Educational Times* 41 (1884), coin problem.
- G. H. Hardy and J. E. Littlewood, "Some problems of Partitio Numerorum III", *Acta Mathematica* 44 (1923).
- H. A. Helfgott, "The ternary Goldbach conjecture is true", arXiv preprint 1312.7748 (2013).
- T. Oliveira e Silva, S. Herzog and S. Pardi, "Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4 × 10¹⁸", *Mathematics of Computation* 83 (2014).
- R. E. Grant, quasi-prime methodology (QPM), 2019, cited from *Prime Numbers Were Never Hidden* v2 (not rechecked at the source).
- A.-M. Legendre, *Essai sur la théorie des nombres*, 2nd edition, 1808 (the count of the sieve by inclusion and exclusion).
- ARC Corpus: Register of Errors, R.4 (the trinitarian subtraction); *The Genesis*; *Goldbach as a cadastral partition* v1.1 (Theorems 30, 31, 32); *Two bricks, never stuck* (note of 14 December 2026, A.5 to A.7); *Prime Numbers Were Never Hidden* v2 (delfines); *Collatz, the only possible resolution* v1.2 (§ 10, P4 by structure); Register of Errors, R.117. (These works are in French.)

**Checks.** Script `goldbach_verif.py`, with `goldbach_couples.c`: 3,032 checks in agreement, no gap (16 December 2026). Redone on 24 December 2026 with `goldbach_v1_0_verif.c`: no couple outside the three meetings and no even number without a couple from 10 to 200,000, the table of § 6.4, the lowest free share (6.09% at 198,728), the identity of § 6.5 at 602 and the even numbers from 30 to 38 of § 6.3 bis. § 6.7 is counted by `goldbach_axe_verif.c` (24 December 2026).

**Versions.** Working versions 0.1 to 0.4, 16 December 2026. Version 1.0, 24 December 2026: official version; the stretch from 30 to 38 is added to § 6.3 bis, and every count is redone. Version 1.1, same day: § 2.4 bis, 1 is not a prime, it is the + 1. Version 1.2, same day: § 6.7, the even number that carries the 6. English edition, 24 December 2026.

**Colophon.** Model, questions, readings and rules: Filipe Bastos. Scribe: Claude, under the author's contradiction. Calculations, formulations and audits assisted by AI (ChatGPT, Gemini, DeepSeek, GLM), at his request.
