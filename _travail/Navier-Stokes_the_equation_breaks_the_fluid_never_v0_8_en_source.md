---
title: "Navier–Stokes: the equation breaks, the fluid never"
subtitle: "The grain of the fluid, the floorless continuum, and the singularity as an artefact of the instrument — a reading of the ARC corpus checked in Lean 4"
author: "Filipe Bastos · ARC corpus (Architecture of Relational Coherence)"
date: "Memoir, version 0.8 · 7 December 2026 · License CC BY 4.0"
lang: en
---

*Ideas, thesis and reading: Filipe Bastos, after what his father taught him. Lean formalisation, synthesis drafting and checks: with Claude (Anthropic). Compilation: Lean 4.32.0, kernel only, repository fbastos-spec/bastos-arc-chantiers, branch main, 7 December 2026. ORCID 0009-0003-6671-1323.*

**Abstract.** The Millennium prize asks whether the three-dimensional incompressible Navier-Stokes equations keep a smooth solution for all time from smooth initial data, or whether such a solution can blow up in finite time. Their demand is about the fluid. This memoir answers about the fluid. It first shows that the object of their question, the continuous velocity field written `u`, is not the fluid: every real fluid has a grain, states and walls; `u` is a continuum with no grain, no change of state, no floor. The thesis, taught to the author by his father: the fluid never breaks; what breaks are the forced relations that borrow the fluid, and their walls. The blow-up the statement seeks is a property of this invented continuum, not of the fluid. The point to hold is precise, and it is what makes the answer solid: their proof of the blow-up is granted in full, without a false line; but it bears on an object that is not the fluid. The fault is not in the chain, it is a datum discarded before the chain — the grain. The memoir names that datum and shows, on an arithmetic skeleton checked in Lean 4, the exact gesture: with no floor, a division passes any depth and any finite quantity flattens, while the local amplitude exceeds any threshold; with a grain, the one stops and the other is capped; and compressed movement returns whole, nothing lost. The fluid thesis is read under the axioms of the corpus; the memoir does not claim to prove the regularity of `u` in the sense of Clay, and it does not need to: the blow-up of `u` is entered as proof that `u` is not the fluid.

In this memoir, \[A\] marks an axiom of the author, \[F\] a received and dated fact, \[Corpus\] a statement read under the axioms of the corpus, \[Lean\] a statement checked by the Lean 4 kernel.

# Opening · What my father showed me

I did not learn this from a book. My father showed it to me when I was small, in simple words.

Water does not break. Squeeze it, it goes away. Heat it, it changes: it leaves, it goes out through the walls as moisture. Block it, it freezes, swells, finds the crack. It never breaks. It transforms to survive.

This is not a figure of speech. It is what water does, every day, before our eyes. Put it in a pan, it leaves as steam. Put it in the cold, it becomes ice and pushes on whatever holds it. Put it under pressure, it looks for the way out, and if there is none, it wears down what restrains it until that gives way. It is never the water that gives way. It is what holds it.

Think of a mouse at a hole. It does not cut itself in two to pass. It tests, it compresses, and it passes through the opening, whole, to the other side. But there is a floor: the bone, the skull. Below that, it does not pass; it stops, or it looks for another opening. A fluid does the same at a constriction.

So when I am told that a fluid can explode, I answer what I have always known: a fluid does not explode. It leaks, it hides, it absorbs, it changes state. What has this power to modulate does not break. An adaptive thing never breaks.

Water is the fluid I read best, the one my father put before my eyes; it is through it that I enter all the others. The hourglass is my image, not my father's. He said that water changes state, that it leaves, that it goes out through the walls as moisture. The core comes from him. This memoir says that cleanly, in the terms of the question that is posed, and for any fluid, not for water alone.

# 0. Before the proof: what it means to settle a question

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

A question is closed in two ways. To solve it is to validate the question and give it the answer it asks for, in its framework. To render it **moot** (*non avenue*; Volume 5, *Les Grands Problèmes*, chapter 12, §0) is to prove that the question was posed in a framework that lacked a datum, to name that datum, to date it, to prove what it gives back, and to show that once it is given back the question no longer arises in its received form: it was questioning the instrument and not the object. The second gesture is more demanding than the first: four things are owed, and the chapter "Answering, about the fluid: the four things owed" gives them.

## 0.3 Stepping outside the framework to judge the seat

It must be said why this memoir looks at their construction from outside, and why that look is legitimate.

Their statement (Fefferman, \[1\]) asks, for the incompressible Navier-Stokes equations in three dimensions, on R³ or on the torus T³, whether smooth initial data keeps a smooth solution for all time, or whether it can blow up in finite time. The object the question is about is not water: it is a velocity field, defined at every point of a continuous space, with no wall (R³ opens it, T³ closes it on itself: neither has a boundary) and infinitely divisible. Their framework therefore begins by replacing the real fluid, which has a grain, states and walls, with a continuum that has none. The question of blow-up is read from this seat.

When a framework does this, it cannot be judged from inside. From inside, one can only ask whether the field stays smooth, and so take for granted the very replacement that is to be examined. This is the lesson of Gödel and Gentzen: the consistency of arithmetic is not established within arithmetic; Gentzen stepped outside the system, and it is by stepping outside that he could say what the system held. The parallel is a parallel of form, and it is declared as such.

This memoir steps outside in the same way. It does not measure from their seat. It looks, on the very definition of their field, at what the construction keeps and what it discards before the question is posed: the grain of water, its floor, its change of state, its wall.

## 0.4 Three marks of a statement posed in a framework at issue

The Millennium Prize statements are written in a language that changes the object along the way without changing its name (Volume 5, chapter 1). Three marks signal it, always the same \[Corpus\]:

- **M1**, one name for two objects of distinct status;
- **M2**, an endless sequence ended by an equals sign;
- **M3**, what the instrument manufactures, declared a property of the object.

**For this problem.** For Navier-Stokes: the word "fluid" covers two objects of distinct status, the real fluid (with its grain, its states, its walls) and the velocity field, a relation posed on all of space, a continuum with no grain (M1); this field is defined by an endless subdivision of space, closed by the equals sign of the equation (M2); and what the instrument manufactures, the blow-up, a divergence that appears only because the field has no grain, no floor, no change of state, no wall, is questioned as a property of the fluid (M3).

## 0.5 The precedents: a parallel of form

The history of mathematics counts, among its great resolutions, answers that say neither yes nor no. They prove that the framework in which the question is posed cannot decide it, or that what is asked is impossible with the tools posited. Each is held to be a complete resolution (\[F\]).

- **The continuum hypothesis**, Hilbert's first problem (1900). Gödel (1938, monograph of 1940) proves that it cannot be refuted from the received axioms of set theory; Cohen (1963) proves that it cannot be proved either. The answer is that the question, posed in this framework, has no answer in this framework.
- **Hilbert's tenth problem.** A procedure was asked for that decides whether a Diophantine equation has integer solutions. Matiyasevich (1970), completing the work of Davis, Putnam and Robinson, proves that no such procedure can exist.
- **Equations of degree five.** A formula by radicals was sought. Ruffini (1799) and then Abel (1824) prove that there is none in general.
- **Ruler-and-compass constructions.** Doubling the cube and trisecting the angle are declared impossible by Wantzel (1837); squaring the circle by Lindemann (1882).

Each of these answers is final: no one is still looking for the formula of degree five, or for the compass that trisects the angle.

These precedents are not the postulate; they are a parallel of form to it, declared as such. What is borrowed from them comes down to two things, which do not depend on their mechanism: that a proof certifies a construction and not the object, and that a question is also closed by proving what its framework cannot fix.

**For this problem.** For Navier-Stokes, the demand names the fluid (chapter 1): the closure is therefore not to render the question moot, but to answer it, about the fluid. This memoir does not claim that the construction asked for by Clay is impossible, and it does not claim that their proof of the blow-up contains an error: it is valid, but about a floorless continuum, not about the fluid. The precedents serve as a parallel of form; the mechanism is specific to Navier-Stokes, given in chapters 1 to 9.



# 1. Their demand is about the fluid

This is the keystone, and everything rests on it.

**The statement \[F\].** The prize problem (Fefferman, *Existence and smoothness of the Navier-Stokes equation*, Clay Mathematics Institute, 2000) concerns the incompressible Navier-Stokes equations in three space dimensions, on the whole space R³ or on the torus T³. One is given a smooth initial velocity of finite energy and a viscosity. One must prove one of two things: either a smooth solution for all time, or smooth data whose solution ceases to be smooth in finite time, a blow-up.

**"Physically reasonable".** The statement asks for "physically reasonable" solutions, and it defines the word: a solution is so if it is smooth and of bounded kinetic energy (∫|`u`|² < ∞). The definition bears on `u` alone. The word of the object, "physical", is given to a property of the instrument: this is the mark M1, in their own text. And the statement opens by saying of these equations that they "describe the motion of a fluid". The object meant, at root, is the fluid.

**Two objects under one name.** In their treatment, the fluid is represented by the field `u`, defined at every point of space. But that field is not the fluid. Every real fluid has a grain: a finite number of constituents in any finite volume. It has states: it freezes, boils, evaporates. It has walls: every real fluid is held by something. The field `u` is an infinitely divisible continuum, with no grain; it never changes nature, with no state; and it has no wall (R³ is open with no boundary, T³ closes with no boundary). One word, "fluid", for two objects of distinct status: this is the mark M1 of section 0.

**What this memoir answers.** Since the demand is about the fluid, the answer is about the fluid: it does not break. This is a direct answer, not a sidestep. And it holds not in spite of their blow-up of `u` but because of it. Their blow-up concerns `u`, the floorless continuum — not the fluid. It is therefore the proof that `u` is not the fluid.

**What this memoir criticises.** It does not criticise the equation. It holds in its domain, and nothing here changes for an aircraft or for the weather. It criticises the question, which leaves that domain, and the conclusion, which pastes onto the fluid what is true only of the field.

**What this memoir does not claim.** It does not prove that `u` stays smooth for all time (Clay's option A), and it does not claim that their proof of the blow-up contains an error. It is granted in full. To answer about the fluid is not to win the prize in its letter; it is to answer the demand at its root. The two do not coincide, and this memoir does not conflate them.

# 2. Every fluid has its grain

The real fluid is not a continuum. This is the only fact the answer needs, and it holds for all fluids, not for water alone \[Corpus\].

Every fluid has a grain \[F\]: it is made of constituents, finite in number in any finite volume, and it cannot be divided without end. Water has its molecules, and already, well above, its drops; liquid nitrogen, mercury, a gas each have their own atomic or molecular grain. Below a certain size there is no more the fluid, there is a constituent, then nothing of it. Every fluid has states \[F\]: under strain it does not rupture, it freezes, boils, evaporates, condenses; it leaves one state for another. And every real fluid has a relation to its milieu \[F\]: it is held, and it is on that wall that the strains bear.

The floor is not a new idea. Aristotle already sets it against the endless division of Anaxagoras: flesh or bone cannot be of any smallness whatever without ceasing to be flesh or bone (*Physics*, I, 4) \[F\].

The field `u` has none of this: no grain, no state, no wall. In place of the real fluid, an object has been posed that has none of its three properties. The next question is no longer about the fluid; it is about this object.

Water holds, in this memoir, the place of the archetype, not of the substrate. It is the fluid the author reads best, the one through which he enters all the others, and his father's voice carries its image. That water is, at bottom, the relation that makes all liquid possible — "without water, in some form, no liquid" — is a conviction of the author that he cannot yet prove; it remains a declared Chantier, beside the proof, never beneath it. The beam is the grain, and the grain is universal.

# 3. What breaks: the relation, not the fluid

The fluid never breaks; what breaks are the forced relations that borrow the fluid \[Corpus\]. The field `u` is such a relation: a way of describing, point by point, the movement the fluid carries at an instant. When one says "the fluid blows up", one is really saying that this relation ceases to be smooth. It is not the fluid that gives way, it is the description.

The image is a vinaigrette. You beat oil and vinegar, you force an emulsion. It holds a moment, then comes apart: the oil rises, the vinegar sinks. One says "the vinaigrette broke". But neither oil nor vinegar broke; they are there, whole. What gave way is the forced relation and the containment that held it. The fluid always outlives the relation it is made to carry.

Likewise the liquid property is lost without the matter being lost. Heated, water leaves the liquid state: the relation "liquid" comes undone, the water goes off as vapour, intact, and returns in drops on a cold wall. What the statement calls a singularity, the corpus reads this way: the end of a relation, and the illusion that the object has vanished. It is the extension of Lavoisier \[F\]: nothing is lost, nothing is created, everything transforms. Matter crystallises, evaporates, hides, gives the illusion of disappearing, and always comes back. There is no disappearance, there is a change of state that a stateless field cannot see.

The objection from chemistry reads the same way. Water is said to "decompose" by electrolysis. The count says otherwise \[F\]: 18 grams of water give 2 grams of hydrogen and 16 grams of oxygen, 2 + 16 = 18, nothing is missing; energy must be supplied to hold the bond open, and that energy is given back when the two gases take each other again and return the 18 grams of water. Water does not decompose: a pause is imposed on it \[Corpus\]. It takes a foreign constraint, a current, a red-hot iron, thousands of degrees; in an ordinary flow movement alone does not suffice, and it is movement that the Navier-Stokes question asks about. And where movement goes as far as opening bonds, an experiment shows what happens \[F\]. When a bubble closes in a liquid, the continuous computation gives a blow-up: the speed of the wall goes to infinity as the radius tends to zero (Rayleigh, 1917). It is their spike, with no false line. Water, at the same place, does not make the point: it compresses, changes state, then bonds open, the excess leaves as light (sonoluminescence; Suslick and Flannigan, 2008), and it becomes water again. All the atoms are counted. One and the same bubble repeats this cycle tens of thousands of times a second, for hours, in the same water (Gaitan, 1990). The pause is therefore not what movement inflicts on water: it is that by which water refuses the spike, one more floor \[Corpus\]. And the pause has no fixed duration: as vapour does not say when it will become a drop again, the two gases do not say when they will become water again. What decides the return is not a delay, it is a meeting, the cold wall for the one, the spark for the others: the relation to the milieu (chapter 5). To come undone in order to be remade is not to break.

# 4. Movement does not divide: it compresses and expresses

The right word is needed. Movement never divides \[Corpus\]. To say it "divides" is a wrong term. Movement compresses and expresses, like a breath. What divides is their invention, the relation `u` borne by the fluid, and it is that, not the movement, that can be cut into ever finer pieces.

The hourglass tells the thing. You compress a movement into a narrow neck: nothing is lost, everything is recorded, stored, waiting. You open the neck: the movement expresses itself, it comes out whole, on the other side. It is a storing, not a destruction. The energy was there the whole time; it passes the neck and returns.

The mouse and the opening say the same at a constriction. The fluid meeting a narrowing does not spin itself into an infinite thread: it compresses and passes the opening, as the mouse passes the hole, whole on the other side. And when the opening drops below its grain, it stops thinning: it changes state, it goes out through the wall, it finds another passage. There is always a floor; below it, one does not divide, one changes route or state.

A word on "compress". Their equation is called incompressible: it posits that volume never varies, which amounts to an infinite speed of sound \[F\]. The corpus speaks here of the compression of movement in a constriction, not of volume. But the real fluid also has a finite compressibility, and it is what carries the water hammer of chapter 6, whose overpressure is ρ·c·Δv with a finite speed of sound c (Joukowsky, 1898) \[F\]. By positing c infinite, the equation discards one more datum of the fluid.

The vortex is understood this way: the vortex is not the fluid \[Corpus\]. The spiral, the tornado, the vortex are not the matter, they are compressed movement, a shape movement takes when it is squeezed. A vortex does not break: it can spin its spiral down into the invisible, change state, pass the hourglass to the other side. To confuse it with the fluid, and then ask whether it "breaks", is to ask whether a shape of the movement can destroy the matter that carries it. It cannot. The shape passes; the fluid stays.

# 5. The wall, the source, the relation

It is the relation to the milieu that determines the rest \[Corpus\]. The behaviour of the fluid is not fixed by the fluid alone: it is fixed by its relation to the boundary, the container, the exterior. Two schools disagree on the speed at contact with a wall: one calls it zero (no-slip), the other does not (slip). Both are right, because what they measure is a relation, and a relation has two sides.

The speed is not zero at the wall; it whirls at the source. At contact, the fluid seems at rest, because the wall took the movement head-on and sent it back; but that movement does not vanish, it compresses into a spiral, right there, and sets off again toward the source. What is read as "zero speed" is a speed compressed at contact; what is read as "slip" is the same speed expressed one notch further. Two sides of the same neck. The history of the equation carries both \[F\]: Navier, who started from molecules, writes in 1823 a slip at the wall, proportional to the shear; Stokes posits no-slip, which prevails between 1845 and 1851; and the debate lasted the whole century.

And it is here that their framework cuts itself off from the fluid. Their hardest case, the Clay one, is the case **with no wall**: R³ open, the torus closed on itself, neither with a boundary. They removed the milieu to isolate the fluid on itself. But it is the milieu that determines the behaviour. Their blow-up therefore forms exactly where the relation that governs has been cut.

It will be objected that, in a continuous equation, a wall can on the contrary trigger the blow-up (Chen and Hou, Euler equations in a cylinder with boundary r = 1; arXiv, 2022; PNAS, 2025) \[F\]. The blow-up of what? Of `u`. Their wall is a boundary condition of the continuum, a line with no grain: it does not take the blow, does not return it, does not fatigue, does not give way. A real wall does all four, and it is the wall that gives way, never the fluid (chapter 6). That a line lets `u` go to infinity shows that it does not do the work of a wall.

# 6. The confined case: it strikes, returns, tests, and wears

Take the extreme case, the one thought to be decisive: a fluid shut in, sprayed without pause at enormous pressures, every exit closed. If it were to break anywhere, it would be there.

It does not break. At the wall it seems at rest; but it drives a reverse spiral, it sends the movement back toward the source. It strikes, returns, tests, and wears. It does not pierce the containment at a blow; it fatigues it. Each blow is returned, compressed, sent off again; and by dint of being returned, the wall exhausts and finally gives way. This is what received science names, by its measurements, water hammer, cavitation, erosion \[F\]; rock hollowed by water is its long trace. What gives way is never the fluid: it is the containment, according to its density and its fragility. And if one heats instead of compressing, the fluid has two more exits: it jumps the containment, the wall bursts under the vapour; or it moistens the wall, it goes out as vapour through the smallest pore. In every case it leaves, it does not rupture.

# 7. How they reach the other answer

If the fluid does not break, and they conclude that it breaks, one must say by what route they pass. The answer is clear: by their maths, and nothing else. But "by their maths" does not mean "their maths is wrong".

We grant them everything. Their maths is correct, no false line. The blow-up is a correct theorem — but correct about a floorless continuum. And a floorless continuum can really make the spike: a finite energy entering a width tending to zero sees its local amplitude rise without bound, with no error of reasoning.

Why does energy not stop it? Because energy holds, but is not enough. The total energy never grows: viscosity only drains it \[F\]. It is the invariant of their framework, and it is true in it. But a fixed total can still pile into a point that shrinks: the energy stays the same, the local amplitude rises without end. Viscosity, for its part, never leaves — it is a constant of the equation — but it loses its grip at small scales: what it controls, the energy, is not invariant under shrinking, and at the smallest the stretching outruns it. This is supercriticality \[F\], the known reason the problem is hard.

What they call dissipation reads the same way. In their equation, the energy `u` loses by viscosity leaves the account and is written nowhere: the equation has no column for it. In the real fluid, it passes to the agitation of the constituents \[F\], that is, to the grain. The "loss" is the address the continuum discarded and the grain keeps \[Corpus\] (Volume 8, chapter 12, "Rien ne se dissipe"); the total does not move.

The error, then, is not in the proof. It is one notch before, in the object. They chose to represent the fluid by a continuum with no grain, no wall. From that choice, the spike follows logically. They reach an answer other than reality not because they compute badly, but because they compute correctly on the wrong object. It is the very form of the corpus: the fault is never a false line in the chain, it is a datum discarded before the chain. Here, the discarded datum is the grain. The proof faithfully certifies a construction that has already lost the fluid.

**With force or without, one answer.** Their side needs two proofs. With force: a blow-up of `u` under a smooth external force was announced on 8 September 2026 (OpenAI, Clay's statements C and D) \[F\]. Without force: a blow-up was announced on 20 November 2026 (Alpöge and Buckmaster; it would refute statements A and B, which assert regularity, and establish C and D), its numerical certificate not being published as of 6 December \[F\]. This memoir grants them both and answers them by the same reading \[Corpus\]. Forced, the fluid does not break: it strikes, returns, tests and wears, and it is the containment that gives way (chapter 6); in their equation the force is a smooth, tuned field, with no wall that could give way, and it is `u` that goes. Free, `u` divides with no floor; the fluid changes state well before. In both cases what blows up is `u`, and what is missing is the grain and the wall. The answer therefore does not depend on the fate of either proof.

**Two admissions, from their side.** OpenAI's announcement of 8 September 2026 itself writes that "a real fluid cannot move infinitely fast", and that the result would therefore mark a breakdown in how the equations model the fluid \[F\]. And Leray, founding weak solutions, already wrote that problems must arise where the physical causes of regularity do not suffice to justify the regularity hypotheses "faites lors de la mise en équation", made when the equation was set up (*Acta Mathematica*, 1934, p. 195), after recalling that Oseen judged that hypothesis unnatural (p. 194) \[F\]. The authors of the blow-up and the father of weak solutions put the fault in the same place as this memoir: in the setting-up of the equation, not in the fluid.

**Two works from their side, published since.** Constantin, Ignatova and Vicol (arXiv:2609.20803, 17 September 2026) establish that, in a construction of the kind OpenAI built, the force can neither vanish near the singular point nor be real analytic \[F\]: the force works at the very focus of the spike. Bastounis, Circelli and Hansen (arXiv:2610.08144, 6 October 2026) establish that OpenAI's Lean formalisation does not correspond to the proof written in natural language \[F\]. A file that compiles certifies what its definitions say, not that those definitions say the announced object: it is section 0 of this memoir, written by them, and it is why the skeleton of chapter 9 claims nothing beyond its arithmetic.

Four parallels from received physics say the same, and are not the author's \[F\].

- **The Knudsen number.** The passage from the dynamics of the constituents to the continuous Navier-Stokes equations is valid only if the gradient scale L stays far above the mean free path λ, that is Kn = λ/L ≪ 1 (Boltzmann, 1872; Hilbert's sixth problem, 1900). As soon as stretching concentrates the shear toward the inter-constituent scale — the grain of chapter 2 — the continuous operator leaves its domain of validity. The continuum itself says where it ceases to hold. More precisely, the Navier-Stokes equation is obtained as a first-order truncation in Kn of the Boltzmann equation (Chapman, 1916; Enskog, 1917). But at blow-up the gradient scale L tends to zero, so Kn goes to infinity: the blow-up forms in the very regime where the derivation of the equation forbids its use.
- **Planck's grain.** The continuous black-body equations (Rayleigh-Jeans) predicted, with no error of algebra, a divergent energy at short wavelengths: the ultraviolet catastrophe. Planck corrected no line. He reintroduced a discrete grain, h, which stops the infinite subdivision of modes in a finite number of steps (1900). It is, trait for trait, the form of the spike stopped by the grain.
- **Leray and cavitation.** From the introduction of weak ("turbulent") solutions in 1934, Leray already envisaged that a loss of regularity marks the place where the continuous idealisation ceases to suffice. And physically, well before a divergence, the pressure drop at the vortex core crosses the saturated vapour pressure and triggers cavitation: the relation "liquid" undoes into vapour bubbles — the emulsion of chapter 3, at the heart of the vortex.
- **Rayleigh and the bubble.** The collapse of a cavity in a continuous liquid is, on their side, a finite-time blow-up (Rayleigh, 1917). In the laboratory the bubble does not make the point: it gives a flash and returns, cycle after cycle (chapter 3). It is the statement of this memoir, measured: the equation diverges, the fluid passes.
- **The floors, in figures.** An illustrative computation, redone by script, on a chosen case, not a measured one: water at 20 °C under one atmosphere (998.2 kg/m³, vapour pressure 2,339 Pa, sound at 1,482 m/s), a vortex of 1 cm turning at 1 m/s, tightened with the scaling of their equation (speed as 1/width). The pressure at the core passes under the vapour pressure at 14.08 m/s, hence at 0.71 mm: cavitation begins at a scale the eye can see, more than two million times above the spacing between molecules (0.311 nm). Against a wall, a stop of 300 m/s gives ρ·c·Δv = 443.8 MPa, beyond the usual yield strength of a pipe steel (250 to 400 MPa). The speed of sound is reached at 6.75 µm: there, "incompressible" describes nothing any more. And from 1 cm to the grain there are only 24 divisions by two. Four floors before the point; their equation has none.

This is why a referee will be able to point to no error in their line: there is none. The answer of this memoir is not "their proof is false", it is "their proof is true about an object that is not the fluid". It is stronger, and it holds.

# 8. Answering, about the fluid: the four things owed

The demand is about the fluid; the answer, about the fluid, owes four things, in the sense of section 0.2. Here they are.

**One. Name the discarded datum.** It is the grain of the fluid: its floor (it is not divided without end; nearest in, the constituent), its change of state, its wall. In a word, that the real fluid is not an infinitely divisible, stateless continuum.

**Two. Date it.** The grain of matter is received and dated \[F\]: Avogadro (1811), Perrin (1908). The changes of state have long been known and measured. The walls are in every real pipe. The reading that draws the fluid's answer from this is the author's, taught by his father (opening) \[A\].

**Three. Prove what it gives back.** This is the object of the Lean skeleton (chapter 9). With no floor, a division passes any depth and any finite quantity flattens, while the local amplitude exceeds any threshold: it is there, and only there, that the spike is born. With a floor — the grain — the division stops in a finite number of steps and the amplitude is capped. And movement itself does not divide: compressed, it returns whole, nothing lost.

**Four. Show that the question no longer arises in its received form.** Once the grain is given back, "does the fluid blow up?" already has its answer — no, it changes state well before — and the only question that keeps a sense in their bare framework, "can the relation `u`, on a floorless continuum, diverge?", is no longer a question about the fluid. The demand is answered about the fluid; their `u` can diverge on its own, in its floorless corner, and that divergence is the proof of the separation.

# 9. The arithmetic skeleton in Lean

Lean here carries only the arithmetic of the gesture. It does not formalise fluid mechanics, and this memoir does not make it say that it would. What follows is checked by the Lean 4 kernel (repository `fbastos-spec/bastos-arc-chantiers`, branch `main`), with no Mathlib for these files; continuous integration compiles the whole repository and reports that only the axioms `propext`, `Classical.choice` and `Quot.sound` are used. In the Navier files, three statements depend on `Classical.choice`, through the supporting files: two in step 1 and the one of step 4b; the others do not use it. No statement rests on `sorry`, and no false statement is posed in place of a missing one. The full code is in the annex.

**Step 1 — their wall-less box is the residue written in space \[Lean\].** This step targets the toric topology T³ (the periodic box); the whole space R³ fails otherwise, by removal of the container relation (chapter 5). The torus has no boundary; a position and the same position one box further are the same point. Read on one axis, in whole steps (`n = L × turns + address`), this is the residue. The statements say that they write one label for two distinct positions, that a quantity read on that label does not tell them apart, that a displacement of one box is L in space and zero on their labels, and that one speed does not fix the difference of two. The wall-less box writes in space the gesture of the modulo: it keeps the property and discards the residue — here, the milieu.

**Step 2 — the invented division has no floor, and the grain stops it \[Lean\].** `the_division_passes_any_depth`: for a factor at least 2, the depth exceeds any bound, the cell passes under any floor. `a_finite_quantity_reaches_nothing`: any finite quantity, divided enough, reaches zero per cell in a finite number of steps. `nothing_is_created_nor_lost`: the shares plus what remains equal the start.

**Step 2b — the peak passes any height, the grain caps it \[Lean\].** The spike is the dual operation of the division: concentrating a finite energy into a width `1/bⁿ` makes the local amplitude grow like `E·bⁿ`. Here `b` is the integer factor by which the cell is subdivided at each step, and `E·bⁿ` the energy taken per cell; it is not the scaling of the equation, under which the total energy decreases (the supercriticality of chapter 7). `the_peak_passes_any_height`: with no floor, `E·bⁿ` exceeds any threshold `M`. `the_grain_caps_the_peak`: as soon as a grain forbids subdividing past a rank `n_max`, the amplitude stays bounded by `E·b^{n_max}`. `the_peak_creates_nothing`: the amplitude `E·bⁿ` taken over the width gives back `E`; the peak creates no energy, it is only the counterpart of a width with no floor. The infinite peak and its cap are thus welded to the same grain, written in figures.

**Step 2c — the spike forms outside the domain where the equation holds \[Lean\].** The continuous equation is derived for scales that stay above the grain (Kn ≪ 1, chapter 7). In whole numbers, after `n` subdivisions by `b` of a scale `L0`, the cell is still above a grain `g` exactly when `g·bⁿ ≤ L0`. `inside_the_domain_the_peak_is_capped`: while this holds, the peak weighed by the grain does not pass `E·L0`. `a_higher_peak_is_outside_the_domain`: a peak that passes this cap is already under the grain. `the_division_leaves_the_domain`: the floorless division leaves the domain of any finite scale in a finite number of steps.

**Step 3 — movement does not divide, it compresses and expresses \[Lean\].** `express_undoes_compress`: compressed into a cell of size `b` then expressed, the movement returns whole (`k·b/b = k`). `nothing_lost_in_compression`: nothing stays stuck on opening. `the_stored_is_recovered_entire`: the round trip returns the whole. `two_columns`: what leaves one column and what stays in it make the total, `(E − d) + d = E`; the continuum has one column, the grain keeps the other. The round trip through the neck is reversible; the total is conserved; the modulation does not make the spike, it refuses it. It counts the total: what `u` sees leave its account by viscosity is held by the grain (chapter 7).

**Step 3b — in three dimensions, energy does not hold the peak \[Lean\].** Under the scaling of their equation, the speed grows as `bⁿ`, its square as `b^(2n)`, and the volume shrinks as `b^(3n)`. `the_volume_outruns_the_square`: for `b ≥ 2` and `n > 0`, `b^(2n) < b^(3n)`. The piece can rise without its energy rising: it is the supercriticality of chapter 7, written by comparing two powers, with no quotient, so that no zero is made by rounding.

**Step 4 — a line never wears, a real wall gives way \[Lean\].** `a_line_never_wears`: with a wear of nothing per blow, any number of blows leaves nothing; this is the wall of a continuous equation. `a_real_wall_gives_way`: with a wear `w > 0` per blow, any finite endurance `W` is passed in a finite number of blows. It strikes, returns, tests and wears: it is the wall that gives way (chapters 5 and 6).

**Step 4b — the grain keeps the second column, by address \[Lean\].** An energy `E` passes to the grain by quanta `w`. Written as the corpus writes a number, `E = w × turns + address`: the turns are what the grain column has received, the address is what stays in the first, between 1 and `w`, never nothing. `the_grain_keeps_the_second_column` thus welds `Adresse.lean` to the two columns of step 3, with no modulo.

What Lean certifies: their gesture (dividing with no floor) flattens any finite quantity and lets the local amplitude grow without bound, the passage of movement through the neck is reversible, the total is conserved over two columns, and a peak above the cap is already outside the domain where the equation holds. What Lean does not certify, and this memoir does not make it say: that the fluid never breaks. That is \[Corpus\], the author's thesis (opening and chapters 2 to 6).

# 10. Answers given in advance

Each stands on a line of the memoir or on a dated fact.

**"An unforced blow-up has been proved (Alpöge and Buckmaster, announcement of 20 November 2026); so the fluid blows up."** The announcement \[F\] concerns a solution of the equations on R³ and on the torus that loses its smoothness in finite time with no external force. The memoir does not contest it: it grants it. As of 6 December 2026, the numerical certificate this proof depends on is not published \[F\]; the memoir grants them the result all the same. Better, it does not depend on it, and the argument stands as a dilemma: if `u` diverges in finite time, the mark M3 proves by contradiction that `u` is not the fluid; and even if `u` stayed smooth, the absence of grain, state and wall would keep the gap posed in chapter 1. Either way, the answer about the fluid holds.

**"So you say their proof is false."** No, the opposite. Their proof is true, without a false line — but about a floorless continuum, not about the fluid. The gap with reality does not enter the chain; it enters at the choice of object, one notch before. We do not fault a computation, we name a datum they discarded: the grain.

**"There is not just one fluid; water is not required."** Agreed, and the memoir does not require it. The beam is the universal grain: every fluid — water, nitrogen, mercury, a gas — has its own grain, its states, its walls; the continuum has none. That water is, at bottom, the relation that makes all liquid possible remains a conviction of the author, declared a Chantier, beside the proof and not beneath it (chapter 2).

**"H₂O decomposes: Lavoisier showed it."** Lavoisier's count is the memoir's: 2 + 16 = 18, nothing is lost. What is opened by force closes again, giving the energy back. It is an imposed pause, not a rupture, And where movement goes that far, at the implosion of a bubble, the pause is what absorbs the spike: water returns, tens of thousands of times a second (chapter 3).

**"Viscosity dissipates: the movement does not return whole."** What leaves the account of `u` enters the agitation of the grain. The continuum has no column to write it in, the fluid has one. The total returns (chapter 7).

**"A wall can trigger the blow-up."** The blow-up of `u`, against a line. A real wall takes the blow, returns it, fatigues and gives way; theirs can do none of this (chapter 5).

**"Physically reasonable is a technical definition."** Yes, and it bears on `u` alone. To call "physical" a property of the instrument is the mark M1, in their text (chapter 1).

**"The continuum is an excellent model of the fluid; why refuse it?"** We do not refuse it. The continuum is a good instrument as long as Kn ≪ 1 (chapter 7), and nothing here contests it there. For a 1 m wing at 100 m/s in air, the smallest scale of the eddy (about 7.7 µm) stays more than a hundred times above the mean free path (68 nm): Kn ≈ 0.009, the equation is at home there (illustrative computation). We contest one thing: that a divergence which appears only because the continuum has no floor be declared a property of the fluid. The floor is physical, it is the grain; the instrument drops it; the divergence is then the instrument's.

**"So you do not win the Clay prize."** In its letter, no, and the memoir says so in chapter 1. Clay asks to settle the regularity of `u`; this memoir answers the demand — which is about the fluid — and leaves `u` to its fate. To answer at the root is not to win the letter, and this memoir does not conflate the two.

**"The Lean skeleton is trivial, it is arithmetic."** It is, deliberately. It carries only the arithmetic of the gesture, and nothing more is claimed. The weight is on the reading. To pose in its place a large theorem that would look like a proof of fluid mechanics would be to pose a false beam, which the author forbids. A small true thing is worth more than a large false one.

# 11. Concordance of the Lean skeleton

The number after the file name is the line of the declaration in the repository (`fbastos-spec/bastos-arc-chantiers`, branch `main`, 7 December 2026). The full code of the eight files follows in the annex.

| File | Line | Lean declaration |
|---|---|---|
| `NavierStep1.lean` | 37 | `one_box_further` |
| `NavierStep1.lean` | 48 | `their_box_declares_them_one` |
| `NavierStep1.lean` | 52 | `a_field_on_their_box_cannot_tell` |
| `NavierStep1.lean` | 57 | `the_displacement_is_lost` |
| `NavierStep1.lean` | 64 | `the_end_of_the_box_is_written_zero` |
| `NavierStep1.lean` | 72 | `one_term_does_not_give_the_relation` |
| `NavierStep2.lean` | 28 | `lt_pow` |
| `NavierStep2.lean` | 40 | `the_division_passes_any_depth` |
| `NavierStep2.lean` | 44 | `a_finite_quantity_reaches_nothing` |
| `NavierStep2.lean` | 50 | `nothing_is_created_nor_lost` |
| `NavierStep2b.lean` | 29 | `the_peak_passes_any_height` |
| `NavierStep2b.lean` | 40 | `the_grain_caps_the_peak` |
| `NavierStep2b.lean` | 46 | `the_peak_creates_nothing` |
| `NavierStep2c.lean` | 30 | `inside_the_domain_the_peak_is_capped` |
| `NavierStep2c.lean` | 39 | `a_higher_peak_is_outside_the_domain` |
| `NavierStep2c.lean` | 47 | `the_division_leaves_the_domain` |
| `NavierStep3.lean` | 29 | `express_undoes_compress` |
| `NavierStep3.lean` | 33 | `nothing_lost_in_compression` |
| `NavierStep3.lean` | 37 | `the_stored_is_recovered_entire` |
| `NavierStep3.lean` | 42 | `two_columns` |
| `NavierStep3b.lean` | 24 | `the_volume_outruns_the_square` |
| `NavierStep4.lean` | 25 | `a_line_never_wears` |
| `NavierStep4.lean` | 29 | `a_real_wall_gives_way` |
| `NavierStep4b.lean` | 27 | `the_grain_keeps_the_second_column` |

24 declarations in the eight files of the skeleton.


# Annex. The Lean code of the skeleton

The eight files, as they stand in the repository. The identifiers are in English; their meaning is given in chapter 9.


## `navier/NavierStep1.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/
import LeurModulo

/-!
# Navier–Stokes, step 1 · Their periodic box is the residue written in space

The prize statement poses the fluid in the whole space or in a periodic box (the torus): in
both there is no wall. This step reads the periodic box on one axis, counted in whole steps.
A position is `n = L × turns + address`, the address from 1 to `L`, the end of the box kept as
`L`. Their box declares a position and the same position one box further to be one point.
Their writing appears only in the statements marked "they write". The file imports no Mathlib.

(a) `one_box_further`: one box further, the address is the same and the count of turns is one
    more. The two positions are two positions.
(b) `their_box_declares_them_one`: they write the same label for both.
(c) `a_field_on_their_box_cannot_tell`: any quantity read on their label takes the same value
    at both positions, whatever the quantity.
(d) `the_displacement_is_lost`: a particle carried one box further has moved by `L`; on their
    labels it has moved by nothing.
(e) `the_end_of_the_box_is_written_zero`: the last place of the box has the address `L`; they
    write 0, and glue it to the first place of the next box.
(f) `one_term_does_not_give_the_relation`: the difference between two speeds is not fixed by
    one of them: for the same first speed, two second speeds give two differences.
Nothing is assumed beyond what each statement says.
-/

namespace Bastos.ARC.Navier1

open Bastos.ARC.Adresse Bastos.ARC.LeurModulo

/-- (a) One box further: same address, one turn more. -/
theorem one_box_further (L n : Nat) (hL : 0 < L) (hn : 0 < n) :
    address L (n + L) = address L n ∧ turns L (n + L) = turns L n + 1 := by
  have hb := address_bounds L n hL hn
  have hx := helix L n
  have e : n + L = L * (turns L n + 1) + address L n := by
    rw [Nat.mul_add, Nat.mul_one]; omega
  constructor
  · rw [e]; exact address_of L (turns L n + 1) (address L n) hb
  · rw [e]; exact turns_of L (turns L n + 1) (address L n) hb

/-- (b) They write one label for the two positions. -/
theorem their_box_declares_them_one (L n : Nat) : (n + L) % L = n % L := by
  simp

/-- (c) Whatever is read on their label takes the same value at both positions. -/
theorem a_field_on_their_box_cannot_tell {α : Type} (f : Nat → α) (L n : Nat) :
    f ((n + L) % L) = f (n % L) := by
  rw [their_box_declares_them_one]

/-- (d) Carried one box further: moved by `L`; on their labels, by nothing. -/
theorem the_displacement_is_lost (L n : Nat) :
    (n + L) - n = L ∧ (n + L) % L - n % L = 0 := by
  constructor
  · omega
  · rw [their_box_declares_them_one]; omega

/-- (e) The end of the box has the address `L`; they write 0 and glue it to the next place. -/
theorem the_end_of_the_box_is_written_zero (L : Nat) (hL : 0 < L) :
    address L L = L ∧ L % L = 0 ∧ address L (L + 1) = address L 1 := by
  refine ⟨?_, Nat.mod_self L, (one_box_further L 1 hL (by decide)).1 ▸ ?_⟩
  · have := address_of L 0 L ⟨hL, Nat.le_refl L⟩
    simpa using this
  · rw [Nat.add_comm]

/-- (f) One speed does not give the difference of two. -/
theorem one_term_does_not_give_the_relation (u : Nat) (hu : 0 < u) :
    ∃ s s' : Nat, u - s ≠ u - s' :=
  ⟨0, 1, by omega⟩

#print axioms one_box_further
#print axioms a_field_on_their_box_cannot_tell
#print axioms the_end_of_the_box_is_written_zero

end Bastos.ARC.Navier1
```


## `navier/NavierStep2.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/
import Adresse

/-!
# Navier–Stokes, step 2 · The invented division has no floor; the grain stops it

Their blow-up object is a self-similar field: the scaling `u ↦ λ·u(λ x, λ² t)` divides the length
by a factor at each turn. This step reads that division on the integers, with no Mathlib. These are
arithmetic statements about division on `ℕ`; they carry the corpus reading, they do not formalise
fluid dynamics.

(a) `the_division_passes_any_depth`: for a factor `b ≥ 2`, the depth `bⁿ` exceeds any bound; the
    cell `1/bⁿ` passes under any floor. The division of their invention never ends.
(b) `a_finite_quantity_reaches_nothing`: any finite quantity `E`, divided by `bⁿ`, reaches `0` per
    cell in finite steps (below `1`, the grain, is `0`). Divided enough, the energy flattens.
(c) `nothing_is_created_nor_lost`: `k·(E / k) + E % k = E`. Dividing keeps the whole: the shares
    plus what stays equal the start. Nothing created, nothing lost.
-/

namespace Bastos.ARC.Navier2

/-- Depth grows past itself: `n < bⁿ` for `b ≥ 2`. -/
theorem lt_pow (b : Nat) (hb : 2 ≤ b) : ∀ n, n < b ^ n := by
  intro n
  induction n with
  | zero => simp
  | succ k ih =>
    have hsucc : b ^ (k + 1) = b ^ k * b := Nat.pow_succ b k
    have hmul : 2 * b ^ k ≤ b ^ k * b := by
      rw [Nat.mul_comm (b ^ k) b]
      exact Nat.mul_le_mul hb (Nat.le_refl (b ^ k))
    omega

/-- (a) The division passes any depth: the cell under any floor. -/
theorem the_division_passes_any_depth (b : Nat) (hb : 2 ≤ b) (N : Nat) : ∃ n, N < b ^ n :=
  ⟨N + 1, by have h := lt_pow b hb (N + 1); omega⟩

/-- (b) A finite quantity divided enough reaches nothing per cell. -/
theorem a_finite_quantity_reaches_nothing (b : Nat) (hb : 2 ≤ b) (E : Nat) :
    ∃ n, E / b ^ n = 0 := by
  obtain ⟨n, hn⟩ := the_division_passes_any_depth b hb E
  exact ⟨n, Nat.div_eq_of_lt hn⟩

/-- (c) Dividing keeps the whole: nothing created, nothing lost. -/
theorem nothing_is_created_nor_lost (E k : Nat) : k * (E / k) + E % k = E :=
  Nat.div_add_mod E k

#print axioms the_division_passes_any_depth
#print axioms a_finite_quantity_reaches_nothing
#print axioms nothing_is_created_nor_lost

end Bastos.ARC.Navier2
```


## `navier/NavierStep2b.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/
import NavierStep2

/-!
# Navier–Stokes, step 2b · The peak passes any height; the grain caps it

Step 2 reads the division: a finite quantity shared among `bⁿ` cells reaches nothing per cell.
This step reads the dual gesture, the one that makes their spike: a finite quantity `E` held in a
width `1/bⁿ` has a local amplitude that grows like `E·bⁿ`. These are arithmetic statements on `ℕ`;
they carry the corpus reading, they do not formalise fluid dynamics. No Mathlib.

(a) `the_peak_passes_any_height`: with no floor, `E·bⁿ` exceeds any threshold `M`.
(b) `the_grain_caps_the_peak`: once a grain forbids subdividing past a rank `nmax`, the amplitude
    stays bounded by `E·b^nmax`.
(c) `the_peak_creates_nothing`: amplitude times width gives back `E`. The peak is only the
    counterpart of a width with no floor.
-/

namespace Bastos.ARC.Navier2b

open Bastos.ARC.Navier2

/-- (a) With no floor, the local peak passes any height. -/
theorem the_peak_passes_any_height (E b : Nat) (hE : 0 < E) (hb : 2 ≤ b) (M : Nat) :
    ∃ n, M < E * b ^ n := by
  have h := lt_pow b hb (M + 1)
  refine ⟨M + 1, ?_⟩
  have hb1 : 1 ≤ E := hE
  have hle : b ^ (M + 1) ≤ E * b ^ (M + 1) := by
    have := Nat.mul_le_mul hb1 (Nat.le_refl (b ^ (M + 1)))
    simpa using this
  omega

/-- (b) A grain caps the peak. -/
theorem the_grain_caps_the_peak (E b nmax n : Nat) (hb : 1 ≤ b) (hn : n ≤ nmax) :
    E * b ^ n ≤ E * b ^ nmax := by
  have hpow : b ^ n ≤ b ^ nmax := Nat.pow_le_pow_right hb hn
  exact Nat.mul_le_mul (Nat.le_refl E) hpow

/-- (c) The peak creates nothing: the amplitude `E·bⁿ` over the width factor `bⁿ` is `E`. -/
theorem the_peak_creates_nothing (E b n : Nat) (hb : 0 < b) : E * b ^ n / b ^ n = E :=
  Nat.mul_div_cancel E (Nat.pow_pos hb)

#print axioms the_peak_passes_any_height
#print axioms the_grain_caps_the_peak
#print axioms the_peak_creates_nothing

end Bastos.ARC.Navier2b
```


## `navier/NavierStep2c.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/
import NavierStep2

/-!
# Navier–Stokes, step 2c · The peak forms outside the domain where the equation holds

The continuous equation is derived for scales that stay above the grain. In whole numbers: after
`n` subdivisions by `b` of a starting scale `L0`, the cell is still at or above a grain `g` exactly
when `g * b ^ n ≤ L0`. No division is written, no Mathlib. These are arithmetic statements; they
carry the corpus reading, they do not formalise fluid dynamics.

(a) `inside_the_domain_the_peak_is_capped`: while `g * b ^ n ≤ L0`, the peak `E * b ^ n`, weighed
    by the grain, never passes `E * L0`.
(b) `a_higher_peak_is_outside_the_domain`: a peak that passes this cap is already under the grain,
    `L0 < g * b ^ n`.
(c) `the_division_leaves_the_domain`: for `b ≥ 2` and a grain `g > 0`, the floorless division
    leaves the domain of any finite scale in a finite number of steps.
-/

namespace Bastos.ARC.Navier2c

open Bastos.ARC.Navier2

/-- (a) Inside the domain, the peak is capped. -/
theorem inside_the_domain_the_peak_is_capped (E L0 g b n : Nat) (h : g * b ^ n ≤ L0) :
    g * (E * b ^ n) ≤ E * L0 := by
  have h1 : E * (g * b ^ n) ≤ E * L0 := Nat.mul_le_mul_left E h
  have h2 : g * (E * b ^ n) = E * (g * b ^ n) := by
    rw [← Nat.mul_assoc g E (b ^ n), Nat.mul_comm g E, Nat.mul_assoc E g (b ^ n)]
  rw [h2]
  exact h1

/-- (b) A peak above the cap is already under the grain. -/
theorem a_higher_peak_is_outside_the_domain (E L0 g b n : Nat)
    (hpeak : E * L0 < g * (E * b ^ n)) : L0 < g * b ^ n := by
  by_cases h : g * b ^ n ≤ L0
  · have hcap := inside_the_domain_the_peak_is_capped E L0 g b n h
    omega
  · omega

/-- (c) The floorless division leaves the domain in a finite number of steps. -/
theorem the_division_leaves_the_domain (L0 g b : Nat) (hg : 0 < g) (hb : 2 ≤ b) :
    ∃ n, L0 < g * b ^ n := by
  have h := lt_pow b hb (L0 + 1)
  refine ⟨L0 + 1, ?_⟩
  have hle : 1 * b ^ (L0 + 1) ≤ g * b ^ (L0 + 1) :=
    Nat.mul_le_mul hg (Nat.le_refl (b ^ (L0 + 1)))
  rw [Nat.one_mul] at hle
  omega

#print axioms inside_the_domain_the_peak_is_capped
#print axioms a_higher_peak_is_outside_the_domain
#print axioms the_division_leaves_the_domain

end Bastos.ARC.Navier2c
```


## `navier/NavierStep3.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/
import Adresse

/-!
# Navier–Stokes, step 3 · The movement does not divide; it compresses and expresses

The movement of a fluid is not a fragmentation. It compresses, it expresses, and nothing is
lost in the passage. This step reads that round trip on the integers, with no Mathlib. These are
arithmetic statements; they carry the corpus reading, they do not formalise fluid dynamics.

(a) `express_undoes_compress`: packing `k` into a cell of size `b`, then releasing it, gives back
    `k`. Compressed is not destroyed, it is stored; expressed, it returns whole.
(b) `nothing_lost_in_compression`: a packed quantity leaves no remainder on release. Nothing of the
    stored movement is lost.
(c) `the_stored_is_recovered_entire`: the round trip equals the start. The energy was recorded the
    whole time, and it comes out whole through the neck.
(d) `two_columns`: what leaves one column and what stays in it make the total. The continuum has
    one column; the grain keeps the other.
-/

namespace Bastos.ARC.Navier3

/-- (a) Compression stores, expression returns. -/
theorem express_undoes_compress (k b : Nat) (hb : 0 < b) : k * b / b = k :=
  Nat.mul_div_cancel k hb

/-- (b) Nothing is lost in compression. -/
theorem nothing_lost_in_compression (k b : Nat) : k * b % b = 0 :=
  Nat.mul_mod_left k b

/-- (c) The round trip returns the whole: comprimé puis exprimé, rien perdu. -/
theorem the_stored_is_recovered_entire (k b : Nat) (hb : 0 < b) :
    (k * b / b) * b = k * b := by
  rw [express_undoes_compress k b hb]

/-- (d) Two columns: what leaves the first and what stays in it make the total. -/
theorem two_columns (E d : Nat) (h : d ≤ E) : (E - d) + d = E :=
  Nat.sub_add_cancel h

#print axioms express_undoes_compress
#print axioms nothing_lost_in_compression
#print axioms the_stored_is_recovered_entire
#print axioms two_columns

end Bastos.ARC.Navier3
```


## `navier/NavierStep3b.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-!
# Navier–Stokes, step 3b · In three dimensions the energy does not hold the peak

Shrink a piece of the field `n` times by a factor `b`, with the scaling of the equation: the speed
grows as `bⁿ`, its square as `b^(2n)`, and the volume shrinks as `b^(3n)`. The energy of the piece
is the square of the speed times the volume. The statement compares the two powers and writes no
quotient, so that no zero is made by rounding. No Mathlib. This is an arithmetic statement; it
carries the corpus reading, it does not formalise fluid dynamics.

`the_volume_outruns_the_square`: for `b ≥ 2` and `n > 0`, `b ^ (2 * n) < b ^ (3 * n)`. The piece
can rise without its energy rising: a bounded total does not stop the peak (chapter 7).
-/

namespace Bastos.ARC.Navier3b

/-- In three dimensions the volume shrinks faster than the square of the speed grows. -/
theorem the_volume_outruns_the_square (b n : Nat) (hb : 2 ≤ b) (hn : 0 < n) :
    b ^ (2 * n) < b ^ (3 * n) := by
  have hpos : 0 < b ^ (2 * n) := Nat.pow_pos (by omega)
  have hsucc : b ^ (2 * n + 1) = b ^ (2 * n) * b := Nat.pow_succ b (2 * n)
  have hmul : b ^ (2 * n) * 2 ≤ b ^ (2 * n) * b := Nat.mul_le_mul (Nat.le_refl _) hb
  have hpow : b ^ (2 * n + 1) ≤ b ^ (3 * n) := Nat.pow_le_pow_right (by omega) (by omega)
  omega

#print axioms the_volume_outruns_the_square

end Bastos.ARC.Navier3b
```


## `navier/NavierStep4.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/
import Adresse

/-!
# Navier–Stokes, step 4 · A line never wears; a real wall gives way

In a continuous equation a wall is a boundary condition: a line with no grain. It takes no blow
and keeps no trace. A real wall wears a little at each blow, and it has a finite endurance. This
step reads that contrast on the integers, with no Mathlib. These are arithmetic statements; they
carry the corpus reading, they do not formalise fluid dynamics.

(a) `a_line_never_wears`: with a wear of nothing per blow, any number of blows leaves nothing.
(b) `a_real_wall_gives_way`: with a wear `w > 0` per blow, any finite endurance `W` is passed in a
    finite number of blows. It is the wall that gives way.
-/

namespace Bastos.ARC.Navier4

/-- (a) A line never wears. -/
theorem a_line_never_wears (n : Nat) : n * 0 = 0 :=
  Nat.mul_zero n

/-- (b) A real wall gives way in a finite number of blows. -/
theorem a_real_wall_gives_way (W w : Nat) (hw : 0 < w) : ∃ n, W < n * w := by
  refine ⟨W + 1, ?_⟩
  have h : (W + 1) * 1 ≤ (W + 1) * w := Nat.mul_le_mul (Nat.le_refl (W + 1)) hw
  rw [Nat.mul_one] at h
  omega

#print axioms a_line_never_wears
#print axioms a_real_wall_gives_way

end Bastos.ARC.Navier4
```


## `navier/NavierStep4b.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/
import Adresse
import NavierStep3

/-!
# Navier–Stokes, step 4b · The grain keeps the second column, by address, with no modulo

An energy `E > 0` is handed to the grain by quanta of size `w > 0`. Written as the corpus writes a
number, `E = w × turns + address`: the turns are what the grain column has received, the address
is what stays in the first column, and it is never nothing. No modulo, no Mathlib. This is an
arithmetic statement; it carries the corpus reading, it does not formalise fluid dynamics.

`the_grain_keeps_the_second_column`: the grain column `w * turns w E` fits in `E`; the two columns
give `E` back; the first column is the address, between `1` and `w`.
-/

namespace Bastos.ARC.Navier4b

open Bastos.ARC.Adresse Bastos.ARC.Navier3

/-- The two columns, read by turns and address. -/
theorem the_grain_keeps_the_second_column (E w : Nat) (hE : 0 < E) (hw : 0 < w) :
    w * turns w E ≤ E ∧
    (E - w * turns w E) + w * turns w E = E ∧
    E - w * turns w E = address w E ∧
    1 ≤ address w E ∧ address w E ≤ w := by
  have hx : E = w * turns w E + address w E := helix w E
  have hb := address_bounds w E hw hE
  have hd : w * turns w E ≤ E := by omega
  exact ⟨hd, two_columns E (w * turns w E) hd, by omega, hb.1, hb.2⟩

#print axioms the_grain_keeps_the_second_column

end Bastos.ARC.Navier4b
```


## Supporting files

The two files the skeleton imports, so that this memoir can be read on its own: the address (`n = L × turns + address`) and their writing as a residue.


### `figure/Adresse.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/

/-!
# The address and the turns, without the modulo

The author (6 December 2026): « No modulo. We never need the modulo, never, for anything, except
to hide; and I have nothing to hide, everything to share. »

This file is the root of the corpus in Lean. It imports nothing: no Mathlib, no modulo, no
division, no 0 written in place of a closure. The address is found by the gesture of Euclid
(*Elements*, VII.1 and VII.2): take the closure away as long as more than the closure remains.
What is left is the address, from 1 to the closure, the closure kept as itself. The number of
times the closure was taken away is the number of turns.

For the closure 9: n = 9 × turns + address, the address from 1 to 9, the 9 kept as 9.

(a) `address`, `turns`: the two coordinates, for any closure b, by subtraction alone.
(b) `helix`: every number is b × turns + address.
(c) `address_bounds`: for a number n ≥ 1 and a closure b ≥ 1, the address is from 1 to b.
    It is never 0.
(d) `helix_unique`: two writings b × k + a with a from 1 to b of the same number are the same
    writing: same turns, same address.
(e) `address_of`, `turns_of`: the address of b × k + a is a, and its turns are k.
(f) `closure_kept`: the address of the closure is the closure: the address of 9 is 9, of 18 is 9,
    of 81 is 9; and ten is one turn and the address 1 (1-9-1).
(g) `computed`: the two coordinates are computed by the gesture itself, step by step: 28 on the
    circle of 8 is three turns and the address 4; 140 on the circle of 9 has the address 5.
Nothing is assumed beyond what each statement says.
-/

namespace Bastos.ARC.Adresse

/-- The gesture, counted: at most `f` subtractions of the closure b. -/
def go (b : Nat) : Nat → Nat → Nat
  | 0, n => n
  | f + 1, n => if b < n then go b f (n - b) else n

/-- The number of subtractions made. -/
def goT (b : Nat) : Nat → Nat → Nat
  | 0, _ => 0
  | f + 1, n => if b < n then goT b f (n - b) + 1 else 0

/-- (a) The address: take the closure b away as long as more than b remains. -/
def address (b n : Nat) : Nat := go b n n

/-- (a) The turns: the number of times the closure was taken away. -/
def turns (b n : Nat) : Nat := goT b n n

theorem go_spec (b : Nat) (hb : 0 < b) : ∀ (f n : Nat), n ≤ f →
    n = b * goT b f n + go b f n ∧ (0 < n → 1 ≤ go b f n ∧ go b f n ≤ b)
  | 0, n, h => by
      have h0 : n = 0 := by omega
      subst h0
      exact ⟨by simp [go, goT], fun h' => by omega⟩
  | f + 1, n, h => by
      by_cases hlt : b < n
      · have ih := go_spec b hb f (n - b) (by omega)
        have e1 : go b (f + 1) n = go b f (n - b) := by simp [go, hlt]
        have e2 : goT b (f + 1) n = goT b f (n - b) + 1 := by simp [goT, hlt]
        rw [e1, e2, Nat.mul_succ]
        exact ⟨by omega, fun _ => ih.2 (by omega)⟩
      · have e1 : go b (f + 1) n = n := by simp [go, hlt]
        have e2 : goT b (f + 1) n = 0 := by simp [goT, hlt]
        rw [e1, e2]
        exact ⟨by simp, fun h' => by omega⟩

theorem go_zero : ∀ (f n : Nat), go 0 f n = n
  | 0, n => by simp [go]
  | f + 1, n => by
      by_cases hlt : 0 < n
      · have ih := go_zero f (n - 0)
        simp [go, hlt]
        simpa using ih
      · simp [go, hlt]

/-- (b) Every number is b × turns + address. -/
theorem helix (b n : Nat) : n = b * turns b n + address b n := by
  by_cases hb : 0 < b
  · exact (go_spec b hb n n (Nat.le_refl n)).1
  · have h0 : b = 0 := by omega
    subst h0
    unfold address
    rw [go_zero, Nat.zero_mul, Nat.zero_add]

/-- (c) The address of a number n ≥ 1 is from 1 to the closure. It is never 0. -/
theorem address_bounds (b n : Nat) (hb : 0 < b) (hn : 0 < n) :
    1 ≤ address b n ∧ address b n ≤ b :=
  (go_spec b hb n n (Nat.le_refl n)).2 hn

/-- (d) Same number, same turns, same address. -/
theorem helix_unique (b k a k' a' : Nat) (ha : 1 ≤ a ∧ a ≤ b) (ha' : 1 ≤ a' ∧ a' ≤ b)
    (h : b * k + a = b * k' + a') : k = k' ∧ a = a' := by
  have key : ∀ (k k' a a' : Nat), 1 ≤ a → a ≤ b → 1 ≤ a' → a' ≤ b →
      b * k + a = b * k' + a' → ¬ k < k' := by
    intro k k' a a' h1 h2 h3 h4 e hlt
    have hm : b * (k + 1) ≤ b * k' := Nat.mul_le_mul_left b hlt
    rw [Nat.mul_succ] at hm
    omega
  have h1 : ¬ k < k' := key k k' a a' ha.1 ha.2 ha'.1 ha'.2 h
  have h2 : ¬ k' < k := key k' k a' a ha'.1 ha'.2 ha.1 ha.2 h.symm
  have hk : k = k' := by omega
  subst hk
  exact ⟨rfl, by omega⟩

/-- (e) The address of b × k + a is a. -/
theorem address_of (b k a : Nat) (ha : 1 ≤ a ∧ a ≤ b) : address b (b * k + a) = a :=
  ((helix_unique b _ _ k a (address_bounds b _ (by omega) (by omega)) ha
    (helix b (b * k + a)).symm).2)

/-- (e) The turns of b × k + a are k. -/
theorem turns_of (b k a : Nat) (ha : 1 ≤ a ∧ a ≤ b) : turns b (b * k + a) = k :=
  ((helix_unique b _ _ k a (address_bounds b _ (by omega) (by omega)) ha
    (helix b (b * k + a)).symm).1)

/-- The address on the circle of 9. -/
def addr (n : Nat) : Nat := address 9 n

/-- The turns on the circle of 9. -/
def tours (n : Nat) : Nat := turns 9 n

/-- n = 9 × turns + address, the address from 1 to 9. -/
theorem nine (n : Nat) (hn : 0 < n) : n = 9 * tours n + addr n ∧ 1 ≤ addr n ∧ addr n ≤ 9 :=
  ⟨helix 9 n, address_bounds 9 n (by omega) hn⟩

/-- (f) The closure is kept: the address of 9, of 18 and of 81 is 9, never 0; and ten is one
    turn and the address 1. -/
theorem closure_kept :
    addr 9 = 9 ∧ addr 18 = 9 ∧ addr 81 = 9 ∧ addr 10 = 1 ∧ tours 10 = 1 ∧ tours 9 = 0 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact address_of 9 0 9 (by omega)
  · exact address_of 9 1 9 (by omega)
  · exact address_of 9 8 9 (by omega)
  · exact address_of 9 1 1 (by omega)
  · exact turns_of 9 1 1 (by omega)
  · exact turns_of 9 0 9 (by omega)

/-- (g) The gesture computes: no table, no division, only the subtraction repeated. -/
theorem computed :
    address 8 28 = 4 ∧ turns 8 28 = 3 ∧ address 8 29 = 5 ∧ turns 8 29 = 3 ∧
    address 9 140 = 5 := by decide

/-- (g) 2026 is 225 turns of 9 and the address 1. -/
theorem year_2026 : address 9 2026 = 1 ∧ turns 9 2026 = 225 :=
  ⟨address_of 9 225 1 (by omega), turns_of 9 225 1 (by omega)⟩

/-- The address is never 0. -/
theorem never_zero (b n : Nat) (hb : 0 < b) (hn : 0 < n) : address b n ≠ 0 := by
  have := address_bounds b n hb hn
  omega

end Bastos.ARC.Adresse

#print axioms Bastos.ARC.Adresse.helix
#print axioms Bastos.ARC.Adresse.address_bounds
#print axioms Bastos.ARC.Adresse.helix_unique
#print axioms Bastos.ARC.Adresse.address_of
#print axioms Bastos.ARC.Adresse.turns_of
#print axioms Bastos.ARC.Adresse.nine
#print axioms Bastos.ARC.Adresse.closure_kept
#print axioms Bastos.ARC.Adresse.computed
#print axioms Bastos.ARC.Adresse.year_2026
#print axioms Bastos.ARC.Adresse.never_zero
```


### `figure/LeurModulo.lean`

```lean
/-
Copyright (c) 2026 Filipe Bastos. Released under the CC BY 4.0 license.
Authors: Filipe Bastos
Bastos.ARC · Architecture of Relational Coherence · https://bastosfilipe.com
ORCID 0009-0003-6671-1323 · Lean formalisation with Claude (Anthropic).
-/
import Adresse

/-!
# Their modulo, named and measured against the address

The corpus does not use the modulo (`Adresse.lean` is written without it). This file is, with
`LaMarche.lean`, the only place where it appears, under their name, as the object that is
criticised. It states exactly
what their two operations, `n % b` and `n / b`, do to the two coordinates of a number.

Write n = b × turns + address, the address from 1 to b, the closure b kept as b.

(a) `their_remainder`: their `n % b` is the address, except when the address is the closure:
    there they write 0.
(b) `their_quotient`: their `n / b` is the number of turns, except when the address is the
    closure: there they count one turn more.
(c) `the_closure_is_moved`: so, at the closure, the b is taken out of the address and counted
    as a turn, and 0 is written in its place. Everywhere else the two writings agree.
(d) `nine_written_zero`: for 9, 18 and 81 they write 0; the address is 9.
(e) `zero_hides_the_closure`: from their `n % 9` alone, the 9 and the 18 cannot be told apart,
    and neither can be told apart from « nothing »: all three are written 0. The address and
    the turns tell them apart.
Nothing is assumed beyond what each statement says.
-/

namespace Bastos.ARC.LeurModulo

open Bastos.ARC.Adresse

/-- (a) Their remainder is the address, with the closure written 0. -/
theorem their_remainder (b n : Nat) (hb : 0 < b) (hn : 0 < n) :
    n % b = if address b n = b then 0 else address b n := by
  have hx := helix b n
  have hbd := address_bounds b n hb hn
  by_cases h : address b n = b
  · rw [if_pos h]
    rw [h] at hx
    have e : n = b * (turns b n + 1) := by rw [Nat.mul_succ]; exact hx
    rw [e]
    exact Nat.mul_mod_right b _
  · rw [if_neg h]
    have hlt : address b n < b := by omega
    have e : n % b = (b * turns b n + address b n) % b := by rw [← hx]
    rw [e, Nat.mul_add_mod, Nat.mod_eq_of_lt hlt]

/-- (b) Their quotient is the turns, with one turn more at the closure. -/
theorem their_quotient (b n : Nat) (hb : 0 < b) (hn : 0 < n) :
    n / b = if address b n = b then turns b n + 1 else turns b n := by
  have hx := helix b n
  have hbd := address_bounds b n hb hn
  by_cases h : address b n = b
  · rw [if_pos h]
    rw [h] at hx
    have e : n = b * (turns b n + 1) := by rw [Nat.mul_succ]; exact hx
    have e2 : n / b = (b * (turns b n + 1)) / b := by rw [← e]
    rw [e2]
    exact Nat.mul_div_cancel_left _ hb
  · rw [if_neg h]
    have hlt : address b n < b := by omega
    have e : n / b = (b * turns b n + address b n) / b := by rw [← hx]
    rw [e, Nat.mul_add_div hb, Nat.div_eq_of_lt hlt]
    rfl

/-- (c) At the closure, the b leaves the address, is counted as a turn, and 0 is written. -/
theorem the_closure_is_moved (b n : Nat) (hb : 0 < b) (hn : 0 < n) (h : address b n = b) :
    n % b = 0 ∧ n / b = turns b n + 1 := by
  refine ⟨?_, ?_⟩
  · rw [their_remainder b n hb hn, if_pos h]
  · rw [their_quotient b n hb hn, if_pos h]

/-- (c) Away from the closure, the two writings agree. -/
theorem same_away_from_the_closure (b n : Nat) (hb : 0 < b) (hn : 0 < n) (h : address b n ≠ b) :
    n % b = address b n ∧ n / b = turns b n := by
  refine ⟨?_, ?_⟩
  · rw [their_remainder b n hb hn, if_neg h]
  · rw [their_quotient b n hb hn, if_neg h]

/-- (d) For 9, 18 and 81 they write 0; the address is 9. -/
theorem nine_written_zero :
    (9 % 9 = 0 ∧ 18 % 9 = 0 ∧ 81 % 9 = 0) ∧ (addr 9 = 9 ∧ addr 18 = 9 ∧ addr 81 = 9) :=
  ⟨by decide, closure_kept.1, closure_kept.2.1, closure_kept.2.2.1⟩

/-- (e) Their 0 hides the closure: 0, 9 and 18 have the same remainder; the 9 and the 18 have
    the address 9 and different turns. -/
theorem zero_hides_the_closure :
    (0 % 9 = 9 % 9 ∧ 9 % 9 = 18 % 9) ∧ (addr 9 = 9 ∧ addr 18 = 9 ∧ tours 9 ≠ tours 18) := by
  refine ⟨by decide, closure_kept.1, closure_kept.2.1, ?_⟩
  have h9 : tours 9 = 0 := turns_of 9 0 9 (by omega)
  have h18 : tours 18 = 1 := turns_of 9 1 9 (by omega)
  omega

end Bastos.ARC.LeurModulo

#print axioms Bastos.ARC.LeurModulo.their_remainder
#print axioms Bastos.ARC.LeurModulo.their_quotient
#print axioms Bastos.ARC.LeurModulo.the_closure_is_moved
#print axioms Bastos.ARC.LeurModulo.same_away_from_the_closure
#print axioms Bastos.ARC.LeurModulo.nine_written_zero
#print axioms Bastos.ARC.LeurModulo.zero_hides_the_closure
```

# Corrections and evolution

Nothing is erased; additions are dated.

**Version 0.8 (7 December 2026).** After a sixth outside audit, of which only the recomputed figures are kept. The author's reading in chapters 3, 7 and 10: the implosion of a bubble (Rayleigh, 1917; sonoluminescence) is the very experiment of the memoir, the equation diverges there and water passes through a pause, which is one more floor; the scribe had first read it as an exception. Additions to chapter 7: Constantin, Ignatova and Vicol (17 September 2026) and Bastounis, Circelli and Hansen (6 October 2026); the four floors of water, in figures, as an illustrative computation. Addition to chapter 10: the Knudsen number of a wing. Three Lean files added, steps 2c, 3b and 4b (five statements); chapter 9 says which statements depend on `Classical.choice`. In the French text, the long dashes, contrary to the rule of the corpus, are removed. Not taken up, for lack of verification: Hertz, Wilson, superfluid helium, supercritical fluids, Maxwell 1879, Caffarelli, Kohn and Nirenberg, Golse and Saint-Raymond.

**Version 0.7 (6 December 2026).** After a fifth outside audit and precisions from the author. Additions: what the memoir criticises (the question and the conclusion, not the equation), in chapter 1; two admissions, that of OpenAI's announcement of 8 September 2026 and that of Leray in 1934, in chapter 7; the address of Volume 8, chapter 12, for dissipation; the precision on `b` in step 2b; a Lean step 4 (a line never wears, a real wall gives way); the two supporting files in the annex. Corrections of the scribe's faults: the announcement of 20 November would refute A and B and establish C and D (v0.5 wrote "statements A and B"); the sentence on cavitation promised a return "in an instant" that the author never asserted: the pause has no fixed duration, as for vapour.

**Version 0.6 (6 December 2026).** After a third outside audit. Corrections of the scribe's faults: two remnants of "water, the one real fluid" in section 0 (0.3 and 0.4), aligned with chapter 2; "three files" and "chapter 8" in the concordance and annex, corrected to four and 9; the file `NavierStep2b.lean` receives its header, description and closing, and reuses the lemma of step 2 (statements unchanged). The abstract and chapter 1 say of their proof "it is granted", as chapter 7 does. The comment of `NavierStep3.lean` still said "the one fluid": corrected. Two Lean statements added: `the_peak_creates_nothing` (step 2b) and `two_columns` (step 3); the word "reversible" is kept for the passage through the neck, "conserved" for the total. Additions: Chapman and Enskog on the truncation (chapter 7); Aristotle on the minimal magnitude (chapter 2); "compress" and "incompressible", with the speed of sound and Joukowsky (chapter 4); Navier 1823 and Stokes on the wall (chapter 5).

**Version 0.5 (6 December 2026).** Addition to chapter 7: "With force or without, one answer", which sets side by side the announcement of 8 September 2026 (with force) and that of 20 November 2026 (without force), and answers them by the same reading. Chen and Hou reference completed (arXiv 2022, PNAS 2025). Nothing else is changed.

**Version 0.4 (6 December 2026).** After a second outside audit, reread in the logic of the memoir. No thesis is withdrawn. Additions: "physically reasonable" read as the mark M1 in the statement itself (chapter 1, in place of the precision of v0.3); water does not decompose, a pause is imposed on it, with the count 2 + 16 = 18 (chapter 3); the wall of a continuous equation is a line, not a wall (chapter 5); dissipation as the address discarded by the continuum and kept by the grain (chapter 7); four answers given in advance. The result of 20 November 2026 is granted, its certificate not being published at that date. No Lean statement is changed.

**Version 0.3 (6 December 2026).** After an outside audit the same day. Chapter 2, "One fluid: water", becomes "Every fluid has its grain": the beam is the universal grain (every fluid has its grain, its states, its walls), and water is the archetype through which the author reads, not the necessary substrate; the conviction "no liquid without water" is set as a Chantier, beside the proof. Additions: the precision on "physically reasonable" = bounded kinetic energy (chapter 1); the Knudsen number, Planck's grain and Leray-cavitation (chapter 7); the T³ precision for step 1 (chapter 9); a Lean step 2b (the peak passes any height with no floor, the grain caps it); the answer to Alpöge-Buckmaster recast as a dilemma. Numbering corrected. No earlier Lean statement is changed.

**Version 0.2 (6 December 2026).** Spine "answered, about the fluid": Clay's demand names the fluid, and their proof of the blow-up is true but about a floorless continuum, not about the fluid.

**Version 0.1 (6 December 2026).** First drafting, on the "rendered moot" model of the three other corpus proofs.
