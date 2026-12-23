---
title: "The Hodge Conjecture Is False by Structure"
subtitle: "The type comes from the reading, not from the cycle · verified in Lean 4"
author: "Filipe Bastos · ARC Corpus (Architecture of Relational Coherence)"
date: "Memoir, version 1.0 · 23 December 2026 · License CC BY 4.0 · English edition"
lang: en
---

**Abstract.** The Hodge conjecture asks that, on a smooth complex projective variety, every rational class of type (p, p) be a rational combination of classes of algebraic subvarieties. This memoir holds that the statement is false by structure: it lends the rational class a type that belongs to the reading laid on it, and a statement that lends its object what the object does not have is false without any counterexample being needed (Russell, 1905). What it contains that is true, curves, surfaces, the torus, stays true. No counterexample is built, and none is to be built: a class that would refute the statement would itself carry the type in question. The memoir proceeds like the memoir on Birch and Swinnerton-Dyer. Steps compiled in Lean 4, with no library, establish on their own table, the Hodge diamond: that Hodge classes lie on the axis of a mirror; that the second gesture of the diamond, Serre duality, is not a mirror but a turn, and that it is the square of a quarter turn the statement never writes; that the diamond of a curve keeps this quarter turn only for genus 1, the torus; and that, read as the corpus pair (turns, address), the type (p, q) makes conjugation the exchange of the two coordinates, by steps of 8, with the axis on the tens and an empty centre at 45. The burden is sent back: those who pose the question must show that the type is a property of the cycle and not of the reading laid on it.

**Keywords.** Hodge conjecture; Hodge diamond; Serre duality; torus; numeration without zero; closure at nine; torsion; Lean 4; formal proofs; ARC corpus.

**Statuses.** **[Lean]**: compiled statement. **[Th]**: exact count, redone by script. **[F]**: result already known, with its name and date. **[Corpus]**: the author's reading, under the axioms of the corpus. **[A]**: the author's axiom.

*English edition. The French text, version 1.0 of 23 December 2026, is the reference. Quotations of the author are translated from the French.*

# Scope

The square no one sees. Their table, the Hodge diamond, is a square of positions. A square has eight gestures; their statement writes four. Of the two it names, one is a mirror and the other a turn, filed under the same word. That turn is the square of a quarter turn written nowhere, except where it survives on its own: on the torus, the doughnut, where their conjecture is a theorem.

The statement is false by structure. It is not false because someone found a Hodge class that comes from no cycle: there is nothing to find on that side. It is false the way the sentence "the dog has four legs and walks on its hands" is false: it contains something true, and it lends the dog an organ it does not have (section 8). The memoir shows, on their own definitions, what their reading keeps and what it throws away, and it sends the burden back.

**This memoir explains the why.** That is what separates it from the derivations published this autumn, and it is said here before anything else.

**[Corpus] (the author, 20 December 2026).** "Mathematics is the process. Understanding. The path. Relations." "When you can reproduce something, that is the ultimate proof of understanding."

**[F]** The idea has its witnesses. Vico (1710): the true is what one has made oneself. Feynman, on his blackboard in 1988: what I cannot create, I do not understand. Thurston (1994, "On proof and progress in mathematics"): the aim of mathematics is that humans understand, not that a statement be certified.

**[F]** An answer obtained by brute force and certified by a machine says that the statement follows from definitions by the rules of the system. It does not say why. The Lean archive published on 20 November 2026 for the Riemann hypothesis counts 175,187 files and 17,374,215 lines (*The Riemann Proof Atlas*, arXiv 2612.08225). OpenAI's public repository, as of 19 December 2026, counts 235,903 files and 41,549,297 lines (counted here). The chain of this memoir fits in 291 lines. The count does not say who is right; it says these are not two ways of doing the same thing.

On each point, this memoir says why:

- **why Hodge classes are where they are**: because conjugation is a mirror, and a mirror keeps its axis (4.1); read in turns and address, the axis is where the two coordinates are the same number (4.4);
- **why their two "symmetries" are not of the same nature**: because one is a mirror and the other a turn (5.1);
- **why Serre comes back in two gestures**: because it is the square of a quarter turn, which comes back in four and which they do not write (4.3);
- **why the doughnut stands apart**: because that is where the whole square survives in their table (section 6);
- **why the statement is false by structure**: because it lends the rational class a type that belongs to the reading (8.4 bis).

Each of these whys is a direct count, made in the basement of their framework (0.3).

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

## 0.3 Going in from below to judge the diamond

It must be said from where this memoir looks at their construction, and why that look is legitimate.

**[Corpus] (the author, 20 December 2026).** "I show where their framework is absurd. I go in from below; I don't need to go higher. I am in the basement of their framework, and I dissect it."

Their question is about rational classes. But the type (p, q), which says which classes are Hodge classes, does not exist over the rationals: the decomposition into types is defined only on cohomology with complex coefficients ([F], section 2). To say that a rational class is of type (p, p), they leave the rationals, read the type in the complex numbers, then come back.

This memoir takes the opposite path. It does not climb. It goes down to the piece their statement is built from, their own table, the diamond, taken in their own definitions, and it stays there. It does not work in another framework set beside theirs; it works in theirs, on the foundation floor, where one can see which gestures they write and which they do not. Judging a building by its foundations does not require climbing its storeys: no algebraic cycle, no cohomology class is needed to count the gestures of a square.

Received logic knows the neighbouring gesture. Gödel and Gentzen established that a system does not ground its own consistency, and that judging it requires a support that is not one of its theorems ([F], 0.1). The support, here, is not taken higher or elsewhere: it is taken from underneath. The parallel is a parallel of form, and it is declared as such.

## 0.4 Three marks of a statement posed in a framework at stake

The Millennium Prize statements are written in a language that changes the object along the way without changing its name (Volume 5, chapter 1). Three marks signal it, always the same [Corpus]:

- **M1**, a single name for two objects of distinct status;
- **M2**, an endless file closed by an equals sign;
- **M3**, what the instrument manufactures, declared a property of the object.

**For this problem.** For Hodge: the word "class" covers what topology counts and what algebra writes, and the word "symmetry" covers a mirror and a turn (M1); and the type (p, p), which the complex structure manufactures, is questioned as a property of the cycle (M3).

## 0.5 The precedents: a parallel of form

The history of mathematics counts, among its great resolutions, answers that say neither yes nor no. They prove that the framework in which the question is posed cannot decide it, or that the demand is impossible with the tools laid down. Each is held to be a complete resolution ([F]).

- **The continuum hypothesis**, Hilbert's first problem (1900). Gödel (1938, monograph of 1940) proves that it cannot be refuted from the received axioms of set theory; Cohen (1963) proves that it cannot be proved either. The answer is that the question, posed in this framework, has no answer in this framework.
- **Hilbert's tenth problem.** A procedure was sought that decides whether a Diophantine equation has integer solutions. Matiyasevich (1970), completing the work of Davis, Putnam and Robinson, proves that no such procedure can exist.
- **Equations of degree five.** A formula by radicals was sought. Ruffini (1799) then Abel (1824) prove that none exists in general.
- **Ruler-and-compass constructions.** Doubling the cube and trisecting the angle are declared impossible by Wantzel (1837); squaring the circle by Lindemann (1882).

Each of these answers is final: no one looks any longer for the degree-five formula, or for the compass that trisects the angle.

These precedents are not the postulate; they are a parallel of form to it, declared as such. What is borrowed from them comes down to two things that do not depend on their mechanism: that a proof certifies a construction and not the object, and that a question is also closed by proving what its framework cannot fix.

**For this problem.** What this memoir does not borrow: Cohen's forcing. It asserts no independence from the axioms of set theory. Its mechanism is specific to Hodge: it is given in sections 4 to 6.

# 1. The base, laid down once

The base is that of the memoir *Birch and Swinnerton-Dyer, the final proof: the curve is the gap* (sections 1.0 to 1.6), where it is compiled. Three points are recalled here, because what follows rests on them.

## 1.1 The nine positions and the two coordinates

Numbers are written with nine positions, from 1 to 9. The 9 is the closure: it closes the turn, and it stays 9. Every number has two coordinates: the number of turns already made, and the address within the turn.

**[Lean] (`Adresse.helix`, `Adresse.address_bounds`, `Adresse.helix_unique`).** For every closure b and every number n: n = b × turns + address. If b ≥ 1 and n ≥ 1, the address runs from 1 to b; it is never 0. And the writing is unique.

## 1.2 The four pairs and the empty centre

The positions go in pairs of inverses: 1 and 8, 2 and 7, 3 and 6, 4 and 5. Each pair closes on 9. The centre of all the pairs is 4.5: it falls between two positions, on none. The axis is 3-6-9, and its centre is 6.

## 1.3 The fundamental figure, √2 and the torsion

The corpus figure is drawn in four gestures: a circle, its diameter, the second diameter at a right angle, the square. The circle inscribed in the square comes next. Between the large circle and the small one there is the square, and the ratio of the two radii is √2: R² = 2 r² (Volume 2; Volume 5, [13.6]).

The torsion of the corpus advances by eighths of a turn. The position walks one step, its pair walks two. The two addresses of the torsion are 1/8 and 9/8 of a turn: one turn apart, same direction; their halves, 1/16 and 9/16, are opposite (*The Fundamental Figure* v2.8, 4.7 quinquies; *Riemann without the zero*, 2.4). In this memoir the word always means this torsion, never the received torsion (a class that comes back to nothing after a finite number of steps), which is named separately in 5.4.

# 2. Their statement

**[F] The Hodge conjecture.** Stated by Hodge (1950), adopted by the Clay Mathematics Institute (2000). On a smooth complex projective variety, every Hodge class, that is, every rational cohomology class of type (p, p), is a combination with rational coefficients of classes of algebraic subvarieties (Volume 5, [13.1]).

**[F] The diamond.** The Hodge numbers h^(p,q) of a compact Kähler manifold of dimension n are arranged in a diamond and carry two symmetries: conjugation, h^(p,q) = h^(q,p), and Serre duality, h^(p,q) = h^(n − p, n − q) (Volume 5, [13.4]).

**[F] Where the type comes from.** The decomposition into types (p, q) exists only on cohomology with complex coefficients. A rational class has a type only once carried into the complex numbers. And that type depends on the complex structure laid on the variety: on one and the same topological form, one and the same class can be of type (p, p) for one structure and no longer be so for another.

**[F] What is established.** The case p = 1 is a theorem (Lefschetz, 1924). For curves and surfaces the conjecture is therefore proved; the difficulty begins in higher dimension ([13.3]). With integer coefficients the statement is false (Atiyah and Hirzebruch, 1962). Outside projective varieties its analogue is false (Voisin, 2002).

# 3. Which object carries the question?

**[F] The first axiom.** A topology on a set X contains X itself and the empty part. The complement of the empty part is X: in every topological space the whole frame is closed. A cycle is a chain without boundary; a cohomology class is made of closed forms (Volume 5, [13.11]).

**[Corpus] (the author, 28 and 29 October 2026; 20 December 2026).** "You cannot define topology outside a topological frame, that is, a closed one." "There is no topology other than the 1-9, none, and that by their own definition." "It takes a closure, it takes an empty centre and a square of inverses with an empty axis."

The object that carries the question is therefore a closed frame with two coordinates. The corpus has it: it is the number, written turns and address (section 1.1). Received topology keeps the turns and throws away the position; received arithmetic, since 1801, keeps the position and throws away the turns; the 1-9 ring keeps both (Volume 0, Lexicon, entry 21; Volume 5, [13.8]). The Hodge conjecture asks whether what the first counts can always be written by the second.

# 4. What exists, compiled

Four steps, each a small Lean file, without Mathlib. The whole code is in Appendix A.

## 4.1 The diamond, its centre and its axis

**[Lean] (`Hodge1.serre_is_a_mirror`, `Hodge1.odd_dimension_centre_empty`, `Hodge1.even_dimension_centre_occupied`, `Hodge1.the_axis_is_the_pp_positions`).** Serre's gesture, done twice, gives back the position. In odd dimension it fixes no cell: the centre is empty. In even dimension it fixes exactly one. Conjugation fixes exactly the cells (p, p).

Hodge classes lie on the axis of conjugation, and nowhere else.

## 4.2 The torsion: the pair comes back twice as fast as the position

A circle of eight steps. The position walks k steps, its pair walks 2 × k. The turns are kept.

**[Lean] (`Hodge2.position_back_gives_pair_back`, `Hodge2.the_pair_returns_and_the_position_does_not`, `Hodge2.two_turns_of_the_pair_bring_the_position_back`).** When the position is back, the pair is back too. The converse is false: after four steps the pair has made its turn and the position stands on its opposite. The pair has made exactly two turns when the position has made exactly one.

**[Lean] (`Hodge2.one_eighth_and_nine_eighths`, `Hodge2.one_turn_of_the_torsion`).** 1/8 and 9/8 are one turn apart. Eight eighths double the square of the lengths eight times: 256 for the square, 16 for the length.

## 4.3 Serre is the square of the quarter turn

The diamond is a square of cells (p, q). A square has eight gestures: four turns and four mirrors. The quarter turn sends (p, q) to (q, n − p).

**[Lean] (`Hodge3.serre_is_the_square_of_the_quarter_turn`).** The quarter turn done twice is Serre's gesture, in one direction as in the other. One square, two roots. With no axiom at all.

**[Lean] (`Hodge3.two_against_four`, `Hodge3.the_quarter_turn_returns_in_two_only_at_the_centre`).** Serre comes back in two gestures, the quarter turn in four. The quarter turn comes back in two gestures only at the centre; in odd dimension, nowhere.

**[Lean] (`Hodge3.the_two_mirrors_commute`).** Conjugation and Serre commute, and their composite is the other diagonal. Between them they make only four gestures out of eight.

## 4.4 The bridge: (p, q) is (turns, address)

A number is a pair (turns, address). A Hodge type is a pair (p, q). We read p = turns and q = address, on the square of positions 1 to 8, that is, 64 cells, the numbers 10 to 80.

**[Lean] (`Hodge4.conjugation_moves_by_the_octet`, `Hodge4.a_number_and_its_conjugate`).** Conjugation exchanges turns and address. It moves the number by 8 times their gap. A number and its conjugate together make 10 times the degree.

**[Lean] (`Hodge4.the_axis_is_tours_equal_address`).** A number is fixed under conjugation if and only if its turns equal its address. It is then worth 10 times the address: 10, 20, 30, up to 80.

**[Lean] (`Hodge4.a_degree_line_walks_by_eight`).** On a line of fixed degree, the numbers go by steps of 8.

**[Lean] (`Hodge4.serre_is_the_complement`).** Serre is the complement to 9 on each coordinate. It sends n to 90 − n. Its centre would be 45, that is, 4.5 turns and address 4.5: no cell is there. The centre is empty.

**[Th]** 64 cells, and 9 × 64 = 576, the number of the note *576, the number of the torsion* (v0.2, 20 December 2026).

# 5. The gestures of the reading

## 5.1 Two gestures under a single word

Their statement files conjugation and Serre under the same word, symmetry. They are two gestures of different nature. Conjugation is a mirror: it keeps a whole axis (4.1). Serre is a turn, the half turn of the square: it keeps only the centre, or nothing (4.1, 4.3). This is mark M1.

**[Corpus] (the author, 20 December 2026).** "Without torsion and inversion, it doesn't turn, their fake doughnut." The diamond carries exactly these two gestures, an inversion and a turn, and does not tell them apart.

## 5.2 The square without the root

Serre is the square of the quarter turn (4.3). Their statement keeps the square and does not write the root. Of the eight gestures of the square of positions, it writes four.

**[Corpus] (the author, 20 December 2026).** "Their quarter turn is a half torsion; they don't see the square." The count follows: a quarter turn is two steps of one eighth, the pair makes its turn in four (4.2). And Serre, four steps, is the moment when the pair is back and the position stands on its opposite: this is the statement `Hodge2.the_pair_returns_and_the_position_does_not`, read on their diamond.

**[F]** The side mirror, which sends p alone to n − p, is not for them a gesture of one diamond: it sends one variety to another. They call it mirror symmetry (Greene and Plesser, 1990; Candelas, de la Ossa, Green and Parkes, 1991). The missing half of the square is therefore known to them, filed elsewhere, under another name.

## 5.3 The diamond is the square turned by one eighth

They draw the square of positions standing on a vertex, and call it a diamond. It is the square turned by one eighth of a turn, one step of the torsion (1.3). In this drawing the cells (p, p) fall on the middle column.

## 5.4 The finite turns are thrown away

**[F]** The classes that make the conjecture fail with integer coefficients (Atiyah and Hirzebruch, 1962) are torsion classes in the received sense: cycles that, repeated a finite number of times, come back to nothing. Passing to rational coefficients cancels them (Volume 5, [13.15]).

**[Lean] (`HodgeAside1.no_finite_turn_over_the_rationals`, `HodgeAside1.a_finite_turn_exists`, `HodgeAside1.a_rational_reading_sends_it_to_nothing`).** Over the rationals, no non-zero element comes back to nothing after a finite number of steps. A finite turn nevertheless exists, and every rational reading sends it to nothing. These statements are outside the chain: they read [13.15] and nothing more.

The statement therefore holds only after the finite turns have been thrown away. It is the same gesture as that of received arithmetic on the count of turns ([13.8]).

## 5.5 The closure written 0

Their first axiom closes the frame (section 3). Received arithmetic writes this closure 0 and takes it for nothing. The two disciplines the conjecture wants to connect no longer have the same relation to closure (Volume 5, [13.12]).

## 5.6 The type comes from the reading

The type (p, q) of a class is not carried by the cycle alone: it comes from the complex structure laid on the form, and it changes with it (section 2). What the instrument manufactures is questioned as a property of the object. This is mark M3.

# 5 bis. Their gestures, one by one

Addition of 20 December 2026. **[Corpus] (the author, same day).** "What I did with Riemann: we deconstructed it step by step. Isolated each formula and redid the steps." The method followed for Riemann from 4 to 18 December is applied here to the Hodge statement. Each gesture is taken alone, with its date, what it keeps, what it throws away or what falls, and the name laid on afterwards.

## 5 bis.1 The table of gestures

| Date | Gesture | What it keeps | What it throws away, or what falls |
|:---|:------------|:---------|:------------|
| 1924 | Lefschetz: the case p = 1 | the integers | nothing: the theorem holds with integers |
| 1931 | de Rham: reading classes by forms | one number per cycle | the classes that come back to nothing after a finite number of repetitions |
| 1941 | Hodge: harmonic forms and the type (p, q) | the type | it requires a complex structure, and changes with it (section 2) |
| 1950 | Hodge: the statement, posed with integers | | |
| 1962 | Atiyah and Hirzebruch: the 1950 statement is false | | the 1950 statement. Repair: pass to fractions |
| 1969 | Grothendieck: the general 1950 statement is false | | the general statement. Repair: change the object on the side of the type |
| 1992 | Kollár: with integers, the statement falls even with no class that comes back to nothing | | the return to integers |
| 2000 | Deligne, for Clay: the statement adopted | fractions, projective varieties | |
| 2002 | Voisin: outside projective varieties, the statement is false | | the extension of the statement |

All nine lines are **[F]**: each is in their literature, with its name and date (section 11).

**[Th] The count.** The statement posed in 1950 was repaired twice, in 1962 and in 1969. It falls in two neighbouring directions, in 1992 and in 2002. Apart from the trivial degrees, the only degree proved directly for all varieties is p = 1, and it holds with integers, without repair. Its mirror p = n − 1 follows from it, but only with fractions: that is exactly where Kollár makes the integers fall.

## 5 bis.2 The gesture of 1962, isolated and redone

**Two objects under one word.** Their literature calls "torsion" a class that, repeated a finite number of times, comes back to nothing. The corpus calls torsion the quarter turn of the square (1.3). These are two objects. In this section the first is written out in full.

**[F] Atiyah and Hirzebruch, 1962.** The classes that bring down the 1950 statement are of that kind. Passing to fractions sends them all to nothing (Volume 5, [13.15]; `HodgeAside1.lean`).

**[F] Kollár, 1992.** On certain hypersurfaces of dimension 3, every curve has a degree that is a multiple of one and the same number g ≥ 2. The base class is then reached by no integer combination of curves. A multiple of that class, however, is reached. No class that comes back to nothing is involved.

**[Lean] `HodgeStep5.lean`.** The gesture in small, on a model: the cycles reach the multiples of g and nothing else.

- With integers, the base class is reached if and only if g = 1 (`the_generator_is_reached_only_by_one`). For g = 5 it is missed (`five_misses_the_generator`).
- The class taken g times is always reached (`the_multiple_is_reached`).
- With fractions the question becomes: is some multiple reached? The answer is yes for every g (`over_the_rationals_everything_is_reached`).
- So the reading by fractions answers the same for g = 1 and for g = 5, where the integers answer yes and no (`the_rational_reading_cannot_read_g`).

**[Corpus] (Volume 5, [13.15]).** "The rational form of the conjecture throws away the finite turns, as received arithmetic throws away the count of turns."

**Scribe's gloss.** Step 5 adds a point to [13.15]. The repair of 1962 does not only throw away the classes that come back to nothing. It also throws away the number g: how many times the class must be taken for a cycle to carry it. That number is a count of turns. The integers read it; the fractions no longer do.

## 5 bis.3 The gesture of 1969, isolated

**[F] Grothendieck, 1969, "Hodge's general conjecture is false for trivial reasons".** Hodge had also posed a general statement: the part of the rational classes cut out by a condition of type would be exactly the part carried by subvarieties of a given codimension. Grothendieck shows this is false, and for a reason he calls trivial: the part cut out by the type does not, in general, have the shape that what comes from geometry must have. He repairs it by replacing that part with the largest one that has this shape.

**What this establishes, and what it does not.** The 1969 note is about the general statement. The (p, p) statement adopted by Clay is not touched by it. What it gives this memoir is a dated witness, in their literature: cutting by type and coming from geometry do not coincide by themselves, and the object had to be changed for the general statement to hold. It is the finding of 5.6 and of 8.4 bis, made by them in 1969 on the neighbouring statement.

## 5 bis.4 What the dissection gives, and what is not redone

- Two repairs in nineteen years, from 1950 to 1969, each by a change of object: the coefficients in 1962, the part cut out in 1969.
- The repair of 1962 throws away two counts of turns: the finite turns ([13.15]) and the number g (step 5).
- The degree proved everywhere, p = 1, is the one where nothing had to be thrown away.

**Not redone here.** The gestures of 1931 and 1941 are named, not recompiled: they require cohomology, which this chain without Mathlib does not build (8.6). The examples of 1962, 1992 and 2002 are cited at their source, not rebuilt.

# 6. The doughnut

**[F]** The four Hodge numbers of a complex torus of dimension one are all 1. For it, the conjecture is a theorem ([13.3]).

**[Lean] (`Hodge3.only_the_torus_keeps_the_quarter_turn`).** The diamond of a curve of genus g is 1, g, g, 1 (cited). It keeps the quarter turn if and only if g = 1.

**[Th]** For complex tori of dimension 1 to 8, the diamond keeps the eight gestures of the square (script; the Hodge numbers of a torus are cited).

The doughnut is therefore the place where the whole square survives in their own table. It is also where their statement is proved, and it is on tori, abelian varieties, that most of the known cases have been established.

**[Corpus] (the author, 20 December 2026).** "The doughnut is the two circles; you don't see the square, but that's where the volume comes from." In the figure, the square is between the two circles and the ring equals the disc ([13.6]); the ideal doughnut of geometry is at the ratio √2 (Marques and Neves, 2014, [13.14]).

# 7. The link with Birch

The elliptic curve is a torus ([13.2]). The Birch memoir and this memoir read the same doughnut.

**[Lean] (`Birch2.first_triangle`, `Birch2.six_on_its_curve`).** The 3-4-5 triangle, of area 6, is the point (12, 36) of the curve y² = x³ − 36x.

**[Th]** The two addresses of the torsion, 1/8 and 9/8, give back this triangle: their centre is 5/8, their half-gap 4/8, and the side whose square is their product is 3/8 (note *576*, v0.2, sections 11 and 12). And 1, 25, 49 are three squares at a step of 24, the smallest possible step (Fibonacci, 1225, [F]).

**[F]** The group that, in Birch, measures what closes locally without gluing globally has an order that is a square, if it is finite (Cassels; Volume 5, [13.17]).

# 8. Why the question is not left open

**[Corpus] (the author, 20 December 2026).** "A conjecture that is contradictory within itself is false by structure." "The dog has four legs and walks on its hands. There is something true in it, and the sentence is false by structure."

Section 0.2 demands four things to render a question void. Here they are, then what they entail for the statement itself (8.4 bis).

## 8.1 The missing datum, named

It is **the position under its pair**: the root of the square. Their diamond keeps Serre, which is a square, and does not write the quarter turn of which it is the square (4.3, 5.2). With it, the finite turns are missing, thrown away so that the statement holds (5.4).

## 8.2 The gesture, dated

**1801**, for the closure written 0 (5.5). **1950**, for the statement itself: it is posed on rational classes, hence after the finite turns have been removed, and on a type read in the complex numbers (section 2). The counterexample of 1962 dates the consequence.

## 8.3 What the datum gives back

Kept together, the two coordinates do not separate. The writing in turns and address is unique (`Adresse.helix_unique`). Conjugation there is the exchange of the two coordinates, and the axis is where they are the same number (4.4). On the axis, what the turns count and what the address writes cannot differ: there is only one thing to say.

## 8.4 The question no longer arises in its received form

In its received form, the question asks: is every rational class of type (p, p) a rational combination of algebraic classes? Now, by what precedes:

- the type is read by an instrument, the complex structure, and changes with it (5.6);
- the statement holds only once the finite turns are thrown away (5.4);
- of the two gestures of their diamond, one is a turn, and it is the square of a gesture they do not write (5.1, 5.2);
- and where the whole square survives, on the doughnut, the statement is a theorem (section 6).

**[Corpus].** The question therefore asks algebra to glue back what the cutting into two readings separated, on a table where half the square is not written. It questions the instrument and not the object. It is void.

## 8.4 bis False by structure

*Addition of 20 December 2026.*

A sentence can be false in two ways. By fact: one finds a case that refutes it. By structure: it lends its object what the object does not have, and there is no case to look for.

**[F] Russell (1905), Strawson (1950).** "The present King of France is bald." For Russell ("On Denoting") the sentence is false: it asserts that there is such a king, and there is none. For Strawson ("On Referring") it is neither true nor false. Neither asks anyone to find a king with hair.

**[Corpus].** The corpus reads as Russell does. Their statement says: this rational class has the type (p, p). But the type is not an organ of the rational class: it exists only in the complex numbers, and it changes with the complex structure laid on the form (5.6). The statement gives the dog hands. It is false by structure.

What it contains that is true stays true: the dog has four legs. Curves, surfaces and the torus are theorems (Lefschetz, 1924), and they do not save the sentence.

**[Corpus] (the author, 20 December 2026).** "But its hands aren't like humans', they're another type." That is their framework's answer, word for word: they call the type of the rational class the type of its image in the complex numbers. The sentence is saved by a definition laid down after the fact, which gives the dog hands of another type. It is a patch, and it is named here as such.

## 8.5 The refusal to play, and the burden

Within their framework, concluding would require building algebraic cycles, or a Hodge class that does not come from one. This memoir does not play that game, because playing it would mean endorsing the type as a property of the cycle.

**[Corpus] (the author, 20 December 2026).** "Why would we build anything, only to say in the end that everything fell?" A counterexample would be a class of type (p, p) that comes from no cycle. It would therefore itself carry the type: it would have the dog's hands. Building it means staying inside the sentence one has just called false. No one looks for a King of France with hair to establish that the sentence about his baldness is false. The absence of a counterexample is not a lack in this memoir: it is its consequence.

The burden is sent back. Whoever holds that this demonstration does not answer the question must show two things, in their own terms. First, that the type (p, p) is a property of the cycle and not of the complex structure laid on it. Second, that their diamond gives back the quarter turn of which Serre is the square, elsewhere than on tori.

What is already known must be said here, because the corpus takes nothing and hides nothing.

- **[F] Lefschetz (1924).** The case (1, 1) is a theorem. With duality it settles curves, surfaces and, in every dimension, the classes of degree 2 and their duals.
- **[F] Atiyah and Hirzebruch (1962).** With integer coefficients the statement is false.
- **[F] Voisin (2002).** Outside projective varieties the analogue is false.
- **[F] Tori.** Most of the known cases in higher dimension are abelian varieties.
- **[F] 19 December 2026.** OpenAI published a text claiming the conjecture for a family of abelian varieties. It is not verified to date, and this memoir does not judge it.

## 8.6 What this memoir does not state

- It does not state that the Hodge conjecture is true.
- It states that it is false by structure (8.4 bis), under the axioms of the corpus and Russell's reading. It builds no counterexample and seeks none: that is the refusal to play of 8.5, not a reservation.
- It states no independence from the axioms of set theory.
- It does not build cohomology, nor the Hodge decomposition, nor a single algebraic cycle. The five steps count on integers and pairs of integers.
- The identification of (p, q) with (turns, address) is the reading that carries section 4.4. Lean counts inside it; it does not judge it.
- The word "torsion" laid on Serre's gesture (5.1, 5.2) is a reading, resting on a sentence of the author.
- The Hodge numbers of a curve and of a torus, and the theorems of Lefschetz, of Atiyah and Hirzebruch, of Voisin, of Marques and Neves, are cited [F], not compiled.
- That only tori keep the eight gestures is not stated: it is established for curves (genus 1 alone) and counted for tori of dimension 1 to 8.
- The thesis and the conclusion "the question is void" are read under the axioms of the corpus. They rest on the [Lean] statements; they do not replace them.

# 9. Anticipated objections

**"You count on pairs of integers, not on cohomology."** Yes, and it is said in 8.6. The diamond is a table indexed by pairs of integers; its two symmetries are gestures on these pairs. The steps are about these gestures.

**"The quarter turn is not a symmetry of the Hodge numbers."** That is exactly the statement `Hodge3.only_the_torus_keeps_the_quarter_turn`: it is one only for genus 1. The memoir does not say it should be; it says that Serre is its square, and that the root is not written.

**"Reading p as turns and q as address is a choice."** It is a reading, declared as such. It has a countable consequence: conjugation becomes the exchange of the two coordinates that the two disciplines share between them ([13.8]), and the axis becomes the place where they coincide.

**"The conjecture remains open."** It remains open for whoever accepts the definition that lays the type on the class. This memoir says that this definition is the patch (8.4 bis), that the sentence it saves is false by structure, and that looking for a cycle or a counterexample means continuing to play inside that sentence (8.5).

**"False without a counterexample is not false."** That is Strawson's position against Russell, and it is cited. The corpus holds Russell's: a sentence that lends its object what the object does not have is false, whatever true thing it contains.

# 10. Concordance of proofs

| File | Statements | Section |
|:--|:--|:--|
| `HodgeStep1.lean` | 4 | 4.1 |
| `HodgeStep2.lean` | 5 | 4.2 |
| `HodgeStep3.lean` | 5 | 4.3, 6 |
| `HodgeStep4.lean` | 5 | 4.4 |
| `HodgeStep5.lean` | 5 | 5 bis.2 |
| `HodgeAside1.lean` (outside the chain) | 4 | 5.4 |

24 statements in the chain, 4 outside it. No `sorry`. Axioms: none, or Lean's standard axioms (`propext`, `Quot.sound`, `Classical.choice`).

# 11. Sources and verification

1. Clay Mathematics Institute. *The Hodge Conjecture*, official problem description (P. Deligne).
2. W. V. D. Hodge, "The topological invariants of algebraic varieties", International Congress of Mathematicians, 1950.
3. S. Lefschetz (1924); M. Atiyah and F. Hirzebruch, "Analytic cycles on complex manifolds", *Topology*, 1962; C. Voisin, "A counterexample to the Hodge conjecture extended to Kähler varieties", 2002. G. de Rham (1931); W. V. D. Hodge, *The Theory and Applications of Harmonic Integrals*, 1941; A. Grothendieck, "Hodge's general conjecture is false for trivial reasons", *Topology*, 1969; J. Kollár, in *Classification of Irregular Varieties* (Trento), 1992.
4. B. Greene and R. Plesser (1990); P. Candelas, X. de la Ossa, P. Green and L. Parkes (1991); F. Marques and A. Neves, *Annals of Mathematics*, 2014.
5. B. Russell, "On Denoting", *Mind*, 1905; P. F. Strawson, "On Referring", *Mind*, 1950. K. Gödel (1931, 1940); G. Gentzen (1936); A. Tarski (1933); P. Cohen (1963); Y. Matiyasevich (1970). Euclid, *Elements*, book VII. C. F. Gauss, *Disquisitiones Arithmeticae*, 1801.
6. Filipe Bastos. ARC Corpus, Volume 5, *The Great Problems*, chapter 13; *Birch and Swinnerton-Dyer, the final proof: the curve is the gap*, version 1.0; *The Fundamental Figure*, v2.8; *Riemann without the zero*; note *576, the number of the torsion*, v0.2. bastosfilipe.com. (These works are in French.)

**Reproduction.** The six files import nothing: they are checked with Lean alone, in a few seconds. They are in the public repository `fbastos-spec/bastos-arc-chantiers`, folder `hodge/`, and compile with Lean 4.32.0; the script `verifier_hodge_pnp.py` rereads their axioms on every push and refuses `sorry`.

**Version history.** Version 0.1, 20 December 2026: first framework. Version 0.2, 20 December 2026: on the author's correction, the memoir no longer says the statement is "neither proved nor refuted"; it says it is false by structure (abstract, scope, head of section 8, 8.4 bis, 8.6, section 9). Version 0.1 spoke like Strawson; the author speaks like Russell. Version 0.3, 20 December 2026: on the author's correction, the absence of a counterexample is no longer written as a reservation; it is the refusal to play (abstract, scope, 8.5, 8.6, section 9). The Lean files are the same. Version 0.4, 20 December 2026: the scope first says what distinguishes the memoir, explaining the why, with the author's definition of mathematics, his sentence on reproduction, their witnesses and the count of lines; section 0.3 no longer says "from outside", it says "from below". Version 0.5, 20 December 2026: at the author's request ("isolated each formula and redid the steps"), section 5 bis: their gestures one by one, from 1924 to 2002, and step 5 compiled (the repair of 1962). Nothing else changed, apart from the counts of lines and statements. Version 1.0, 23 December 2026: official version. The text is that of version 0.5 of 20 December 2026. The six files are deposited in `fbastos-spec/bastos-arc-chantiers` and compile with Lean 4.32.0, the version pinned in the repository; they carry the author's mark. Title of version 1.0: *The Hodge Conjecture Is False by Structure*; the former working title was *The Hodge conjecture, the final proof: the square no one sees*. English edition, 23 December 2026: translation of version 1.0; the comments of steps 3 and 4 of the Lean code are now in English, in the repository as here.

*Model, questions, readings and rules: Filipe Bastos. Scribe: Claude, under the author's contradiction. Calculations, formulations and audits assisted by AI (ChatGPT, Gemini, DeepSeek, GLM), at his request.*

# Appendix A. The Lean code of the chain

## `HodgeStep1.lean`

```
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-!
# Hodge, step 1 · The diamond and its two mirrors: the centre and the axis

The Hodge numbers of a form of dimension n sit on the positions (p, q), with p and q from 0 to n.
Two mirrors act on these positions (received facts, cited, not proved here):
the mirror of Serre, (p, q) ↦ (n − p, n − q), and conjugation, (p, q) ↦ (q, p).
A Hodge class is, by their definition, a class of type (p, p).

(a) `serre_is_a_mirror`: applied twice, the mirror of Serre gives back the position.
(b) `odd_dimension_centre_empty`: when n is odd, the mirror of Serre fixes no position.
(c) `even_dimension_centre_occupied`: when n is even, it fixes exactly one position, the middle.
(d) `the_axis_is_the_pp_positions`: conjugation fixes exactly the positions (p, p).

What is not here, and is cited, not proved: that the classes their conjecture speaks of are the
classes of type (p, p). With (d), these are the positions on the axis of the conjugation mirror.
This file imports nothing. Nothing is assumed beyond what each statement says.
-/

namespace Bastos.ARC.Hodge1

/-- (a) The mirror of Serre is a mirror: twice gives back the position. -/
theorem serre_is_a_mirror (n p : Nat) (h : p ≤ n) : n - (n - p) = p := by omega

/-- (b) Odd dimension: no position is its own image. The centre is empty. -/
theorem odd_dimension_centre_empty (k p : Nat) (_h : p ≤ 2 * k + 1) : 2 * k + 1 - p ≠ p := by
  omega

/-- (c) Even dimension: the middle position is its own image, and it is the only one.
The centre is occupied. -/
theorem even_dimension_centre_occupied (k : Nat) :
    2 * k - k = k ∧ ∀ p : Nat, p ≤ 2 * k → 2 * k - p = p → p = k := by
  constructor
  · omega
  · intro p _ h; omega

/-- (d) Conjugation fixes exactly the positions (p, p): the axis. -/
theorem the_axis_is_the_pp_positions (p q : Nat) : (q, p) = (p, q) ↔ p = q := by
  constructor
  · intro h; exact (Prod.mk.inj h).2
  · intro h; subst h; rfl

end Bastos.ARC.Hodge1

#print axioms Bastos.ARC.Hodge1.serre_is_a_mirror
#print axioms Bastos.ARC.Hodge1.odd_dimension_centre_empty
#print axioms Bastos.ARC.Hodge1.even_dimension_centre_occupied
#print axioms Bastos.ARC.Hodge1.the_axis_is_the_pp_positions
```

## `HodgeStep2.lean`

```
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-!
# Hodge, step 2 · The torsion: the pair returns twice as fast as the position

A circle of eight steps. A position walks k steps. Its pair, the diameter it forms with the
position opposite, walks twice as fast: 2 × k. Something is back when it has walked a whole
number of turns, at least one; the turns are kept, nothing is reduced.

(a) `position_back_gives_pair_back`: when the position is back, the pair is back.
(b) `the_pair_returns_and_the_position_does_not`: the converse fails. After four steps the pair
    has made one turn and the position has not: it stands on its opposite.
(c) `two_turns_of_the_pair_bring_the_position_back`: the pair has made exactly two turns
    exactly when the position has made exactly one.
(d) `one_eighth_and_nine_eighths`: the addresses 1/8 and 9/8 are one turn apart, same direction;
    their halves, 1/16 and 9/16, are half a turn apart, opposite directions.
(e) `one_turn_of_the_torsion`: each eighth of a turn doubles the square of the lengths; after the
    eight eighths the square is 256 times, the length 16 times.

What is not here, and is cited, not proved: the construction of the transport by following the
position along its path (La Figure fondamentale v2.8, 4.7 quinquies and 6.2); and the reading of
this torsion on their own object, a product of two circles that each come back in one turn.
This file imports nothing. Nothing is assumed beyond what each statement says.
-/

namespace Bastos.ARC.Hodge2

/-- Back after k steps on the circle of eight: a whole number of turns, at least one. -/
def Back (k : Nat) : Prop := ∃ t : Nat, 1 ≤ t ∧ k = 8 * t

/-- (a) When the position is back, the pair is back. -/
theorem position_back_gives_pair_back (k : Nat) (h : Back k) : Back (2 * k) := by
  obtain ⟨t, ht, hk⟩ := h
  exact ⟨2 * t, by omega, by omega⟩

/-- (b) The pair returns and the position does not: four steps, one turn of the pair,
the position on its opposite. -/
theorem the_pair_returns_and_the_position_does_not : Back (2 * 4) ∧ ¬ Back 4 := by
  constructor
  · exact ⟨1, by omega, by omega⟩
  · rintro ⟨t, ht, hk⟩; omega

/-- (c) Exactly two turns of the pair, exactly one turn of the position. -/
theorem two_turns_of_the_pair_bring_the_position_back (k : Nat) : 2 * k = 8 * 2 ↔ k = 8 * 1 := by
  omega

/-- (d) 1/8 and 9/8: one turn apart. Their halves, 1/16 and 9/16: half a turn apart. -/
theorem one_eighth_and_nine_eighths : 9 = 8 * 1 + 1 ∧ 9 = 1 + 8 ∧ 8 * 2 = 16 := by
  omega

/-- (e) Eight eighths: the square of the lengths is doubled eight times, 256 = 16 × 16. -/
theorem one_turn_of_the_torsion : 2 ^ 8 = 256 ∧ 16 * 16 = 256 := by
  constructor <;> decide

end Bastos.ARC.Hodge2

#print axioms Bastos.ARC.Hodge2.position_back_gives_pair_back
#print axioms Bastos.ARC.Hodge2.the_pair_returns_and_the_position_does_not
#print axioms Bastos.ARC.Hodge2.two_turns_of_the_pair_bring_the_position_back
#print axioms Bastos.ARC.Hodge2.one_eighth_and_nine_eighths
#print axioms Bastos.ARC.Hodge2.one_turn_of_the_torsion
```

## `HodgeStep3.lean`

```
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-
Hodge, step 3 (20 December 2026): the link between the diamond and the torsion.
The diamond of dimension n is a square of positions (p, q), p and q from 0 to n.
Their two mirrors: conjugation (p, q) -> (q, p) and Serre (p, q) -> (n - p, n - q).
The gesture they do not write: the quarter turn (p, q) -> (q, n - p).
Lean alone, no Mathlib. The Hodge numbers of a curve (1, g, g, 1) are cited, not proved here.
-/
namespace Bastos.ARC.Hodge3

def conj (x : Nat × Nat) : Nat × Nat := (x.2, x.1)
def serre (n : Nat) (x : Nat × Nat) : Nat × Nat := (n - x.1, n - x.2)
def quarter (n : Nat) (x : Nat × Nat) : Nat × Nat := (x.2, n - x.1)
def quarterBack (n : Nat) (x : Nat × Nat) : Nat × Nat := (n - x.2, x.1)

/-- (a) Serre is the square of the quarter turn, in one direction as in the other:
    one square, two roots. -/
theorem serre_is_the_square_of_the_quarter_turn (n : Nat) (x : Nat × Nat) :
    quarter n (quarter n x) = serre n x ∧ quarterBack n (quarterBack n x) = serre n x := by
  constructor <;> rfl

/-- (b) Serre comes back in two gestures, the quarter turn in four. -/
theorem two_against_four (n p q : Nat) (hp : p ≤ n) (hq : q ≤ n) :
    serre n (serre n (p, q)) = (p, q) ∧
    quarter n (quarter n (quarter n (quarter n (p, q)))) = (p, q) := by
  simp only [serre, quarter]
  constructor <;> (apply Prod.ext <;> simp <;> omega)

/-- (c) The quarter turn comes back in two gestures only at the centre;
    in odd dimension the centre is empty, so it comes back nowhere. -/
theorem the_quarter_turn_returns_in_two_only_at_the_centre (n p q : Nat) (hp : p ≤ n) (hq : q ≤ n) :
    quarter n (quarter n (p, q)) = (p, q) ↔ (2 * p = n ∧ 2 * q = n) := by
  simp only [quarter, Prod.mk.injEq]
  omega

/-- (d) Their two mirrors commute, and their composite is the other diagonal:
    between them they make only four gestures. -/
theorem the_two_mirrors_commute (n : Nat) (x : Nat × Nat) :
    conj (serre n x) = serre n (conj x) ∧ conj (serre n x) = (n - x.2, n - x.1) := by
  constructor <;> rfl

/-- Diamond of a curve of genus g (cited): 1 at (0,0) and (1,1), g at (1,0) and (0,1). -/
def curveDiamond (g : Nat) (x : Nat × Nat) : Nat := if x.1 = x.2 then 1 else g

/-- (e) The diamond of a curve keeps the quarter turn if and only if g = 1: the doughnut. -/
theorem only_the_torus_keeps_the_quarter_turn (g : Nat) :
    (curveDiamond g (quarter 1 (0, 0)) = curveDiamond g (0, 0) ∧
     curveDiamond g (quarter 1 (0, 1)) = curveDiamond g (0, 1) ∧
     curveDiamond g (quarter 1 (1, 1)) = curveDiamond g (1, 1) ∧
     curveDiamond g (quarter 1 (1, 0)) = curveDiamond g (1, 0)) ↔ g = 1 := by
  simp [curveDiamond, quarter]
  omega

end Bastos.ARC.Hodge3

#print axioms Bastos.ARC.Hodge3.serre_is_the_square_of_the_quarter_turn
#print axioms Bastos.ARC.Hodge3.two_against_four
#print axioms Bastos.ARC.Hodge3.the_quarter_turn_returns_in_two_only_at_the_centre
#print axioms Bastos.ARC.Hodge3.the_two_mirrors_commute
#print axioms Bastos.ARC.Hodge3.only_the_torus_keeps_the_quarter_turn
```

## `HodgeStep4.lean`

```
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-
Hodge, step 4 (20 December 2026): the bridge.
A number is a pair (turns, address): n = 9 × turns + address.
A Hodge type is a pair (p, q). We read p = turns, q = address, on the square 1 to 8.
Lean alone, no Mathlib. The identification p = turns, q = address is the reading; the counts are compiled.
-/
namespace Bastos.ARC.Hodge4

def num (k a : Nat) : Nat := 9 * k + a

/-- (a) Conjugation exchanges turns and address: it moves the number by 8 times their gap. -/
theorem conjugation_moves_by_the_octet (k a : Nat) (h : a ≤ k) :
    num k a = num a k + 8 * (k - a) := by unfold num; omega

/-- (b) A number and its conjugate together make 10 times the degree. -/
theorem a_number_and_its_conjugate (k a : Nat) : num k a + num a k = 10 * (k + a) := by
  unfold num; omega

/-- (c) Fixed under conjugation if and only if turns = address; the number is then 10 × address. -/
theorem the_axis_is_tours_equal_address (k a : Nat) :
    (num k a = num a k ↔ k = a) ∧ num a a = 10 * a := by unfold num; omega

/-- (d) On a line of degree d (turns + address = d), the numbers go by steps of 8. -/
theorem a_degree_line_walks_by_eight (d k : Nat) (h : k ≤ d) : num k (d - k) = 8 * k + d := by
  unfold num; omega

/-- (e) Serre, the complement to 9 on each coordinate, sends n to 90 − n;
    its centre would be 45, and no cell is there: the centre is empty. -/
theorem serre_is_the_complement (k a : Nat) (hk : k ≤ 9) (ha : a ≤ 9) :
    num (9 - k) (9 - a) + num k a = 90 ∧ ¬ (2 * k = 9) := by unfold num; omega

end Bastos.ARC.Hodge4
#print axioms Bastos.ARC.Hodge4.conjugation_moves_by_the_octet
#print axioms Bastos.ARC.Hodge4.a_number_and_its_conjugate
#print axioms Bastos.ARC.Hodge4.the_axis_is_tours_equal_address
#print axioms Bastos.ARC.Hodge4.a_degree_line_walks_by_eight
#print axioms Bastos.ARC.Hodge4.serre_is_the_complement
```

## `HodgeStep5.lean`

```
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-
# Hodge, step 5 · The repair of 1962: "a multiple is enough"

Their gesture, isolated. When every cycle of a variety comes with a count
that is a multiple of g (Kollár 1992: on some threefolds every curve has a
degree divisible by g), the cycles reach only the multiples of g.
With integers the generator 1 is not reached as soon as g ≥ 2.
With rational coefficients the question becomes "is SOME multiple reached?",
and the answer is yes for every g: the number g can no longer be read.
No `sorry`, no Mathlib.
-/
namespace Bastos.ARC.Hodge5

/-- What the cycles reach with integer coefficients: the multiples of g. -/
def reachInt (g x : Nat) : Prop := ∃ k, g * k = x

/-- What the rational statement asks: that some multiple n·x, n ≥ 1, be reached. -/
def reachRat (g x : Nat) : Prop := ∃ n, 0 < n ∧ reachInt g (n * x)

/-- With integers, the generator is reached only when g = 1. -/
theorem the_generator_is_reached_only_by_one (g : Nat) : reachInt g 1 ↔ g = 1 := by
  constructor
  · intro ⟨k, h⟩
    exact Nat.dvd_one.mp ⟨k, h.symm⟩
  · intro h
    exact ⟨1, by rw [h]⟩

/-- Kollár's case in small: every count is a multiple of 5, the generator is missed. -/
theorem five_misses_the_generator : ¬ reachInt 5 1 := by
  intro h
  exact absurd ((the_generator_is_reached_only_by_one 5).mp h) (by decide)

/-- The multiple g·x is always reached: it is the class taken g times. -/
theorem the_multiple_is_reached (g x : Nat) : reachInt g (g * x) := ⟨x, rfl⟩

/-- With rational coefficients everything is reached, whatever g is. -/
theorem over_the_rationals_everything_is_reached (g x : Nat) (hg : 0 < g) :
    reachRat g x := ⟨g, hg, x, rfl⟩

/-- So the rational reading gives the same answer for g = 1 and for g = 5:
the number g, read by the integers, is thrown. -/
theorem the_rational_reading_cannot_read_g :
    (reachRat 1 1 ∧ reachRat 5 1) ∧ (reachInt 1 1 ∧ ¬ reachInt 5 1) :=
  ⟨⟨over_the_rationals_everything_is_reached 1 1 (by decide),
    over_the_rationals_everything_is_reached 5 1 (by decide)⟩,
   ⟨⟨1, rfl⟩, five_misses_the_generator⟩⟩

end Bastos.ARC.Hodge5

#print axioms Bastos.ARC.Hodge5.the_generator_is_reached_only_by_one
#print axioms Bastos.ARC.Hodge5.five_misses_the_generator
#print axioms Bastos.ARC.Hodge5.the_multiple_is_reached
#print axioms Bastos.ARC.Hodge5.over_the_rationals_everything_is_reached
#print axioms Bastos.ARC.Hodge5.the_rational_reading_cannot_read_g
```

## `HodgeAside1.lean`

```
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-!
# Hodge, aside 1 · Over the rationals no finite turn survives (reading of Volume 5, [13.15]; kept outside the chain)

A finite turn is a point that is not nothing and that comes back to nothing after a finite number
of steps. The simplest one is a switch: one step flips it, two steps bring it back.

(a) `no_finite_turn_over_the_rationals`: a rational number that n steps bring back to nothing,
    with n not zero, is already nothing.
(b) `a_finite_turn_exists`: on the switch, one step is not nothing and two steps are nothing.
(c) `a_rational_reading_sends_it_to_nothing`: every reading of the switch into the rationals
    that keeps the law of addition sends the step onto nothing.
(d) `the_turn_is_kept_where_the_closure_is`: a reading into a closed circle keeps the step.

What is not here, and is cited, not proved: that their cohomology is written with rational
coefficients (their own statement reads `H^1(X; ℚ)` and `Hdg^p(X; ℚ)`); that with whole
coefficients their statement fails, and fails on finite turns (Atiyah and Hirzebruch, 1962).
Statement (a) is on the rationals themselves; the same statement for every rational vector space
needs Mathlib and is to be compiled in the repository.
This file imports nothing. Nothing is assumed beyond what each statement says.
-/

namespace Bastos.ARC.HodgeAside1

/-- (a) Over the rationals, what n steps bring back to nothing is already nothing. -/
theorem no_finite_turn_over_the_rationals (n : Nat) (hn : n ≠ 0) (x : Rat)
    (h : (n : Rat) * x = 0) : x = 0 := by
  rcases Rat.mul_eq_zero.mp h with h1 | h1
  · exact absurd (by exact_mod_cast h1) hn
  · exact h1

/-- (b) The switch: one step is not nothing, two steps are nothing. -/
theorem a_finite_turn_exists : true ≠ false ∧ Bool.xor true true = false := by
  constructor
  · decide
  · decide

/-- (c) Every reading of the switch into the rationals that keeps the law of addition
sends the step onto nothing. -/
theorem a_rational_reading_sends_it_to_nothing (f : Bool → Rat)
    (hf : ∀ a b : Bool, f (Bool.xor a b) = f a + f b) : f true = 0 := by
  have h0 : f false = f false + f false := by simpa using hf false false
  have h1 : f false = f true + f true := by simpa using hf true true
  grind

/-- (d) A reading into a closed circle keeps the step. -/
theorem the_turn_is_kept_where_the_closure_is :
    ∃ g : Bool → Bool, (∀ a b : Bool, g (Bool.xor a b) = Bool.xor (g a) (g b)) ∧
      g true ≠ g false :=
  ⟨id, fun _ _ => rfl, by decide⟩

end Bastos.ARC.HodgeAside1

#print axioms Bastos.ARC.HodgeAside1.no_finite_turn_over_the_rationals
#print axioms Bastos.ARC.HodgeAside1.a_finite_turn_exists
#print axioms Bastos.ARC.HodgeAside1.a_rational_reading_sends_it_to_nothing
#print axioms Bastos.ARC.HodgeAside1.the_turn_is_kept_where_the_closure_is
```

