---
title: "The Walk"
subtitle: "Three calculations to redo before reading, with the 9 and without it"
author: "Filipe Bastos · ARC Corpus (Architecture of Relational Coherence)"
date: "Version 0.8 · 6 December 2026 · English edition of 31 December 2026 · CC BY 4.0"
lang: en
---

This page asks for no prior knowledge and uses no new word. It asks for a pencil. Each calculation can be redone in a minute, and each one is also compiled in Lean 4 (last section). You are not asked to agree. You are asked to count.

# 1. The walk

Count one by one, starting from 1, and note where you are in a turn of nine.

| The number | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:--|--|--|--|--|--|--|--|--|--|--|
| With the 9 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | **9** | 1 |
| Without the 9 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | **0** | 1 |

The only box that changes is the ninth. With the 9, the turn closes on its ninth step, then starts again at 1, one floor up. Without the 9, in their writing, the ninth step is written 0.

Now look at that 0. Counting from 1, you never arrive at 0: no step leads there. The 0 is the number of the one who has not set out. If you remove it from the second line, because it is not a step, what is left is 1, 2, 3, 4, 5, 6, 7, 8: eight steps, and after the eighth, nothing. That is not a ring. It is an open arc whose two ends have been glued together with a nothing.

# 2. The pairs

Add each number to the one that faces it: 1 and 8, 2 and 7, 3 and 6, 4 and 5.

| The pair | 1 + 8 | 2 + 7 | 3 + 6 | 4 + 5 |
|:--|--|--|--|--|
| With the 9 | 9 | 9 | 9 | 9 |
| Without the 9 | 0 | 0 | 0 | 0 |

With the 9, each pair closes on something: the completed turn. Without the 9, each pair cancels out. A number and its counterpart no longer make a turn; they no longer make anything.

# 3. The axis

Multiply the numbers 3 and 6 with each other.

| The product | 3 × 3 | 3 × 6 | 6 × 6 |
|:--|--|--|--|
| The number | 9 | 18 | 36 |
| With the 9 | 9 | 9 | 9 |
| Without the 9 | 0 | 0 | 0 |

With the 9, these products all close on the 9. Without the 9, two numbers that exist, multiplied by one another, give nothing. And more generally: 9 times any number keeps the place 9; in their writing, it is 0 times any number, which gives 0. The rule “zero times a number equals zero” here becomes an everyday operation, in the midst of the numbers.

# 4. What these three calculations establish

- **0 and 9 are two numbers.** One never set out, the other has gone all the way round. Writing one for the other is not a change of name: it is declaring them identical.
- **The count of turns changes.** With the 9, 18 = 9 × 1 + 9: one turn, and the closure. Without it, 18 = 9 × 2 + 0: two turns, and nothing. The closure has been taken out of the turn and counted as one more turn, and a void has been put in its place.
- **Without the 9, there is no ring.** There are eight steps and a splice.

This gesture has a name and a date: congruence, written 9 ≡ 0, in Gauss's *Disquisitiones Arithmeticae*, 1801. It is called modulo.

The theorems written with it remain true of what they say. But the gesture opened a fault, and that fault never stops widening. The larger the number, the larger the share thrown away: for numbers up to a thousand, keeping only the place in the turn throws away 68.19% of what designates the number; up to a million, 84.10%; up to a billion, 89.40%; up to a trillion, 92.05%. And in a repeated calculation, each turn thrown away compounds with the next: the gap doubles at each step (section 7, second answer).

# 5. The same property, two uses

People are proud of this gesture, and rightly so, in one precise place: security. Every payment, every signature, every blockchain rests on it. Its effect is praised in so many words: what it throws away, nobody finds again without the key.

Here is that effect on a complete example. In RSA encryption with 3233 = 61 × 53 and the key 17, the message 65 becomes 2790, because 65¹⁷ = 3233 × T + 2790. The turn thrown away, T, has 28 digits. With T, you recover 65 in a single calculation. Without T, you need the secret key, 2753, and a detour of 9,483 digits. All the security lies in that thrown-away turn. And even so, the lock is the gentle case: over its 3233 messages it confuses nothing, it only hides the way back. Over all the numbers, or in a repeated calculation, the same gesture does worse: it puts several starting points on the same place, and no key separates them any more.

Now, an operation does not know what it is used for. The property that makes the way back impossible in encryption does not vanish when the same gesture is written into a formula of mathematics or physics. Where you want to hide, it hides: that is its legitimate use. Where you want to understand, it hides too, and nobody kept the key, because nobody knew it was encrypting.

“And from that gap an imaginary world was born.” (the author, 6 December 2026)

This is not an accident of history, it is a consequence. The gesture blocks two things: the rank, that is, the count of turns, and the way back. Yet what is measured depends on the rank. Whoever has written without the rank, and cannot go back, sees an effect whose cause is no longer in the writing. To explain it, only one path is left: to invent. “If modulo blocks the rank and the return, then to explain it you have to invent.” (the author)

When the counts no longer came out right, nobody suspected the writing. They suspected the world. Seen from the inside, what was invented does not look like an invention. It looks like a discovery: a property of nature, quantum or statistical, a randomness to be controlled, bounded, limited and understood. Whole theories are then built to frame that randomness, without seeing that it has an address: it is what the tool removed.

What follows steps outside arithmetic. These are facts of record, which nobody disputes, and one count redone on public measurements.

- **Lorenz, 1961.** He restarts a weather calculation by retyping 0.506 instead of 0.506127: the printer gave three decimals, the machine kept six. The two calculations part ways. It was made into a property of nature, the butterfly effect. It was a truncated decimal.
- **Boeing 787, 2015.** An internal counter counts hundredths of a second on 31 binary digits. After 248.55 days under power, it goes back to the start, and the aircraft can lose all its electrical power, “regardless of flight phase” (FAA, directive AD 2015-09-07). It is the thrown-away turn. The official remedy: restart before 248 days.
- **Hubble, 1929.** The measured universe is two billion years old: it is younger than the Earth. The contradiction stays open for twenty years. In 1952, Baade shows that a single word, “Cepheid”, designated two kinds of stars. They are separated, and the age doubles.
- **175 galaxies, 2016.** On the public SPARC catalogue, the same measurements give a share of “dark matter” from 59% to 88% at the edge of galaxies, depending on choices made before the measurement and which are not measurements: a mass ratio, a distance, a gas counted or not (*Le sous-sol de la matière noire*, count redone on 6 December 2026, in French).

Three different gestures: cutting a decimal, throwing away a turn, putting a single word on two things. One same result: the tool's error is attributed to the world, until someone gives back what had been removed. The corpus's Register of Errors lists 162 of them, each in six lines: who made it and when, its cost, what the corpus puts in its place, its status and its address (Volume 3).

# 6. Where the zero is stitched on: a curve

Take the curve y² = x³ − 36x, that of the 3-4-5 triangle, and count its solutions when x and y are read on a turn of p steps.

| The prime p | Solutions of the equation | The count N they attach to it |
|:--|--|--|
| 5 | 7 | 8 |
| 7 | 7 | 8 |
| 11 | 11 | 12 |
| 13 | 19 | 20 |

There is always one more point than the equation gives. That point is not on the curve: it is called the point at infinity, and it is the zero of their addition of points. Without it, the addition does not close, for a point and its inverse, added together, fall on no solution of the equation. So it is decreed that the pair is worth this added point.

This is the table of section 2, on another object: the pair should close on the closure; it falls on a zero placed outside. In the received formula N = p + 1 − a, the “+ 1” is that point. And in the Mathlib library, a point of the curve is defined by two cases: “zero”, or a solution of the equation.

# 7. Four answers, given in advance

**“It is an effect of base ten.”** Take 2026. It is written 11111101010 in base two, 3752 in base eight, 7EA in base sixteen, and (33, 46) in base sixty. Divide it by 9 in whichever writing you like: you find 225 turns and the place 1. The place in the turn is the result of a division. It belongs to the number, not to its writing. In the Lean file, its definition contains no digit and holds for a turn of any length. And why nine? Because 8 and 9, that is, 2 × 2 × 2 and 3 × 3, are the only consecutive powers among all the numbers (Catalan, 1844; Mihăilescu, 2002). Base ten comes from the 9, not the other way round.

**“Everyone knows that modulo forgets the quotient.”** Then do this. Start from 1/5, and from 1/5 + 1/256. Double each one eight times, keeping each time only what comes after the decimal point. At the eighth step, the two numbers have become the same, 1/5. Their thrown-away turns are worth 51 and 52: at each step, you double what has already come out and add the turn of that step (the turns that came out are 0, 0, 1, 1, 0, 0, 1, 1 for one and 0, 0, 1, 1, 0, 1, 0, 0 for the other). With the turns, each start is recovered exactly; without them, the two are confused forever. Knowing that the tool forgets is one thing. Measuring what the forgetting manufactures is another.

**“Renaming 0 as 9 does not change the ring.”** It changes nothing in what remains once the turns have been removed. But before they are removed, 0 and 9 are two numbers (section 4), the count of turns is not the same, and neither is the rule of the product (section 3). What is called “the same ring” is what remains after the gesture.

**“The point at infinity is a true solution, in projective coordinates.”** Look at how it is obtained. A third coordinate, Z, is added, and one writes x = X / Z and y = Y / Z. The equation becomes Y² Z = X³ − 36 X Z². The added point is the only one where Z is 0: it is (0, 1, 0). To read it in the plane, you would have to divide by 0. So the zero has not disappeared. It has moved into the coordinate, and it is still the zero that closes. Their own theorem goes further (Bosma and Lenstra, 1995): no single formula adds all the pairs of points of such a curve without falling, somewhere, on a division by zero. At least two are needed. A single law never closes the curve.

# 8. The same calculations, compiled

Repository `fbastos-spec/bastos-arc-chantiers`. Lean 4.32.0. The first two files import nothing: they can be checked with Lean alone, in a few seconds.

| What is said | File | Declaration |
|:------------------------|:--------------|:-------------------------|
| The place in the turn, without any base | `Adresse.lean` | `helix`, `helix_unique`, `year_2026` |
| The walk from 1 to 10, read both ways | `LaMarche.lean` | `the_walk`, `after_eight` |
| The 0 is not a step | `LaMarche.lean` | `zero_is_not_a_step` |
| The pairs: 9, and for them 0 | `LaMarche.lean` | `the_pairs` |
| The axis: 9, and for them 0 | `LaMarche.lean` | `the_axis`, `the_closure_absorbs` |
| 0 and 9, two numbers written alike | `LaMarche.lean` | `zero_and_nine_are_two_numbers` |
| The count of turns changes | `LeurModulo.lean` | `the_closure_is_moved` |
| The lock: the thrown-away turn has 28 digits | `BirchStep22.lean` | `the_lock_is_the_thrown_turn` |
| With the turn, the return is unique | `BirchStep22.lean` | `with_the_turn_the_return_is_one` |
| 7, 7, 11 and 19 solutions | `LaMarche.lean` | `solutions_on_the_circles` |
| Their zero is a solution of nothing | `BirchStep23.lean` | `their_zero_solves_nothing` |
| The pair falls off the curve | `BirchStep23.lean` | `the_pair_of_a_solution_leaves_the_curve` |

A compiled statement says exactly what its line says. If a sentence of this page and its line differ, the line prevails. If a calculation on this page is wrong, cite the box: that is the most useful criticism.

*Model, questions, readings and rules: Filipe Bastos. Scribe: Claude, under the author's contradiction. Calculations, formulations and audits assisted by AI (ChatGPT, Gemini, DeepSeek, GLM), at his request.*
