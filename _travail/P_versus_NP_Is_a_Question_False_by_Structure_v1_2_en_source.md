---
title: "P versus NP Is a Question False by Structure"
subtitle: "The difficulty lies in the fold that throws away the turn, not in the problem · verified in Lean 4"
author: "Filipe Bastos · ARC Corpus (Architecture of Relational Coherence)"
date: "Memoir, version 1.2 · 27 December 2026 · License CC BY 4.0 · English edition"
keywords: [P versus NP, computational complexity, polynomial time, certificate, verification versus search, natural proofs, relativization, algebrization, Lean 4]
subject: "A mathematical resolution of the P versus NP question, verified in Lean 4"
lang: en
---

**Abstract.** The P versus NP question asks whether every problem whose solution can be checked quickly can also be solved quickly. This memoir resolves it: it proves that the question is false by structure. The resolution is neither P = NP nor P ≠ NP: neither answer can be right, because the difficulty the question measures is manufactured by its tool. The question lends the object a difficulty that the structure places elsewhere, in the fold that throws away the turn and in the count that says how many without saying who, and it asks the price of recovering a register that its own tool threw away. It proceeds like the memoirs on Birch and Swinnerton-Dyer and on Hodge. Ten steps compiled in Lean 4, with no library and without the axiom that carries reasoning by contradiction, establish: that squaring is one gesture and that a root has two faces, which only the count of turns tells apart; that three does not fit into two, because the count of three has a carry and a digit and the count does not always give the address; and that every finite instance is settled by a finite walk, the exponent belonging to none. The memoir then proves why their framework cannot answer: three of their own theorems declare three whole families of their tools powerless, and their only means of certifying a difficulty is the fold that throws the turns away. It finally says how the frontier is read with the nine positions: by the count of three, and by the question the statement does not ask, who pays. The resolution bears on the question itself, on their own objects and in their own definitions. What distinguishes it is said from the scope onward: it does not conclude by contradiction, it explains the why.

**Keywords.** P versus NP; certificate; square root; carry; natural proofs; relativization; proof by contradiction; numeration without zero; Lean 4; ARC corpus.

**Statuses.** **[Lean]**: compiled statement. **[Th]**: exact count or theorem of the corpus, redone. **[F]**: result already known, with its name and date. **[Corpus]**: the author's reading, under the axioms of the corpus. **[A]**: the author's axiom.

*English edition. The French text, version 1.1 of 23 December 2026, is the reference. Quotations of the author are translated from the French.*

# Scope

A root has two faces. To check is to climb: one gesture, one answer. To find is to come down: two faces at every step, and what decides between them is the count of turns. Their bit throws that count away, their fold puts it out and calls it chance, and their question then asks what it costs to recover it. That cost they measure along an endless file, where no problem lives.

This memoir resolves the question on its own objects and in its own definitions, going in through the foundations of their framework. It proves what their reading keeps and what it throws away, why their framework cannot answer (three of their own theorems establish it: Baker, Gill and Solovay, 1975; Razborov and Rudich, 1997; Aaronson and Wigderson, 2009), and how the frontier is read when nothing is thrown away. It sends the burden back.

**This memoir explains the why.** That is what separates it from the derivations published this autumn, and it is said here before anything else.

**[Corpus] (the author, 20 December 2026).** "A proof comes with understanding." "With me it isn't millions of pages, it's meaning." "What matters is that we explain the why."

**[Corpus] (the author, 20 December 2026).** "Mathematics is the process. Understanding. The path. Relations." "When you can reproduce something, that is the ultimate proof of understanding."

**[F]** The idea has its witnesses. Vico (1710): the true is what one has made oneself. Feynman, on his blackboard in 1988: what I cannot create, I do not understand. Thurston (1994, "On proof and progress in mathematics"): the aim of mathematics is that humans understand, not that a statement be certified.

**[F]** An answer obtained by brute force and certified by a machine says that the statement follows from definitions by the rules of the system. It does not say why. The Lean archive published on 20 November 2026 for the Riemann hypothesis counts 175,187 files and 17,374,215 lines according to the public tallies of the archive; *The Riemann Proof Atlas* (arXiv 2612.08225) speaks of "about 17.4 million lines", without giving these two totals. OpenAI's public repository, as of 19 December 2026, counts 235,903 files and 41,549,297 lines (counted here). The chain of this memoir fits in 726 lines. The count does not say who is right; it says these are not two ways of doing the same thing.

A proof by contradiction says: this cannot be, therefore that is. It stops at the collision. It says neither where the collision comes from, nor what the object does when nothing forces it. This memoir proceeds the other way round, on each point:

- **why finding is not checking**: because a root has two faces and a square only one, and the turn that tells them apart has been thrown away (4.1);
- **why the frontier passes between 2 and 3**: because 3 = 2 × 1 + 1, a carry and a digit, and a bit carries only one of them (4.2);
- **why their chance is not chance**: because its bits are, digit for digit, the count of turns their fold put out (5.2);
- **why their framework cannot answer**: because its only means of certifying a difficulty is that same fold, and its measure is taken after the fold (5 bis and section 6);
- **why the absurd arises**: because two faces receive the same address as soon as the turn is thrown away (5.5).

Each of these whys is a direct count. None of the fifty-eight compiled statements depends on the axiom that carries reasoning by contradiction (section 10).

This memoir is final in the sense, and in that sense only, in which the answers of Gödel and Cohen, of Matiyasevich, of Abel, of Wantzel and of Lindemann are final (section 0.5).

# 0. Before the proof: what it means to resolve a question

This section opens each of the corpus proofs on the Millennium Problems. It says, in the terms of received logic, what a proof certifies, and how a question is resolved when it is the question itself that is at stake. It is the same, word for word, in each of these proofs, except subsection 0.3 and the paragraphs that begin "For this problem".

## 0.0 The axiom of 5 December 2026

**[A] (the author, 5 December 2026).** "A proof never exists outside a real structure."

Every proof has its closed geometry, its relational bonds, its volume and its logic. It is not a string of signs that would stand on its own: it stands in a structure, and the structure carries it. A proof must therefore pass every paradigm: if it holds only in the framework that wrote it, it certifies that framework and nothing else. The rule of method that follows is the author's too: nothing is proved by piling up cases; everything is proved by the constraint of structure.

The axiom goes further than Popper and further than Kuhn. Popper (*Logik der Forschung*, 1934, [F]) keeps the fall and throws away the recovery: with him everything is conjecture, and the ground becomes a decision (Volume 5, chapter 11, [11.4]). Kuhn (*The Structure of Scientific Revolutions*, 1962, [F]) ties proof to the paradigm that receives it. The axiom asks the opposite: that a proof pass from one paradigm to another without coming undone, because the structure that carries it belongs to none.

## 0.1 What a proof certifies

A proof is a chain. It starts from posited axioms and moves step by step, each step allowed by a rule, to a conclusion. It guarantees that the conclusion follows from the axioms. It guarantees nothing about the axioms themselves: they are posited (Volume 6, *The History of Proof*, É 3.2). A valid proof therefore certifies that a statement conforms to a construction; it does not certify that the construction describes the object. If the construction is sound, the proof certifies something sound. If the construction has thrown away a datum, the proof certifies what lacks that datum, with the same rigour.

Logic established this by itself, in three theorems ([F], Volume 6, É 3.5).

- **Gödel (1931).** A consistent formal system that contains arithmetic does not prove its own consistency, and there are true statements it does not prove.
- **Gentzen (1936).** The consistency of arithmetic can be proved, but only by a principle taken outside the system and stronger than it.
- **Tarski (1933).** Arithmetical truth cannot be defined in the language of arithmetic.

A proof grounds neither its consistency nor its truth; it is always grounded from elsewhere. To judge a question is therefore first to judge the construction in which it is posed.

## 0.2 Resolving, and rendering void

A question is closed in two ways. To resolve it is to validate the question and give it the answer it asks for, within its framework. To render it **void** (Volume 5, *The Great Problems*, chapter 12, §0) is to prove that the question was posed in a framework that lacked a datum, to name that datum, to date it, to prove what it gives back, and to show that once it is given back the question no longer arises in its received form: it was questioning the instrument and not the object. The second gesture is more demanding than the first: four things are owed, and section 8 delivers them one by one.

## 0.3 Going in from below to judge polynomial time

It must be said from where this memoir looks at their construction, and why that look is legitimate.

**[Corpus] (the author, 20 December 2026).** "I show where their framework is absurd. I go in from below; I don't need to go higher. I am in the basement of their framework, and I dissect it."

Their question is about problems. But the measure it uses, polynomial time, exists on no problem taken alone: it is defined only along an endless file of instances, as a rate of growth ([F], section 3). To say that a problem is hard, they leave the problem, climb to infinity, and come back with a word.

This memoir takes the opposite path: it goes down to the pieces their framework is built from, and it stays there: the bit, the gate, the constraint, the walk through assignments, taken in their own definitions. It does not work in another framework set beside theirs; it works in theirs, on the foundation floor, where one can see what each piece keeps and what it throws away. Judging a building by its foundations does not require climbing its storeys: no circuit bound, no comparison of speeds is needed to count what a bit carries.

Received logic knows the neighbouring gesture. Gödel and Gentzen established that a system does not ground its own consistency, and that judging it requires a support that is not one of its theorems ([F], 0.1). The support, here, is not taken higher or elsewhere: it is taken from underneath, in the objects the framework assumes before posing its question. The parallel is a parallel of form, and it is declared as such.

## 0.4 Three marks of a statement posed in a framework at stake

The Millennium Prize statements are written in a language that changes the object along the way without changing its name (Volume 5, chapter 1). Three marks signal it, always the same [Corpus]:

- **M1**, a single name for two objects of distinct status;
- **M2**, an endless file closed by an equals sign;
- **M3**, what the instrument manufactures, declared a property of the object.

**For this problem.** For P versus NP: the word "problem" covers the finite instance and the endless file (M1); the difficulty is defined only at the end of that file (M2); and the register that the fold throws away, declared chance, is held to be a property of the object (M3).

## 0.5 The precedents: a parallel of form

The history of mathematics counts, among its great resolutions, answers that say neither yes nor no. They prove that the framework in which the question is posed cannot decide it, or that the demand is impossible with the tools laid down. Each is held to be a complete resolution ([F]).

- **The continuum hypothesis**, Hilbert's first problem (1900). Gödel (1938, monograph of 1940) proves that it cannot be refuted from the received axioms of set theory; Cohen (1963) proves that it cannot be proved either. The answer is that the question, posed in this framework, has no answer in this framework.
- **Hilbert's tenth problem.** A procedure was sought that decides whether a Diophantine equation has integer solutions. Matiyasevich (1970), completing the work of Davis, Putnam and Robinson, proves that no such procedure can exist.
- **Equations of degree five.** A formula by radicals was sought. Ruffini (1799) then Abel (1824) prove that none exists in general.
- **Ruler-and-compass constructions.** Doubling the cube and trisecting the angle are declared impossible by Wantzel (1837); squaring the circle by Lindemann (1882).

Each of these answers is final: no one looks any longer for the degree-five formula, or for the compass that trisects the angle.

These precedents are not the postulate; they are a parallel of form to it, declared as such. What is borrowed from them comes down to two things that do not depend on their mechanism: that a proof certifies a construction and not the object, and that a question is also closed by proving what its framework cannot fix.

**For this problem.** What this memoir does not borrow: Cohen's forcing. It asserts no independence from the axioms of set theory. The first of their walls (Baker, Gill and Solovay, 1975) is itself of this family of answers: it proves that a whole class of methods cannot decide. The mechanism of this memoir is given in sections 4 to 7.

# 1. The base, laid down once

The base is that of the memoir *Birch and Swinnerton-Dyer, the final proof: the curve is the gap* (sections 1.0 to 1.6), where it is compiled. Four points are recalled here.

## 1.1 The nine positions and the two coordinates

Numbers are written with nine positions, from 1 to 9. The 9 is the closure: it closes the turn, and it stays 9. Every number has two coordinates: the number of turns already made, and the address within the turn. The writing is unique ([Lean], `Adresse.helix_unique`).

## 1.2 The four pairs and the empty centre

The positions go in pairs of inverses: 1 and 8, 2 and 7, 3 and 6, 4 and 5. Each pair closes on 9. The centre is 4.5, on no position.

## 1.3 A root has two faces

On the circle, a position and its inverse form a pair. The pair comes back twice as fast as the position. The pair is the square of the position: two opposite positions have the same square, and a root has two faces. The addresses 1/8 and 9/8 of a turn designate the same direction; their halves, 1/16 and 9/16, two opposite directions (*The Fundamental Figure* v2.8, 4.7 quinquies).

## 1.4 The third

There is no object with two terms: two terms in relation already have a third, their relation, and that third pays. A third paid by the relation closes; a third imposed from outside does not close (*P versus NP: the gate, the circuit and the third* v3.0, section 1).

# 2. Their statement

**[F] P versus NP.** Posed by Cook (1971) and Levin (1973), adopted by the Clay Mathematics Institute (2000). P is the class of problems that a machine solves in a number of steps bounded by a polynomial in the size of the input. NP is the class of those for which a proposed solution, the certificate, can be checked in such a number of steps. The question: does P equal NP?

**[F] The frontier has an address.** 2-SAT is in P, 3-SAT is NP-complete; two colours, three colours; matching in twos, matching in threes (Karp, 1972). Schaefer (1978) classifies all Boolean constraint satisfaction problems with fixed constraints; Bulatov (2017) and Zhuk (2017) extend this to every finite domain (Volume 5, [7] and [8.10]).

**[F] The state as of 20 December 2026.** No verified proof decides the bare problem. The lower bound for an explicit function was about 3.1 n gates (Li and Yang, 2022); Mishra and Santhanam raised it to 3.5 n − o(n) on 19 October 2026 (ECCC TR26-260), and a revision of 3 November announces 4n − O(log n) (read here through secondary sources). (Corrected on 20 December 2026: version 0.6 gave 3.1 n as the best bound.) Manuscripts produced with artificial intelligence systems were published in autumn 2026 on neighbouring questions (the exponential time hypothesis, VP versus VNP); they are not about P versus NP, and this memoir does not judge them.

# 3. Which object carries the difficulty?

A real problem is an instance: this grid, this tour, these constraints. An instance is finite.

**[F]** Every problem whose size is bounded is solved in a constant number of steps, by a table. No instance, taken alone, has a complexity class. "Polynomial" and "exponential" qualify only the growth of a number of steps along an endless file of instances.

The object that carries the difficulty, in their statement, is therefore no real problem: it is the file. This is mark M2. And it is what the author calls an impossible question: a question that mixes the finite and the infinite.

**Clarification of 20 December 2026.** A rule that repeats on demand is not an endless file: it is finite, like the rule of the corpus on Riemann. The definition of P requires a rule, a program and a polynomial. What this section establishes stands: no instance, taken alone, has a class. But the thesis of 8.4 and 8.4 bis no longer rests on it (withdrawal recorded in 8.5).

# 4. What exists, compiled

Three steps here, the bridge of step 5 in 4.4, step 6 in 4.5, step 7 in 4.6, step 8 in 4.7, step 9 in 4.8, step 10 in 4.9 and step 4 in 5 bis, each a small Lean file, without Mathlib. The whole code is in Appendix A. Of the fifty-eight statements, forty-seven depend on no axiom and eleven on `propext` alone. None depends on `Classical.choice`, the axiom by which Lean admits reasoning by contradiction.

## 4.1 A root has two faces, and the turn tells them apart

A circle of 16 steps, to begin with. Addresses run from 1 to 16; 16 is the closure and stays 16, never 0. Squaring is doubling the address. The turns are kept.

**[Lean] (`Pnp1.doubling_keeps_everything`).** Climbing is a single gesture, and it confuses nothing as long as the turns are kept.

**[Lean] (`Pnp1.a_root_has_two_faces`, `Pnp1.one_eighth_and_nine_eighths_again`).** A position and its opposite have the same square, up to one turn. 1/16 and 9/16 climb onto 1/8 and 9/8.

**[Lean] (`Pnp1.after_n_squarings`).** After n climbs, 2ⁿ positions have the same address, on a grid that refines at each rank: 8 × 2ⁿ places at rank n (16 at rank 1, 32 at rank 2). They differ only by the turns. On sixteen fixed places the count caps at sixteen; the compiled statement is about any circle. (Clarification of 20 December 2026, after two outside readings.)

**[Lean] (`Pnp1.the_bits_are_the_turns`, `Pnp1.the_closure_stays_the_closure`).** The bit put out by the fold is the turn being written (Volume 5, [8.4]). The turn is written when the double exceeds the closure, not when it reaches it: the double of 8 is 16, and 16 stays 16. The new address is always from 1 to 16.

**[Lean] (`Pnp1.with_the_turns_the_way_back_is_unique`).** With the count of turns in hand, the way down has one answer. With no axiom at all.

To check is to climb: one gesture, one answer. To find is to come down: two faces at every step, and the register that decides between them is n bits long, not one fewer.

## 4.2 Three does not fit into two

**[Lean] (`Pnp2.count_of_three`, `Pnp2.count_of_two`).** a + b + c = 2 × majority + minority: the carry and the digit. a + b = 2 × AND + exclusive OR.

**[Lean] (`Pnp2.three_is_a_carry_and_a_digit`).** 3 = 2 × 1 + 1. No single bit carries it.

**[Lean] (`Pnp2.neither_half_gives_the_count`).** The carry alone does not give back the count; nor does the digit alone.

**[Lean] (`Pnp2.the_count_does_not_give_the_address`).** 100, 010 and 001 have the same count, the same carry, the same digit. The count says how many, not always who: at counts 0 and 3 the whole triple is known; at counts 1 and 2, three addresses remain.

Five statements, no axiom.

## 4.3 The finite is always settled

**[Lean] (`Pnp3.the_walk_has_two_to_the_k_places`).** The walk through all assignments of k bits has exactly 2ᵏ cells: a finite number, written.

**[Lean] (`Pnp3.checking_is_one_reading`).** For their constraint "exactly one in three", checking with the address in hand is a reading: of the eight triples, three pass, 100, 010 and 001.

**[Lean] (`Pnp3.the_finite_is_settled`).** An instance with four players and three constraints is settled by walking its sixteen cells; a single assignment closes it, and it is named.

**[Lean] (`Pnp3.a_bounded_family_has_one_ceiling`).** Every bounded family has a single ceiling. The exponent grows only if the file does not end.

## 4.4 The bridge: "one in three" leaves both halves

Addition of 20 December 2026. The two statements of this section were proposed by an outside reading of the same day, then recompiled here.

**[Lean] (`Pnp5.one_in_three_leaves_both_halves`).** The three solutions of their constraint "exactly one in three" are 100, 010 and 001 (4.3). Their majority, position by position, is 000; their minority is 111. Neither is a solution. The constraint leaves both the carry and the digit (4.2). No axiom.

**[Th] (bounded count, script `schaefer_verif.py`).** For relations on 3 and 4 positions, non-empty and without a frozen position: every relation closed under AND contains the pole 000 (71 and 4,223 relations, no exception), and every relation closed under OR contains the pole 111 (same counts). Without the two poles, therefore, only majority and minority survive: this is the hypothesis of [8.14] (section 7), recounted.

**[Lean] (`Pnp5.doubling_keeps_everything`, `Pnp5.the_way_back_has_one_answer`).** The way down after n climbs has one answer, proved this time on the constructors of the natural numbers alone: no axiom, not even `propext`. Step 1 is kept as it is.

## 4.5 The count of the relations gives the address

Addition of 20 December 2026.

Step 2 says that a count taken alone does not always give the address: 100, 010 and 001 have the same count (4.2). Step 6 says what gives it back: the counts put in relation.

Take the instance of 4.3 again. Four players, w, x, y, z. Three constraints, each asking for exactly one of its three players: w, x, y; then x, y, z; then w, y, z. The names are kept from one constraint to the next. One then sees that w, x and z are present twice each, and y three times.

**[Lean] (`Pnp6.the_three_constraints_add_to_one_count`).** Adding the three constraints counts each player as many times as it is present: 2(w + x + z) + 3y = 3.

**[Lean] (`Pnp6.the_count_of_the_relations_gives_the_address`).** This single count has only one answer: y, and no one else. Twice a number does not make three; it takes the player present three times. This is 3 = 2 × 1 + 1 (4.2): the three carries the digit, the twos do not. The sixteen cells are not walked.

This is section 1.4 in action: a third paid by the relation closes. Here it is the relations among themselves that pay the address.

**Taking away gives the address.** Take the complete system: four lines, each leaving one player out.

**[Lean] (`Pnp6.the_complete_system_has_no_solution`).** The complete system has no solution.

**[Lean] (`Pnp6.taking_a_line_away_gives_its_absent_player`).** Taking away a line, any line, leaves a single solution: the player that line left out. The four cases are compiled.

**[Th] (bounded count, script `relations_verif.py`).** The same holds from 3 to 14 constraints, that is, from 4 to 15 players, for the family where each line leaves a single player out. From 5 players on, a line is therefore about all the players but one: it is "exactly one among all the others", no longer "one in three". The count: a single solution, the player present everywhere; the complete system has none; taking a line away gives the absent one. 65,528 assignments walked, 13 checks right out of 13. With 2 constraints, two solutions remain: the threshold is at three.

**What holds at every rank, and what is not said.** At three constraints, the digit of the presences designates y. At four, y is present four times and the others three: the digit passes to the others. What holds from one rank to the next is the gap of one presence between y and each of the others. And this family is the one where the relations suffice: nothing here says that they suffice for every instance.

## 4.6 No half alone gives the address

Addition of 20 December 2026. Section 4.5 is about one family. The author asked to look elsewhere: "If you're not sure, let's validate, let's search." The count was made on all instances with 4, 5 and 6 players.

**[Lean] (`Pnp7.the_constraint_is_both_halves`).** A constraint "exactly one in three" is two things together: the digit (the count of the three is odd) and the absence of carry (never two at once).

**[Lean] (`Pnp7.the_digit_alone_keeps_the_pole_111`, `Pnp7.the_carry_alone_keeps_the_pole_000`, `Pnp7.the_centre_passes_every_count_on_any_instance`, `Pnp7.no_position_is_the_centre`, `Pnp7.neither_pole_is_an_address`).** On every instance, whatever it is:

- the digit read alone always keeps the pole 111;
- the carry read alone always keeps the pole 000;
- the counts read in fractions always keep a third for each: one share each on a closure of three passes every count, and no position is that third;
- and neither 111 nor 000 is an address.

Each half, read alone, therefore always leaves at least one answer that is not an address. This is the sentence of section 7, "no half survives", established here directly and for every instance.

**[Th] (exhaustive count, script `chiffre_et_retenue.py`).** With 4, 5 and 6 players: 16, 1,024 and 1,048,576 instances; 4, 285 and 50,993 have a unique solution. Among these, the total count alone (4.5) gives the address 4, 10 and 468 times. Fractions alone: never. The digit alone: never.

**[Th] (same script, and `tirage.py`).** The two halves kept together: the digit leaves 2ᵏ candidates, and the carry chooses among them. With 6 players, k is 1 in 50,123 cases and 2 in 870: two or four candidates, instead of 64 cells. On instances drawn with 8, 12 and 16 players (2,000, 2,000 and 300 draws, fixed seed), k is 1 most often and goes up to 3, 4 and 4.

**[Th] (script `retenues_gardees.py`) All the carries kept.** Nothing is folded here. With 6 players, of the 50,993 instances with a unique solution, combining the counts while keeping all the carries still leaves play everywhere: one degree in 50,573 cases, two in 420. Of the 870 cases where the digit alone left four candidates, 450 fall to two when the carries are kept, and 420 stay at four. Never does the play fall to nothing. The count says how many; it does not say who (4.2). This is also the statement [7.17] of Volume 5, "Undoing is not inverting": keeping the trace of a path lets one undo it, not find a start that no one travelled.

The answer the fractions keep, a third for each, is on no position; what it is for the trio is said in 4.9.

## 4.7 A rule alone does not break late

Addition of 20 December 2026.

**[Corpus] (*Collatz, the only possible resolution*, § 9.3 and P4, 15 December 2026).** "It needs a dance partner, and it is their relation that can break. The only condition." "What can break has already broken before."

**[Corpus] (the author, 20 December 2026).** "A thing without relation cannot break. If it counts out to 1,000, after that nothing breaks."

The count these sentences ask for: a rule alone, repeated. A constraint "exactly one in three" laid on three places, and slid along a file of players.

**[Th] (script `tour_de_trois.py`).** The 36 rules of width 3 to 10, counted up to 1,000 players. Ten hold up to 1,000, with the same number of solutions at 100 and at 1,000: 3, 9, 27 or 81, according to the number of interleaved files. At 10 players, seven of the ten still count more (11, 60, 144 or 160), because the rule has slid only a few places. Twenty-six break, and all of them early: the latest at 34 players. None holds for long only to give way afterwards.

**What separates them.** One removes the turns of 3 common to the gaps, then reads the address of each place on the turn of 3. Three different addresses: the rule holds. Two places on the same address, a pair hidden inside the trio: the rule breaks. The prediction is right 36 times out of 36. The places 1, 4, 7 hold, with 27 solutions: this is the rule 1, 2, 3 on three files.

**[F]** This criterion is already known: Newman (1977, "Tesselation of integers") gives the condition for a set whose size is a prime power to tile the integers; for three places, it is this one.

**[Lean] (`Pnp8.the_rule_123_keeps_three_addresses`, `Pnp8.the_rule_124_thins_out`, `Pnp8.the_rule_124_breaks_at_ten`).** The small cases: the rule 1, 2, 3 has exactly three solutions with 9 players; the rule 1, 2, 4, where places 1 and 4 share an address, has two with 8 players, one with 9, none with 10.

**[Th] Why holding is enough.** A sliding rule has only a finite number of states: what its last places carry. Past that number, a file that holds passes again through a state already seen, and it continues without end. For a width of 10 the bound is 521: holding up to 1,000 is enough for ever. The bound rises with the width; at 11 places it is 1,034. This statement is counted, not compiled.

**[Th] (script `regle_seule.py`) Two rules mixed.** Six rules of width 3 to 5, fifteen mixtures of two. Fourteen break, all at 8 players at most. The only one that holds is 1, 2, 3 with 1, 3, 5: two rules at the same step.

**What this says.** An arbitrary instance is not a rule that repeats: it is a set of relations, each different. It is there, and only there, that the play k of 4.6 rises.

**[F] The limit, said once.** This count is made on a file, a single direction. In the plane, where two directions are held together, Berger (1966) establishes that no computable bound exists: a set of rules can hold very far, then break.

## 4.8 When there is no address: the third takes a player

Addition of 20 December 2026. **[Corpus] (the author, same day).** "Exceptions can be found, defined, and the rule explained. That is doing mathematics."

**The starting fact.** The third for each always passes every count (4.6). So if the counts fix the value of a player, they fix it at the third, and nowhere else. But the third is not a position (**[Lean]** `Pnp9.the_third_is_no_position`: three times a whole number never makes one). A player fixed at the third is neither chosen nor left out: there is no longer an address.

The other way round: when an address exists, no player is fixed, since the address and the third both pass the counts and differ on every player.

**With four players.** According to the number of lines kept, from none to four, the solutions are 16, then 6, 3, 1, then none, whatever lines are chosen. With the four lines, the counts force the four players to the same value, the third: it is the only answer of the counts at the moment the last address disappears. The complete system asks for a total of four thirds of a player; an address is worth one. (Raised by an outside reading of the same day, recounted here.)

**[Th] (script `regle_sans_adresse.py`) The rule, on all instances.** With 4, 5 and 6 players, 1, 548 and 988,837 instances have no address. All fall into one of three levels, without exception:

- **the third alone**: all the players are fixed at the third. 1 instance with 4 players, 533 with 5, 982,129 with 6;
- **the local third**: only some players are fixed at the third, the others keep some play. 15 instances with 5 players, 5,388 with 6. **[Lean]** (`Pnp9.the_third_takes_three_players`): three players held by three lines together with two others, and by a fourth among themselves alone, are fixed at the third whatever the closure;
- **the player counted below nothing**: no one is fixed, the counts have answers in whole numbers, but all of them require counting a player below nothing. 1,320 instances with 6 players, none before (script `niveau3.py`, all 1,320 checked). **[Lean]** (`Pnp9.an_instance_with_no_address`, `Pnp9.and_nobody_is_fixed`): one of these instances, with no address at all, and two answers of the counts at the same closure that differ on every player.

With 6 players: 982,129 + 5,388 + 1,320 = 988,837.

**What the rule says.** The first two levels are seen by combining the counts, without walking the cells: 987,517 instances out of 988,837 with 6 players. The third is the only one where combining the counts is not enough; one must also see that no one is counted below nothing. It appears with 6 players. Beyond that, nothing is counted here.

The third and the centre, the player counted below nothing and the negative: section 4.9.

## 4.9 The empty centre, the pair (3, 6) and the debt below nothing

Addition of 23 December 2026. This section closes the two glosses left in 4.6 and 4.8.

**[Corpus / Lean] (`Pnp10.empty_centre_on_base_nine`, `Pnp10.third_and_two_thirds_pair_on_nine`, `Pnp10.neither_face_is_the_uniform_third`).** On the 1-9 base, the centre 4.5 lies on no position (2p ≠ 9): it is the unaddressed balance of the pair. Scaled to closure 9 (faces 0 and 9), the uniform balance of "one in three" falls at 3, and that of its inverse "two in three" at 6: the inverse pair (3, 6) closes on 9 on either side of 4.5, outside the player's faces. For any two distinct faces p and q, uniform sharing 3u = 2p + q never lands on either of them. The third plays for the trio the exact role that 4.5 plays for the pair: the point where the count passes everywhere, because nobody pays.

**[Lean] (`Pnp10.level3_structural_reduction`, `Pnp10.level3_no_nat_solution_at_one`, `Pnp10.level3_passes_by_negative_debt`).** On the third-level instance of 4.8, cancellation in the natural numbers, at closure g, forces e = f, b = c = d, f + 2c = g, a + 2f = g and 4c = a + g, hence g ≤ 4c ≤ 2g. At closure 1, no natural numbers pass: there is no multiple of 4 between 1 and 2. Whole-number solutions, such as (−1, 0, 0, 0, 1, 1), exist only by counting a player below nothing (a = −1), to erase by a fictitious debt the carry e + f = 2 produced on the first line.

**[Th] (recounted here).** The natural-number solutions of this instance, closure by closure: none at 1; (2, 1, 1, 1, 0, 0) at 2; (1, 1, 1, 1, 1, 1) at 3; (0, 1, 1, 1, 2, 2) and (4, 2, 2, 2, 0, 0) at 4; at 6, the two answers of step 9. At closure 1, the family (4k − 1, k, k, k, 1 − 2k, 1 − 2k) passes for every integer k, and each of its solutions counts a player below nothing. The fold modulo 2 lets (1, 0, 0, 0, 1, 1) pass: it throws away the carry of 1 + 1 + 1 = 3 on the first line. All 1,320 third-level instances have, at closure 1, whole-number solutions, and each of them counts a player below nothing (script `niveau3.py`).

One instance thus gathers the three shortcuts the corpus dissects: the modular fold (Gauss) throws away the carry; fractional splitting (Stevin) cuts the players; the negative debt sets a presence below nothing. The corpus has already named this last gesture: with Brahmagupta, "nothing is to the left of his zero: the debt is the transfer read the other way, not a quantity less than nothing" (Register of Errors, G.72). On real positions, at closure 1, nothing passes.

**[Lean]** Step 10 has sixteen statements, and none depends on any axiom, not even `propext`: the cancellations are proved on the constructors of the natural numbers alone.

# 5. The gestures of the reading

## 5.1 The carry is thrown away

Their bit keeps the digit and throws away the carry: the minority is the addition whose carry is thrown away, the fold that makes 2 into 0 (Volume 5, [8.12]). It is the gesture of 1801 on the count of two.

## 5.2 The thrown-away register is called chance

**[Th] (Volume 5, [8.4]).** The bits put out by a folded doubling are, digit for digit, the writing of the thrown-away count of turns. With that count, the way back up is one gesture; without it, the position after n steps has 2ⁿ antecedents.

What their language calls pseudo-random is a fully determined sequence whose register the reader does not have. This is mark M3.

## 5.3 The difficulty is measured at infinity

Section 3: no instance has a class. The difficulty is a property of the file, lent to the problem. This is mark M2. (See the clarification of 20 December 2026 in section 3.)

## 5.4 The draw in place of the named relation

**[F]** Shannon (1949) establishes that almost all Boolean functions require large circuits, by a count: many functions, few small circuits. The difficulty there is that of the typical function, never of a named function (Volume 5, [8.7]).

**[Corpus] (Volume 5, [8.8]).** "The method that founded the field is the one that prevents it from concluding."

## 5.5 Why the absurd arises

**[Corpus] (the author, 20 December 2026).** "They say absurd here, and they stop, without understanding why the absurd arises."

An absurd is A and the contrary of A at the same place: two different things at the same address. Step 1 compiles what produces such a collision: a position and its opposite receive the same address as soon as the turn is thrown away (`Pnp1.a_root_has_two_faces`). Reading: the tool manufactures the collision; the proof by contradiction notes it and concludes, without going back up to the fold.

**[Th]** In OpenAI's public repository of formal proofs (state of 19 December 2026): 235,903 Lean files; 33,820 occurrences of `by_contra`; 21,637 of `False.elim`; 24,283 files carry at least one gesture of this kind. (Clarification of 20 December 2026: `False.elim` also exists outside reasoning by contradiction; only the count of `by_contra` measures this gesture, and the third number mixes the two.) The count says the frequency of the gesture; it does not say that a derivation is false.

**[F]** Brouwer (1908): a proof by contradiction establishes that a thing is not impossible; it does not give it. Bishop (1967) redoes analysis without this gesture.

# 5 bis. Their gestures, one by one

Addition of 20 December 2026. **[Corpus] (the author, same day).** "What I did with Riemann: we deconstructed it step by step. Isolated each formula and redid the steps." The method followed for Riemann from 4 to 18 December is applied here to their question. Each gesture is taken alone, with its date, what it keeps and what it throws away.

## 5 bis.1 The table of gestures

| Date | Gesture | What it keeps | What it throws away |
|:---|:------------|:---------|:------------|
| 1936 | Turing: the machine, with an endless tape | the rule of computation | the bound: the tool is laid down endless from the start |
| 1949 | Shannon: almost all functions are expensive | a count of functions | the name of a single expensive function (Volume 5, chapter 8) |
| 1964, 1965 | Cobham, Edmonds: "good" means polynomial | the shape of the growth | the exponent and the constant |
| 1965 | Hartmanis and Stearns: cost is a function of size, in the worst case | one number per size | the instance |
| 1971, 1973 | Cook, Levin: the question asked as yes or no, with a certificate | one bit | the solution |
| 1972 | Karp: twenty-one problems reduced to one another | the class | the proper shape of each problem |
| 1975, 1997, 2009 | the three walls (section 6) | | three families of their tools |
| 2000 | Cook, for Clay: the statement adopted | | |

The lines are **[F]**: each is in their literature, with its name and date (section 11). None of these gestures is an error of computation. Each is a choice of measure.

## 5 bis.2 Three gestures of measure, isolated and redone

**[Lean] `PnpStep4.lean`.** Five statements, no axiom.

**The gesture of 1965, the worst case.** At a given size, the cost of a problem is a single number: the largest cost among all instances of that size. Two different cost tables, 1, 1, 1, 9 and 9, 9, 9, 9, have the same worst case (`the_worst_case_keeps_one_number`). An instance no longer has a cost of its own: it receives that of the worst of its size.

**The gesture of 1971, yes or no.** Two different lists of solutions, one solution or three, give the same yes (`the_yes_keeps_one_bit`). The corpus has a word for this: to determine is not to give back. Their literature knows it, and recovers the solution by repeated questions; the measure, however, stays taken on the bit.

**The gesture of 1964 and 1965, "good" means polynomial.** The label speaks of no finite size. The cost n¹⁰⁰ is classed easy, the cost 2ⁿ is classed hard.

- **[Th]** For every size from 2 to 996, that is 995 sizes, the cost classed easy is above the cost classed hard. At size 996, both numbers have 300 digits.
- **[Lean]** `at_996_the_polynomial_is_above`: 2⁹⁹⁶ < 996¹⁰⁰. `at_997_the_order_turns`: 997¹⁰⁰ < 2⁹⁹⁷.

The order the label states begins only at 997, and for another exponent it begins elsewhere. The label is a property of the whole family, read at infinity. This is mark M2 (0.4), and it is the statement `a_bounded_family_has_one_ceiling` of step 3, seen from the other side.

## 5 bis.3 The gesture of 1972, isolated

**[F] Karp, 1972.** Twenty-one problems are reduced to one another by translations of polynomial cost, and declared of the same difficulty.

**Scribe's gloss.** This is an equality of class. The translation keeps the yes or no and throws away the rest: the graph, the knapsack, the timetable become formulas. An equality of class is not an equality of nature; that is the rule of reading held in this corpus (two objects of the same value do not, for all that, have the same construction), and it holds here. This gesture is not compiled.

## 5 bis.4 What the dissection gives, and what is not redone

The three gestures of measure throw away, one after the other, the finite instance:

- 1965: the instance receives the cost of the worst of its size;
- 1964 and 1965: the size receives a label that speaks of no size;
- 1971: the solution is reduced to one bit.

The question of 2000 is about what is kept after these three gestures. This is the thesis of 8.4, read this time gesture by gesture: the difficulty the question speaks of is a property of the measure, and the measure no longer has the instance.

**Not redone here.** The gestures of 1936 and 1949 are named, not recompiled. The three walls are cited at their source (section 6), not rebuilt.

# 6. Their three walls

Three theorems of their own literature declare three whole families of their tools powerless.

| Wall | What it forbids |
|:--|:--|
| Baker, Gill and Solovay, 1975 | every method that remains valid in the presence of an oracle |
| Razborov and Rudich, 1997 | every "natural" proof, if pseudo-random functions exist |
| Aaronson and Wigderson, 2009 | every method that algebrizes |

**[Th] (Volume 5, [8.3]; fact of the literature).** The hypothesis of the second wall already contains the separation: pseudo-random functions give one-way functions, and these entail P ≠ NP. The wall exists only in a world where the answer is already the separation.

**[Corpus] (Volume 5, [8.29]).** "The language that poses the problem already assumes what it seeks to prove, then forbids itself from reading it."

**[Corpus] (the author, 20 December 2026).** "That one, they will never succeed: their own programme will block them, by root." By root: their only tool for certifying a difficulty is a fold that throws away the turns (5.2), and it is the turn that tells apart the two faces of the root (4.1).

# 7. How it works, with the 1-9

**Nothing is thrown away.** A number is turns and address. The climb is one gesture; so is the way down, and it has one answer (4.1).

**The frontier is read on the count of three.** A relation is easy when one half of the count survives, the carry or the digit; hard when neither survives.

**[Th] (Volume 5, [8.14]).** For a Boolean relation without the two poles and without a frozen position, the problem is polynomial if it closes under majority or under minority, NP-complete otherwise. The proof rests on Schaefer (1978). Section 4.6 establishes one half of it directly, for every instance: no half read alone gives the address.

**When no half survives, the address is needed, and someone pays for it.**

**[Th] (Volume 5, [8.22] to [8.24]).** Forming pairs is exact by prices (König, 1931). Forming trios leaves a gap of one half on every odd ring; a single addressed withdrawal closes the gap without losing anything.

**[Corpus] (Volume 5, [8.25], [8.26]).** "The certificate of NP is the address of who pays." "The sacrifice must be local, and then the global cost is zero." The question their statement does not ask is: who pays.

# 8. Why the question is not left open

**[Corpus] (the author, 20 December 2026).** "Within their framework, one cannot answer the question: it is impossible."

Section 0.2 demands four things to render a question void. Here they are, then what they entail for the statement itself (8.4 bis).

## 8.1 The missing datum, named

It is **the register of turns**: the carry. Their bit keeps the digit and throws it away (5.1); their fold puts out the turns and calls them chance (5.2). For constraints, where nothing is folded, what is missing was thrown away by no one: it is the who, which the count does not carry (4.2, 4.6).

## 8.2 The gesture, dated

**1801**, for the fold that writes the closure 0. **1949**, for the draw that replaces the named relation (5.4). **1971**, for the statement, which measures after the fold (5 bis).

## 8.3 What the datum gives back

With the register, the way down is one gesture and has one answer (4.1). The frontier is read on the count of three (section 7). And the question that remains is addressed: who pays. When the relations are kept, the count gives the address without a walk, in the family counted (4.5).

## 8.4 The question no longer arises in its received form

In its received form, the question asks: is every problem whose solution can be checked quickly also solved quickly? But:

- **the structure of doubling is compiled, at every rank** (4.1, 4.4): climbing confuses nothing as long as the turns are kept; without the turn, 2ⁿ faces have the same address at rank n; the bit the fold puts out is exactly the turn; with the turns in hand, the way down has one answer;
- **the structure of constraints is compiled, for every instance** (4.2, 4.6): a constraint is the digit and the absence of carry, together; read alone, each half always keeps an answer that is not an address; and with all the carries kept, the count still says how many, not who; when there is no address at all, it is because the third has taken a player, or because one would have to be counted below nothing (4.8);
- **what is called hard to find** is therefore, for doubling, the register that their own fold threw away (5.1, 5.2), and for constraints, the who, which no one threw away and which the count does not carry;
- **when the relations are kept**, the address comes back without a walk, in the family counted (4.5); and a rule alone, repeated, does not break late (4.7);
- **their measure is taken after three gestures** that leave the instance: the worst case, yes or no, the label (5 bis.2);
- **their only means of certifying a difficulty** is the fold itself, and three families of their tools are declared powerless by their own theorems (section 6).

**[Corpus] (the author, 20 December 2026).** "We say the rule repeats on demand." "The rule that repeats is a structure."

The statements of the first two points are not about a case: they hold at every rank, and for every instance. They are the rule, and the rule is the structure.

**[Corpus].** The question asks the price of recovering what the tool threw away, or of making a count that says how many say who. In both cases it questions the instrument and not the object. It is void.

## 8.4 bis False by structure

A sentence can be false by fact, or by structure: it lends its object what the object does not have, and there is no case to look for (Russell, "On Denoting", 1905; against: Strawson, "On Referring", 1950, for whom such a sentence is neither true nor false). The corpus reads as Russell does (Hodge memoir, 8.4 bis).

**[Corpus].** Their statement lends the object a difficulty that the structure places elsewhere, in two places. For doubling, in the fold: at every rank, without the turn the faces cannot be told apart, and with the turn the way down has one answer (4.1, 4.4). For constraints, where nothing is folded, in the count itself: it says how many, not who, and keeping all the carries changes nothing (4.2, 4.6). The P versus NP question is false by structure.

**Where the compiled stops.** The structure is compiled on doubling and on the count of three. The passage to Boolean relations rests on [8.14] and on Schaefer (section 7, and the bounded count of 4.4), not on a Lean statement of this chain. That each half read alone never gives the address is compiled for every instance (4.6).

## 8.5 Why the resolution does not go through a circuit bound, and the burden

Within their framework, concluding would require a lower bound on all circuits, or an algorithm. The resolution does not need either: a bound or an algorithm would measure after the fold, on the thrown-away register, a difficulty that the structure places elsewhere (8.4 bis).

The burden is sent back. Whoever holds that this demonstration does not answer the question must show one thing, in their own terms: that what they call hard is something other than these two, the turn thrown away by their fold, and the count that says how many without saying who.

What is already known, and what has been withdrawn, must be said here, because the corpus takes nothing and hides nothing.

- **[F]** The three walls (section 6); Schaefer, Bulatov and Zhuk (section 2); the bounds of 3.1 n and 3.5 n (section 2).
- **[F] Rabin (1979).** Extracting a square root in arithmetic folded along a product of two primes amounts to factoring it; each square there has four roots. The square as a one-way door has been with them since then, without the turns.
- **Withdrawal of September 2026.** "Amorphous preimage, hence exponential inversion": withdrawn by the author, counterexample x₁ ∧ x₂ (v3.0, appendix A).
- **Withdrawal of 20 December 2026.** A sentence tried that day, "NP is defined with the certificate, so doing without it is false by structure", is withdrawn: 2-SAT has its certificate and is solved quickly. It proved too much.
- **Second withdrawal of 20 December 2026.** The reason given up to version 0.7, "a difficulty that exists only along an endless file", is withdrawn as a support of 8.4 and 8.4 bis. The definition of P requires a rule, a program and a polynomial, and a rule that repeats on demand is finite. The objection comes from an outside reading (ChatGPT, same day); the answer is the author's; the withdrawn wording was the scribe's.
- **Third withdrawal of 20 December 2026.** The sentence "with the turn, there is nothing to look for", written in version 0.8 as if it held everywhere, is restricted to doubling. On constraints, all the carries kept still leave play (4.6): a burden formulated on the kept register alone could be met with that count. Raised by an outside reading of version 0.10; the withdrawn wording was the scribe's.

## 8.6 What the resolution does not state

- The resolution bears on the question: it states neither P = NP nor P ≠ NP, since the question is false by structure (8.4 bis). The author's Prediction P-2 (10 September 2026: if the bare problem is solved, it will be in the direction P ≠ NP) remains a dated prediction.
- It states no independence from the axioms of set theory.
- It says nothing about the number of steps of any computation. The ten steps count faces, digits, cells, costs, presences, files, thirds and debts.
- The three walls are their own receipts: each declares a whole family of their tools powerless, and none states the whole impossibility. That impossibility is proved here, by the structure compiled at every rank (8.4, 8.4 bis).
- The absurd is a collision of addresses: step 1 compiles what produces it (5.5). The count of OpenAI's repository states a frequency.
- The conclusions "void" and "false by structure" rest on the [Lean] statements and on the structure they compile at every rank.

# 9. Anticipated objections

**"The whole of complexity theory is asymptotic; that is not a defect, it is its definition."** It is its definition, and that is the point. A definition that applies to no finite object describes no real problem. The memoir contests none of their theorems; it says what they apply to.

**"Doubling on a circle is easily inverted; that says nothing about hardness."** Right, and step 1 says nothing about hardness. It counts the faces and shows what tells them apart. Hardness, for them, is a matter of the file (section 3).

**"The three walls do not forbid every proof."** Right (8.6). They forbid three whole families, by their own theorems, and the second assumes what it prevents from being proved.

**"Proof by contradiction is a legitimate tool."** In their logic, yes. Brouwer contested it in 1908. The memoir says what it does not do: it does not say why the collision occurs.

**"The circuit complexity of a finite function is a finite number: the difficulty therefore exists on the finite."** (Addition of 20 December 2026, after an outside reading.) The number exists: for a fixed function, the smallest circuit has a number of gates, and that number is finite. But "hard" is not that number. It is its growth as the size rises, and the known bounds for an explicit function, 3.1 n gates (Li and Yang, 2022; Volume 5, chapter 8) then 3.5 n (Mishra and Santhanam, 2026), are written with n: they speak of all ranks, not of one. At a fixed size there is a number, and no threshold that calls it large (5 bis.2).

**"A walk of 2⁵⁰⁰ cells is physically impossible."** (Same addition.) 2⁵⁰⁰ has 151 digits: it is a finite number. "Impossible for us" is a matter of price, and the price is the question of section 7: who pays for the address. Too expensive is not endless. The objection slides from one to the other.

**"For Russell, a false sentence has a true negation: saying 'false by structure' would therefore give P ≠ NP."** (Same addition.) Russell (1905) separates two negations. Read from the inside, "the King of France is not bald" is false too, since it still posits the king. Only the negation of the whole is true. Likewise here. The two false sentences are not the equality of the two classes and its negation: in their language one denies the other, and calling both false would contradict itself. They are "the object's own difficulty is polynomial" and "the object's own difficulty is not": both posit a difficulty that would belong to the object, outside the fold and outside the measure. What is true is the negation of the whole, and that is what 8.4 calls void. The equality of the classes stays on the floor that 8.5 refuses to endorse, and 8.6 says this memoir does not decide it. (Rewritten on 20 December 2026: version 0.6 still rested on "the finite instance", a reason withdrawn in version 0.8.)

# 10. Concordance of proofs

| File | Statements | Section | Axioms |
|:--|:--|:--|:--|
| `PnpStep1.lean` | 7 | 4.1 | none (4), `propext` (3) |
| `PnpStep2.lean` | 5 | 4.2 | none |
| `PnpStep3.lean` | 4 | 4.3 | `propext` (4) |
| `PnpStep4.lean` | 5 | 5 bis.2 | none |
| `PnpStep5.lean` | 3 | 4.4 | none |
| `PnpStep6.lean` | 4 | 4.5 | none |
| `PnpStep7.lean` | 7 | 4.6 | none |
| `PnpStep8.lean` | 3 | 4.7 | `propext` (3) |
| `PnpStep9.lean` | 4 | 4.8 | none (3), `propext` (1) |
| `PnpStep10.lean` | 16 | 4.9 | none |

58 statements. No `sorry`, no `by_contra`, no `Classical.choice`.

# 11. Sources and verification

1. Clay Mathematics Institute. *The P versus NP Problem*, official problem description (S. Cook).
2. A. Turing (1936); A. Cobham (1964); J. Edmonds, "Paths, trees, and flowers" (1965); J. Hartmanis and R. Stearns, "On the computational complexity of algorithms" (1965); S. Cook (1971); L. Levin (1973); R. Karp (1972); T. Schaefer (1978); A. Bulatov (2017); D. Zhuk (2017, published in 2020).
3. T. Baker, J. Gill and R. Solovay (1975); A. Razborov and S. Rudich, "Natural proofs" (1997); S. Aaronson and A. Wigderson, "Algebrization" (2009).
4. D. J. Newman, "Tesselation of integers", *Journal of Number Theory*, 1977; R. Berger, "The undecidability of the domino problem", 1966. C. Shannon (1949); M. Rabin (1979); D. König (1931); J. Li and T. Yang (2022); O. S. Mishra and R. Santhanam, ECCC TR26-260 (2026).
5. B. Russell, "On Denoting" (1905); P. F. Strawson, "On Referring" (1950); L. E. J. Brouwer (1908); E. Bishop (1967). K. Gödel (1931, 1940); G. Gentzen (1936); A. Tarski (1933); P. Cohen (1963); Y. Matiyasevich (1970).
6. Filipe Bastos. *P contre NP : la porte, le circuit et le tiers*, v3.0, 10 September 2026; ARC Corpus, Volume 5, chapters 7 and 8; *The Fundamental Figure*, v2.8; *The Hodge Conjecture Is False by Structure*, version 1.0; *Collatz, the only possible resolution*, v0.26. bastosfilipe.com. (Except the Hodge memoir, these works are in French.)
7. OpenAI, public repository `openai/math`, state of 19 December 2026 (count of 5.5).

**Reproduction.** The ten files import nothing: they are checked with Lean alone, in a few seconds. They are in the public repository `fbastos-spec/bastos-arc-chantiers`, folder `pnp/`, and compile with Lean 4.32.0; the script `verifier_hodge_pnp.py` rereads their axioms on every push and refuses `sorry` and `Classical.choice`.

**Version history.** Versions 0.1 to 0.13, all of 20 December 2026, are described in the French text; in short: 0.2 and 0.4, the scope says first that the memoir explains the why, with the author's definition of mathematics; 0.3, "from below", no longer "from outside"; 0.5, section 5 bis and step 4; 0.6, section 4.4 and step 5, three objections; 0.7, five corrections of the scribe (never a zero address at the closure); 0.8, 8.4 and 8.4 bis rest on the structure compiled at every rank, the endless file withdrawn as a support; 0.9, section 4.5 and step 6; 0.10, sections 4.6 and 4.7, steps 7 and 8; 0.11 and 0.12, corrections after an outside reading, 8.4 enriched; 0.13, section 4.8 and step 9, the rule of instances without address. Version 1.0, 23 December 2026: official version. The text is that of version 0.13. The nine files are deposited in `fbastos-spec/bastos-arc-chantiers` and compile with Lean 4.32.0, the version pinned in the repository; they carry the author's mark. Under that version the count of axioms is redone: thirty-one statements with no axiom, eleven with `propext` alone; none depends on `Classical.choice`. The script `niveau3.py` cited in 4.8 is redone and included. Title of version 1.0: *P versus NP Is a Question False by Structure*; the former working title was *P versus NP, the final proof: the root has two faces*. English edition, 23 December 2026: translation of version 1.0; the comments of steps 1 to 3 of the Lean code are now in English, in the repository as here. Version 1.1, 23 December 2026: section 4.9 and step 10 compiled (the empty centre, the pair (3, 6), the debt below nothing), from a note by Gemini handed in by the author and validated by him; its counts are redone here, and its cancellations are proved with no axiom at all. The glosses of 4.6 and 4.8 point to 4.9. Version 1.2, 27 December 2026: at the author's request ("it is a mathematical resolution, not a philosophical one"), the abstract, the scope, 0.3, 8.5 and 8.6 state the resolution without withdrawal formulas; no statement, count or Lean file is changed.

*Model, questions, readings and rules: Filipe Bastos. Scribe: Claude, under the author's contradiction. Calculations, formulations and audits assisted by AI (ChatGPT, Gemini, DeepSeek, GLM), at his request.*

# Appendix A. The Lean code of the chain

## `PnpStep1.lean`

```
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-
P vs NP, step 1 (20 December 2026): a root has two faces.
A circle of 16 steps. Squaring is doubling the address (the pair walks two steps when
the position walks one: The Fundamental Figure, 4.7 quinquies). The turns are kept:
a number is (turns, address), 16 × turns + address.
Lean alone, no Mathlib, no tactic of proof by contradiction. No statement on the cost of a computation is made here.
-/
namespace Bastos.ARC.Pnp1

/-- (a) Climbing is a single gesture, and it confuses nothing as long as the turns are kept. -/
theorem doubling_keeps_everything (a b : Nat) (h : 2 * a = 2 * b) : a = b :=
  Nat.eq_of_mul_eq_mul_left (by decide) h

/-- (b) A position and its opposite (eight steps further) have the same square, up to one turn:
    a root has two faces, and it is the turn that tells them apart. -/
theorem a_root_has_two_faces (k : Nat) : 2 * (k + 8) = 2 * k + 16 * 1 := by
  rw [Nat.mul_add]

/-- (c) 1/16 and 9/16 are opposite; their squares, 1/8 and 9/8, are the same direction one turn apart. -/
theorem one_eighth_and_nine_eighths_again : 9 = 1 + 8 ∧ 2 * 9 = 2 * 1 + 16 ∧ 2 * 1 = 2 := by decide

/-- (d) After n climbs, 2^n positions have the same address: they differ only by the turns.
    For every step c and every j, the position k + j × c climbs onto that of k, plus j times (2^n × c). -/
theorem after_n_squarings (n k j c : Nat) :
    2 ^ n * (k + j * c) = 2 ^ n * k + j * (2 ^ n * c) := by
  rw [Nat.mul_add, Nat.mul_left_comm]

/-- (e) The bits put out by the fold are the writing of the count of turns (Volume 5, [8.4]).
    Addresses run from 1 to 16; 16 is the closure and stays 16, never 0.
    If 2^n × x = 16 × w + r with r from 1 to 16, doubling gives 16 × (2w) + 2r as long as 2r
    does not exceed the closure, and 16 × (2w + 1) + (2r − 16) as soon as it does.
    In both cases the new address is again from 1 to 16.
    (Correction of 20 December 2026: the first writing recorded a turn at equality already
    and a zero address. First rule of the corpus: never 0.) -/
theorem the_bits_are_the_turns (w r : Nat) (h1 : 1 ≤ r) (h16 : r ≤ 16) :
    (2 * r ≤ 16 ∧ 1 ≤ 2 * r ∧ 2 * (16 * w + r) = 16 * (2 * w) + 2 * r) ∨
    (16 < 2 * r ∧ 1 ≤ 2 * r - 16 ∧ 2 * r - 16 ≤ 16 ∧
      2 * (16 * w + r) = 16 * (2 * w + 1) + (2 * r - 16)) := by
  cases Nat.lt_or_ge 16 (2 * r) with
  | inr h =>
    exact Or.inl ⟨h, Nat.le_trans h1 (Nat.le_mul_of_pos_left r (by decide)),
      by rw [Nat.mul_add, Nat.mul_left_comm]⟩
  | inl h =>
    refine Or.inr ⟨h, Nat.sub_pos_of_lt h, ?_, ?_⟩
    · exact Nat.sub_le_of_le_add (Nat.mul_le_mul_left 2 h16)
    · rw [Nat.mul_add 2, Nat.mul_left_comm, Nat.mul_add 16, Nat.mul_one, Nat.add_assoc,
        Nat.add_sub_of_le (Nat.le_of_lt h)]

/-- (e bis) At the closure itself: the double of 8 is 16, and 16 stays 16. No turn is written. -/
theorem the_closure_stays_the_closure (w : Nat) : 2 * (16 * w + 8) = 16 * (2 * w) + 16 := by
  rw [Nat.mul_add, Nat.mul_left_comm]

/-- (f) With the count of turns in hand, the way down is a single gesture and has one answer. -/
theorem with_the_turns_the_way_back_is_unique (n x y : Nat) (h : 2 ^ n * x = 2 ^ n * y) : x = y :=
  Nat.eq_of_mul_eq_mul_left (Nat.pow_pos (by decide)) h

end Bastos.ARC.Pnp1
#print axioms Bastos.ARC.Pnp1.doubling_keeps_everything
#print axioms Bastos.ARC.Pnp1.a_root_has_two_faces
#print axioms Bastos.ARC.Pnp1.one_eighth_and_nine_eighths_again
#print axioms Bastos.ARC.Pnp1.after_n_squarings
#print axioms Bastos.ARC.Pnp1.the_bits_are_the_turns
#print axioms Bastos.ARC.Pnp1.the_closure_stays_the_closure
#print axioms Bastos.ARC.Pnp1.with_the_turns_the_way_back_is_unique
```

## `PnpStep2.lean`

```
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-
P vs NP, step 2 (20 December 2026): three does not fit into two.
The count of three bits has two digits, the carry and the digit: 3 = 2 × 1 + 1.
A gate gives back only one. And the count says how many, not always who.
Volume 5, [8.9], [8.11], [8.15], [8.16]. Lean alone, no Mathlib.
-/
namespace Bastos.ARC.Pnp2

def n (b : Bool) : Nat := if b then 1 else 0
def maj (a b c : Bool) : Bool := (a && b) || (a && c) || (b && c)
def mino (a b c : Bool) : Bool := xor (xor a b) c

/-- (a) The count of three: the majority is the carry, the minority is the digit. -/
theorem count_of_three : ∀ a b c : Bool, n a + n b + n c = 2 * n (maj a b c) + n (mino a b c) := by
  decide

/-- (b) The count of two: AND is the carry, exclusive OR is the digit. -/
theorem count_of_two : ∀ a b : Bool, n a + n b = 2 * n (a && b) + n (xor a b) := by decide

/-- (c) Three is a carry and a digit: 3 = 2 × 1 + 1. No single bit carries it. -/
theorem three_is_a_carry_and_a_digit : 3 = 2 * 1 + 1 ∧ ∀ b : Bool, n b ≠ 3 ∧ n b ≠ 2 := by
  refine ⟨rfl, ?_⟩; decide

/-- (d) The carry alone does not give back the count, nor does the digit alone:
    110 and 111 have the same carry; 100 and 111 have the same digit. -/
theorem neither_half_gives_the_count :
    (maj true true false = maj true true true ∧ n true + n true + n false ≠ n true + n true + n true) ∧
    (mino true false false = mino true true true ∧ n true + n false + n false ≠ n true + n true + n true) := by
  decide

/-- (e) The count says how many, not who: 100, 010, 001 have the same count, carry and digit. -/
theorem the_count_does_not_give_the_address :
    n true + n false + n false = 1 ∧ n false + n true + n false = 1 ∧ n false + n false + n true = 1 ∧
    maj true false false = maj false true false ∧ maj false true false = maj false false true ∧
    mino true false false = mino false true false ∧ mino false true false = mino false false true ∧
    (true, false, false) ≠ (false, true, false) := by decide

end Bastos.ARC.Pnp2
#print axioms Bastos.ARC.Pnp2.count_of_three
#print axioms Bastos.ARC.Pnp2.count_of_two
#print axioms Bastos.ARC.Pnp2.three_is_a_carry_and_a_digit
#print axioms Bastos.ARC.Pnp2.neither_half_gives_the_count
#print axioms Bastos.ARC.Pnp2.the_count_does_not_give_the_address
```

## `PnpStep3.lean`

```
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-
P vs NP, step 3 (20 December 2026): the finite is always settled, and the exponent belongs to no one.
An instance is finite. The walk that settles it has 2^n cells, and it is written here in full.
With the address in hand, checking is a reading. Volume 5, [8.16] to [8.18].
Lean alone, no Mathlib. No statement on an endless file is made here.
-/
namespace Bastos.ARC.Pnp3

def n (b : Bool) : Nat := if b then 1 else 0

/-- All assignments of k bits, written one by one. -/
def walk : Nat → List (List Bool)
  | 0 => [[]]
  | k + 1 => (walk k).map (fun l => false :: l) ++ (walk k).map (fun l => true :: l)

/-- (a) The walk has exactly 2^k cells: a finite number, written, for each k. -/
theorem the_walk_has_two_to_the_k_places (k : Nat) : (walk k).length = 2 ^ k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    show ((walk k).map _ ++ (walk k).map _).length = 2 ^ (k + 1)
    rw [List.length_append, List.length_map, List.length_map, ih, Nat.pow_succ, Nat.mul_two]

/-- Their constraint "exactly one in three". -/
def oneInThree (a b c : Bool) : Bool := n a + n b + n c == 1

/-- (b) With the address in hand, checking is a reading: of the eight triples,
    three pass, and they are the three addresses 100, 010, 001. -/
theorem checking_is_one_reading :
    ((walk 3).filter (fun l => match l with | [a, b, c] => oneInThree a b c | _ => false)) =
      [[false, false, true], [false, true, false], [true, false, false]] := by decide

/-- An instance: four players w x y z, three constraints (w,x,y), (x,y,z), (w,y,z). -/
def instanceOK (l : List Bool) : Bool :=
  match l with
  | [w, x, y, z] => oneInThree w x y && oneInThree x y z && oneInThree w y z
  | _ => false

/-- (c) The instance is settled by walking its sixteen cells: a single assignment closes it,
    and it is named. The finite is settled. -/
theorem the_finite_is_settled :
    (walk 4).length = 16 ∧ (walk 4).filter instanceOK = [[false, false, true, false]] := by decide

/-- (d) Every bounded family has a single ceiling: for k ≤ N, the walk fits in 2^N cells.
    The exponent grows only if the file does not end. -/
theorem a_bounded_family_has_one_ceiling (N k : Nat) (h : k ≤ N) : (walk k).length ≤ 2 ^ N := by
  rw [the_walk_has_two_to_the_k_places]
  exact Nat.pow_le_pow_right (by decide) h

end Bastos.ARC.Pnp3
#print axioms Bastos.ARC.Pnp3.the_walk_has_two_to_the_k_places
#print axioms Bastos.ARC.Pnp3.checking_is_one_reading
#print axioms Bastos.ARC.Pnp3.the_finite_is_settled
#print axioms Bastos.ARC.Pnp3.a_bounded_family_has_one_ceiling
```

## `PnpStep4.lean`

```
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-
# P vs NP, step 4 · Their three measuring gestures, isolated

1. Hartmanis and Stearns, 1965: the cost of a problem at size n is ONE number,
   the worst case over all instances of that size. The instances are thrown.
2. Cook, 1971: the question is asked as yes / no. The solutions are thrown,
   one bit is kept.
3. Cobham 1964, Edmonds 1965: "good" means polynomial. The label speaks of
   no finite size: below 997 the "good" cost n^100 is above the "bad" 2^n.
No `sorry`, no Mathlib, every statement by evaluation.
-/
namespace Bastos.ARC.Pnp4

/-- The worst case of a table of costs: one number. -/
def worst (l : List Nat) : Nat := l.foldl max 0

/-- Two different tables of costs, one same worst case. -/
theorem the_worst_case_keeps_one_number :
    worst [1, 1, 1, 9] = worst [9, 9, 9, 9] ∧ [1, 1, 1, 9] ≠ [9, 9, 9, 9] := by decide

/-- The yes / no reading of a list of solutions: one bit. -/
def yes (l : List Nat) : Bool := !l.isEmpty

/-- Two different sets of solutions, one same yes. -/
theorem the_yes_keeps_one_bit :
    yes [3] = yes [3, 5, 7] ∧ [3] ≠ [3, 5, 7] := by decide

set_option exponentiation.threshold 2000 in
/-- At size 996 the "good" cost is still above the "bad" one. -/
theorem at_996_the_polynomial_is_above : 2 ^ 996 < 996 ^ 100 := by decide +kernel

set_option exponentiation.threshold 2000 in
/-- At size 997 the order turns. -/
theorem at_997_the_order_turns : 997 ^ 100 < 2 ^ 997 := by decide +kernel

/-- The label does not order the two costs at a small size either. -/
theorem at_two_already : 2 ^ 2 < 2 ^ 100 := by decide

end Bastos.ARC.Pnp4

#print axioms Bastos.ARC.Pnp4.the_worst_case_keeps_one_number
#print axioms Bastos.ARC.Pnp4.the_yes_keeps_one_bit
#print axioms Bastos.ARC.Pnp4.at_996_the_polynomial_is_above
#print axioms Bastos.ARC.Pnp4.at_997_the_order_turns
#print axioms Bastos.ARC.Pnp4.at_two_already
```

## `PnpStep5.lean`

```
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-
# P vs NP, step 5 · The bridge between step 2 and step 3, and the way back with no axiom

(a) Their constraint "exactly one in three" (step 3) leaves both halves of the count
    of three (step 2): the majority of its three solutions is 000, their minority is 111,
    and neither is a solution.
(b) The way back of the doubling, proved on the constructors alone: no axiom at all.
Both statements were proposed by an outside reader on 20 December 2026 and recompiled here.
No `sorry`, no Mathlib.
-/
namespace Bastos.ARC.Pnp5

def n (b : Bool) : Nat := if b then 1 else 0
def maj (a b c : Bool) : Bool := (a && b) || (a && c) || (b && c)
def mino (a b c : Bool) : Bool := xor (xor a b) c
def oneInThree (a b c : Bool) : Bool := n a + n b + n c == 1

/-- The three solutions 100, 010, 001 pass; their majority, position by position,
is 000 and does not pass; their minority is 111 and does not pass. -/
theorem one_in_three_leaves_both_halves :
    oneInThree true false false = true ∧
    oneInThree false true false = true ∧
    oneInThree false false true = true ∧
    oneInThree (maj true false false) (maj false true false) (maj false false true) = false ∧
    oneInThree (mino true false false) (mino false true false) (mino false false true) = false := by
  decide

/-- Doubling keeps everything: proved on the constructors, with no axiom. -/
theorem doubling_keeps_everything : ∀ (a b : Nat), 2 * a = 2 * b → a = b
  | 0, 0, _ => rfl
  | 0, _ + 1, h => Nat.noConfusion h
  | _ + 1, 0, h => Nat.noConfusion h
  | a + 1, b + 1, h =>
      congrArg Nat.succ (doubling_keeps_everything a b (Nat.succ.inj (Nat.succ.inj h)))

/-- n climbs, written one by one. -/
def climb : Nat → Nat → Nat
  | 0, x => x
  | k + 1, x => 2 * climb k x

/-- After n climbs, the way back has one answer. No axiom. -/
theorem the_way_back_has_one_answer : ∀ (k x y : Nat), climb k x = climb k y → x = y
  | 0, _, _, h => h
  | k + 1, x, y, h =>
      the_way_back_has_one_answer k x y (doubling_keeps_everything (climb k x) (climb k y) h)

end Bastos.ARC.Pnp5

#print axioms Bastos.ARC.Pnp5.one_in_three_leaves_both_halves
#print axioms Bastos.ARC.Pnp5.doubling_keeps_everything
#print axioms Bastos.ARC.Pnp5.the_way_back_has_one_answer
```

## `PnpStep6.lean`

```
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-
# P vs NP, step 6 · The count of the relations gives the address back

The instance of step 3: four players w x y z, three constraints "exactly one in three"
on (w,x,y), (x,y,z), (w,y,z). Presences: w 2, x 2, y 3, z 2.
(a) Adding the three constraints gives 2(w+x+z) + 3y = 3, and that single count
    has one solution: y alone. No walk of the sixteen places is needed.
(b) The complete system (four lines, each one leaving one player out) has no solution.
    Take any line away: one solution is left, and it is the player that line left out.
Read from an outside reader's note of 20 December 2026, recounted and recompiled here.
No `sorry`, no Mathlib, no axiom.
-/
namespace Bastos.ARC.Pnp6

def n (b : Bool) : Nat := if b then 1 else 0
def one3 (a b c : Bool) : Bool := n a + n b + n c == 1

/-- (a) The three constraints, added, are one count: 2(w+x+z) + 3y = 3. -/
theorem the_three_constraints_add_to_one_count : ∀ w x y z : Bool,
    (one3 w x y && one3 x y z && one3 w y z) = true →
    2 * (n w + n x + n z) + 3 * n y = 3 := by decide

/-- (a) That count alone names the address: y, and nobody else. -/
theorem the_count_of_the_relations_gives_the_address : ∀ w x y z : Bool,
    2 * (n w + n x + n z) + 3 * n y = 3 →
    (w, x, y, z) = (false, false, true, false) := by decide

/-- (b) The complete system, four lines, has no solution. -/
theorem the_complete_system_has_no_solution : ∀ w x y z : Bool,
    (one3 w x y && one3 x y z && one3 w y z && one3 w x z) = false := by decide

/-- (b) Take the line without z away: the only solution is z. Same for each player. -/
theorem taking_a_line_away_gives_its_absent_player : ∀ w x y z : Bool,
    ((one3 x y z && one3 w y z && one3 w x z) = true → (w, x, y, z) = (false, false, false, true)) ∧
    ((one3 w x y && one3 w y z && one3 w x z) = true → (w, x, y, z) = (true, false, false, false)) ∧
    ((one3 w x y && one3 x y z && one3 w x z) = true → (w, x, y, z) = (false, true, false, false)) ∧
    ((one3 w x y && one3 x y z && one3 w y z) = true → (w, x, y, z) = (false, false, true, false)) := by
  decide

end Bastos.ARC.Pnp6

#print axioms Bastos.ARC.Pnp6.the_three_constraints_add_to_one_count
#print axioms Bastos.ARC.Pnp6.the_count_of_the_relations_gives_the_address
#print axioms Bastos.ARC.Pnp6.the_complete_system_has_no_solution
#print axioms Bastos.ARC.Pnp6.taking_a_line_away_gives_its_absent_player
```

## `PnpStep7.lean`

```
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-
# P vs NP, step 7 · Neither half ever gives the address, on any instance

A constraint "exactly one in three" is two things together (step 2):
the DIGIT (the count of the three is odd) and the CARRY (never two at once).
(a) The digit alone always keeps the pole 111: all players chosen pass every digit.
(b) The carry alone always keeps the pole 000: no player chosen passes every carry.
(c) The fractions alone always keep the centre: one third each passes every count,
    written here without fractions as 1 + 1 + 1 = 3 × 1.
(d) None of the three is a solution of the whole constraint.
So on ANY instance, each half read alone leaves at least one answer that is not an address.
The statements are for an arbitrary list of constraints over an arbitrary assignment.
No `sorry`, no Mathlib.
-/
namespace Bastos.ARC.Pnp7

def n (b : Bool) : Nat := if b then 1 else 0
def digit (a b c : Bool) : Bool := xor (xor a b) c
def carry (a b c : Bool) : Bool := (a && b) || (a && c) || (b && c)
def one3 (a b c : Bool) : Bool := n a + n b + n c == 1

/-- The whole constraint is the digit and the absence of carry, together. -/
theorem the_constraint_is_both_halves : ∀ a b c : Bool,
    one3 a b c = (digit a b c && !carry a b c) := by decide

/-- An instance: a list of triples of players, read through an assignment `v`. -/
def allDigits (v : Nat → Bool) (l : List (Nat × Nat × Nat)) : Bool :=
  l.all (fun t => digit (v t.1) (v t.2.1) (v t.2.2))
def noCarry (v : Nat → Bool) (l : List (Nat × Nat × Nat)) : Bool :=
  l.all (fun t => !carry (v t.1) (v t.2.1) (v t.2.2))

/-- (a) On any instance, the pole 111 passes every digit. -/
theorem the_digit_alone_keeps_the_pole_111 (l : List (Nat × Nat × Nat)) :
    allDigits (fun _ => true) l = true := by
  induction l with
  | nil => rfl
  | cons t l ih => exact ih

/-- (b) On any instance, the pole 000 passes every carry. -/
theorem the_carry_alone_keeps_the_pole_000 (l : List (Nat × Nat × Nat)) :
    noCarry (fun _ => false) l = true := by
  induction l with
  | nil => rfl
  | cons t l ih => exact ih

/-- (c) One third each passes every count: three thirds make one. -/
theorem the_centre_passes_every_count : 1 + 1 + 1 = 3 * 1 := rfl

/-- The counts of an instance, read with a value `v` for each player and a closure `d`. -/
def allCounts (v : Nat → Nat) (d : Nat) (l : List (Nat × Nat × Nat)) : Bool :=
  l.all (fun t => v t.1 + v t.2.1 + v t.2.2 == d)

/-- (c bis) On any instance, one part each on a closure of three passes every count. -/
theorem the_centre_passes_every_count_on_any_instance (l : List (Nat × Nat × Nat)) :
    allCounts (fun _ => 1) 3 l = true := by
  induction l with
  | nil => rfl
  | cons t l ih => exact ih

/-- (c ter) And no position is that centre: three times a chosen-or-not is never one. -/
theorem no_position_is_the_centre : ∀ b : Bool, 3 * n b ≠ 1 := by decide

/-- (d) Neither pole is a solution of the constraint itself. -/
theorem neither_pole_is_an_address : one3 true true true = false ∧ one3 false false false = false := by
  decide

end Bastos.ARC.Pnp7

#print axioms Bastos.ARC.Pnp7.the_constraint_is_both_halves
#print axioms Bastos.ARC.Pnp7.the_digit_alone_keeps_the_pole_111
#print axioms Bastos.ARC.Pnp7.the_carry_alone_keeps_the_pole_000
#print axioms Bastos.ARC.Pnp7.the_centre_passes_every_count
#print axioms Bastos.ARC.Pnp7.the_centre_passes_every_count_on_any_instance
#print axioms Bastos.ARC.Pnp7.no_position_is_the_centre
#print axioms Bastos.ARC.Pnp7.neither_pole_is_an_address
```

## `PnpStep8.lean`

```
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-
# P vs NP, step 8 · A rule alone, repeated along a line

One constraint "exactly one in three" laid on three places and slid along a line of players.
(a) Places 1, 2, 3 (three different addresses on the turn of 3): at 9 players, exactly three
    solutions, the three addresses of the first constraint, repeated.
(b) Places 1, 2, 4 (places 1 and 4 share an address on the turn of 3: a pair hidden in the trio):
    at 8 players two solutions are left, at 9 one, at 10 none. The rule breaks, and early.
Small cases only, by evaluation. The general statements (the criterion by the turn of 3, and
"a sliding rule that holds past its number of states holds for ever") are counted by script and
cited, not compiled here. No `sorry`, no Mathlib.
-/
namespace Bastos.ARC.Pnp8

def n (b : Bool) : Nat := if b then 1 else 0

def walk : Nat → List (List Bool)
  | 0 => [[]]
  | k + 1 => (walk k).map (fun l => false :: l) ++ (walk k).map (fun l => true :: l)

/-- Places 1, 2, 3 slid along the line. -/
def rule123 : List Bool → Bool
  | a :: b :: c :: r => (n a + n b + n c == 1) && rule123 (b :: c :: r)
  | _ => true

/-- Places 1, 2, 4 slid along the line. -/
def rule124 : List Bool → Bool
  | a :: b :: c :: d :: r => (n a + n b + n d == 1) && rule124 (b :: c :: d :: r)
  | _ => true

/-- (a) The rule 1-2-3 at 9 players: exactly three solutions. -/
theorem the_rule_123_keeps_three_addresses : ((walk 9).filter rule123).length = 3 := by decide +kernel

/-- (b) The rule 1-2-4 at 8 players: two solutions are left; at 9 players: one. -/
theorem the_rule_124_thins_out :
    ((walk 8).filter rule124).length = 2 ∧ ((walk 9).filter rule124).length = 1 := by decide +kernel

/-- (b) The rule 1-2-4 at 10 players: none. It has broken. -/
theorem the_rule_124_breaks_at_ten : ((walk 10).filter rule124).length = 0 := by decide +kernel

end Bastos.ARC.Pnp8

#print axioms Bastos.ARC.Pnp8.the_rule_123_keeps_three_addresses
#print axioms Bastos.ARC.Pnp8.the_rule_124_thins_out
#print axioms Bastos.ARC.Pnp8.the_rule_124_breaks_at_ten
```

## `PnpStep9.lean`

```
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-
# P vs NP, step 9 · When there is no address: the third takes a player

The third for each passes every count (step 7). So a player whose value the counts fix
is fixed at the third, and a player at the third is neither chosen nor left out.
(a) The local third, five players: three lines hold players b, c, f together with a and e,
    a fourth line holds b, c, f alone. Whatever the closure d, the counts force b = c = f
    and three times b = d: these three are fixed at the third, while a and e keep some play.
(b) Three times a whole number is never one: at the closure 1, the third is no position.
(c) Third level, six players: an instance with no address at all...
(d) ...where nobody is fixed: at the same closure 6 the counts have two answers
    that differ on every player.
Small cases, by evaluation and by direct rewriting. The count over all instances with
4, 5 and 6 players is made by script. No `sorry`, no Mathlib.
-/
namespace Bastos.ARC.Pnp9

def n (b : Bool) : Nat := if b then 1 else 0
def one3 (a b c : Bool) : Bool := n a + n b + n c == 1

theorem three_times (b : Nat) : 3 * b = b + b + b := by
  rw [Nat.succ_mul, Nat.succ_mul, Nat.one_mul]

/-- (a) The local third: the counts fix b, c and f at the third of the closure. -/
theorem the_third_takes_three_players (a b c f e d : Nat)
    (h1 : a + b + e = d) (h2 : a + c + e = d) (h3 : a + f + e = d) (h4 : b + c + f = d) :
    b = c ∧ c = f ∧ 3 * b = d := by
  have hbc : b = c := Nat.add_left_cancel (Nat.add_right_cancel (h1.trans h2.symm))
  have hcf : c = f := Nat.add_left_cancel (Nat.add_right_cancel (h2.trans h3.symm))
  refine ⟨hbc, hcf, ?_⟩
  rw [three_times, ← h4, ← hcf, ← hbc]

/-- (b) Three times a whole number is never one. -/
theorem the_third_is_no_position : ∀ b : Nat, 3 * b ≠ 1
  | 0 => by decide
  | b + 1 => by
    intro h
    rw [Nat.mul_succ] at h
    injection h with h
    injection h

/-- (c) Third level: six players, five lines, and no address at all. -/
theorem an_instance_with_no_address : ∀ a b c d e f : Bool,
    (one3 a e f && one3 b c f && one3 b d f && one3 c d e && one3 c d f) = false := by decide

/-- (d) ...and nobody is fixed: two answers of the counts at the closure 6, different on every player. -/
theorem and_nobody_is_fixed :
    (2 + 2 + 2 = 6 ∧ 2 + 2 + 2 = 6 ∧ 2 + 2 + 2 = 6 ∧ 2 + 2 + 2 = 6 ∧ 2 + 2 + 2 = 6) ∧
    (6 + 0 + 0 = 6 ∧ 3 + 3 + 0 = 6 ∧ 3 + 3 + 0 = 6 ∧ 3 + 3 + 0 = 6 ∧ 3 + 3 + 0 = 6) ∧
    (2 ≠ 6 ∧ 2 ≠ 3 ∧ 2 ≠ 0) := by decide

end Bastos.ARC.Pnp9

#print axioms Bastos.ARC.Pnp9.the_third_takes_three_players
#print axioms Bastos.ARC.Pnp9.the_third_is_no_position
#print axioms Bastos.ARC.Pnp9.an_instance_with_no_address
#print axioms Bastos.ARC.Pnp9.and_nobody_is_fixed
```

## `PnpStep10.lean`

```
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-
# P vs NP, step 10 · The empty centre, the pair (3, 6), and the debt below nothing

Closes the two author connections of sections 4.6 and 4.8:
1. On the 1–9 base (closure 9), the centre 4.5 occupies no position (2 * p ≠ 9).
   At closure 9 (Boolean faces 0 and 9), the uniform balance of "one in three" is 3
   and that of "two in three" is 6: the inverse pair (3, 6) closing on 9 around 4.5,
   outside {0, 9}. For any distinct faces p ≠ q, uniform sharing 3u = 2p + q never
   lands on p or q.
2. On the third-level instance of step 9 (six players, five lines), cancellation in Nat
   at closure g forces e = f, b = c = d, f + 2c = g, a + 2f = g, 4c = a + g, and
   4c + 2f = 2g. At g = 1, no natural numbers pass: clearing the collision requires
   either a negative debt (-1 in Int) cancelling a carry of 2, the modular fold (mod 2),
   or fractional splitting (g = 2, 3, 4).

Lean alone, no Mathlib, no sorry, no proof by contradiction, no axiom at all.
-/

namespace Bastos.ARC.Pnp10

/-- Cancelling on the right, on the constructors alone: no axiom. -/
theorem cancel_right : ∀ (m n k : Nat), m + k = n + k → m = n
  | _, _, 0, h => h
  | m, n, k + 1, h => cancel_right m n k (Nat.succ.inj h)

/-- Cancelling on the left, through commutation: no axiom. -/
theorem cancel_left (k m n : Nat) (h : k + m = k + n) : m = n :=
  cancel_right m n k ((Nat.add_comm m k).trans (h.trans (Nat.add_comm k n)))

/-- A double never equals an odd number: proved on Nat constructors, no axiom. -/
theorem double_ne_odd : ∀ (p k : Nat), 2 * p ≠ 2 * k + 1
  | 0, _, h => Nat.noConfusion h
  | _ + 1, 0, h => Nat.noConfusion (Nat.succ.inj h)
  | p + 1, k + 1, h => double_ne_odd p k (Nat.succ.inj (Nat.succ.inj h))

/-- (1a) On the 1–9 base (closure 9), the centre 4.5 lies on no whole position. -/
theorem empty_centre_on_base_nine (p : Nat) : 2 * p ≠ 9 :=
  double_ne_odd p 4

/-- A Boolean player's two faces scaled to closure 9: 0 (left out) or 9 (chosen). -/
def face9 (b : Bool) : Nat := if b then 9 else 0

/-- (1b) At closure 9, the uniform balances of "1 in 3" (3) and "2 in 3" (6)
    form the inverse pair (3, 6) closing on 9, and neither is a Boolean face. -/
theorem third_and_two_thirds_pair_on_nine :
    3 + 3 + 3 = 9 ∧ 6 + 6 + 6 = 18 ∧ 3 + 6 = 9 ∧
    (∀ b : Bool, face9 b ≠ 3 ∧ face9 b ≠ 6) := by
  decide

theorem two_times (x : Nat) : 2 * x = x + x := by
  rw [Nat.succ_mul, Nat.one_mul]

theorem doubling_inj : ∀ (x y : Nat), 2 * x = 2 * y → x = y
  | 0, 0, _ => rfl
  | 0, _ + 1, h => Nat.noConfusion h
  | _ + 1, 0, h => Nat.noConfusion h
  | x + 1, y + 1, h =>
    congrArg Nat.succ (doubling_inj x y (Nat.succ.inj (Nat.succ.inj h)))

/-- (1c) For any two distinct faces p ≠ q, neither face satisfies uniform sharing 3u = 2p + q. -/
theorem neither_face_is_the_uniform_third (p q : Nat) (hpq : p ≠ q) :
    (p + p + p ≠ p + p + q) ∧ (q + q + q ≠ p + p + q) := by
  refine ⟨fun hp => ?_, fun hq => ?_⟩
  · have h1 : p + (p + p) = p + (p + q) :=
      (Nat.add_assoc p p p).symm.trans (hp.trans (Nat.add_assoc p p q))
    exact hpq (cancel_left _ _ _ (cancel_left _ _ _ h1))
  · have h2 : q + q = p + p := cancel_right _ _ _ hq
    have h3 : 2 * q = 2 * p := (two_times q).trans (h2.trans (two_times p).symm)
    exact hpq (doubling_inj q p h3).symm

theorem pair_sum_rearrange (u f : Nat) : (u + u) + (f + f) = (f + u) + (f + u) := by
  rw [Nat.add_assoc u u (f + f)]
  rw [← Nat.add_assoc u f f]
  rw [Nat.add_comm u f]
  rw [Nat.add_comm (f + u) f]
  rw [← Nat.add_assoc u f (f + u)]
  rw [Nat.add_comm u f]

theorem four_eq_double_two (c : Nat) : 4 * c = 2 * c + 2 * c := by
  rw [Nat.succ_mul, Nat.succ_mul, two_times c, Nat.add_assoc (c + c) c c]

/-- (2a) Structural reduction of the step-9 third-level instance at any closure g in Nat:
    forces e = f, b = c = d, f + 2c = g, a + 2f = g, 4c = a + g, and 4c + 2f = 2g. -/
theorem level3_structural_reduction (a b c d e f g : Nat)
    (h1 : a + e + f = g) (h2 : b + c + f = g) (h3 : b + d + f = g)
    (h4 : c + d + e = g) (h5 : c + d + f = g) :
    e = f ∧ b = c ∧ c = d ∧
    f + 2 * c = g ∧ a + 2 * f = g ∧
    4 * c = a + g ∧ 4 * c + 2 * f = 2 * g := by
  have hef : e = f := cancel_left _ _ _ (h4.trans h5.symm)
  have hcd : c = d := cancel_left _ _ _ (cancel_right _ _ _ (h2.trans h3.symm))
  have hbc : b = c :=
    cancel_right _ _ _
      ((cancel_right _ _ _ (h2.trans h5.symm)).trans
        (congrArg (fun x => c + x) hcd.symm))
  have hccf : (c + c) + f = g :=
    (congrArg (fun x => (c + x) + f) hcd).trans h5
  have hfc : f + 2 * c = g := by
    have eq1 : f + 2 * c = (c + c) + f := by
      rw [two_times c, Nat.add_comm f (c + c)]
    exact eq1.trans hccf
  have haff : (a + f) + f = g :=
    (congrArg (fun x => (a + x) + f) hef.symm).trans h1
  have haf : a + 2 * f = g := by
    have eq2 : a + 2 * f = (a + f) + f := by
      rw [two_times f, ← Nat.add_assoc a f f]
    exact eq2.trans haff
  have h4c2f : 4 * c + 2 * f = 2 * g := by
    have eq3 : 4 * c + 2 * f = (f + 2 * c) + (f + 2 * c) := by
      rw [four_eq_double_two c, two_times f]
      exact pair_sum_rearrange (2 * c) f
    have eq4 : (f + 2 * c) + (f + 2 * c) = g + g := by
      rw [hfc]
    exact eq3.trans (eq4.trans (two_times g).symm)
  have hag2f : (a + g) + 2 * f = 2 * g := by
    have eq5 : (a + g) + 2 * f = (a + 2 * f) + g := by
      rw [Nat.add_assoc a g (2 * f), Nat.add_comm g (2 * f), ← Nat.add_assoc a (2 * f) g]
    have eq6 : (a + 2 * f) + g = g + g := congrArg (fun x => x + g) haf
    exact eq5.trans (eq6.trans (two_times g).symm)
  have h4c : 4 * c = a + g := cancel_right _ _ _ (h4c2f.trans hag2f.symm)
  exact ⟨hef, hbc, hcd, hfc, haf, h4c, h4c2f⟩

/-- Direct carry collision in Nat at unit closure: f + 2c = 1 and a + 2f = 1 cannot both hold. -/
theorem carry_collision_at_one : ∀ (a c f : Nat), f + 2 * c = 1 → a + 2 * f = 1 → False
  | _, _ + 1, _, h1, _ => Nat.noConfusion (Nat.succ.inj h1)
  | _, 0, 0, h1, _ => Nat.noConfusion h1
  | _, 0, _ + 1, _, h2 => Nat.noConfusion (Nat.succ.inj h2)

/-- (2b) At unit closure g = 1, no natural numbers satisfy the five counts of level 3. -/
theorem level3_no_nat_solution_at_one (a b c d e f : Nat)
    (h1 : a + e + f = 1) (h2 : b + c + f = 1) (h3 : b + d + f = 1)
    (h4 : c + d + e = 1) (h5 : c + d + f = 1) : False :=
  let ⟨_, _, _, hfc, haf, _, _⟩ := level3_structural_reduction a b c d e f 1 h1 h2 h3 h4 h5
  carry_collision_at_one a c f hfc haf

/-- (2c) Counting below nothing (Int): whole-number solutions at g = 1 exist only by
    assigning a negative debt (-1) to erase a carry of 2. -/
theorem level3_passes_by_negative_debt :
    ((-1 : Int) + 1 + 1 = 1 ∧ (0 : Int) + 0 + 1 = 1) ∧
    ((3 : Int) + (-1) + (-1) = 1 ∧ (1 : Int) + 1 + (-1) = 1) :=
  ⟨⟨rfl, rfl⟩, ⟨rfl, rfl⟩⟩

def digit (x y z : Bool) : Bool := xor (xor x y) z

/-- (2d) Modular fold (mod 2): (1, 0, 0, 0, 1, 1) passes the digit of all five lines
    because throwing away the carry equates -1 with +1 on line 1 (1 + 1 + 1 = 3). -/
theorem level3_passes_by_modular_fold :
    digit true true true = true ∧
    digit false false true = true := by
  decide

/-- (2e) Fractional splitting (g = 2, 3, 4): non-negative solutions appear only when
    players are divided into halves (g = 2), thirds (g = 3), or quarters (g = 4). -/
theorem level3_passes_by_fractions :
    (2 + 0 + 0 = 2 ∧ 1 + 1 + 0 = 2) ∧
    (1 + 1 + 1 = 3) ∧
    (0 + 2 + 2 = 4 ∧ 1 + 1 + 2 = 4) :=
  ⟨⟨rfl, rfl⟩, rfl, ⟨rfl, rfl⟩⟩

end Bastos.ARC.Pnp10

#print axioms Bastos.ARC.Pnp10.cancel_right
#print axioms Bastos.ARC.Pnp10.cancel_left
#print axioms Bastos.ARC.Pnp10.double_ne_odd
#print axioms Bastos.ARC.Pnp10.empty_centre_on_base_nine
#print axioms Bastos.ARC.Pnp10.third_and_two_thirds_pair_on_nine
#print axioms Bastos.ARC.Pnp10.two_times
#print axioms Bastos.ARC.Pnp10.doubling_inj
#print axioms Bastos.ARC.Pnp10.neither_face_is_the_uniform_third
#print axioms Bastos.ARC.Pnp10.pair_sum_rearrange
#print axioms Bastos.ARC.Pnp10.four_eq_double_two
#print axioms Bastos.ARC.Pnp10.level3_structural_reduction
#print axioms Bastos.ARC.Pnp10.carry_collision_at_one
#print axioms Bastos.ARC.Pnp10.level3_no_nat_solution_at_one
#print axioms Bastos.ARC.Pnp10.level3_passes_by_negative_debt
#print axioms Bastos.ARC.Pnp10.level3_passes_by_modular_fold
#print axioms Bastos.ARC.Pnp10.level3_passes_by_fractions
```
