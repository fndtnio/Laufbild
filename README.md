# Laufbild — mechanisms, shown

One-off films of biological mechanisms, for teaching. The first viewer is the
author. Not a language: the Hamburg languages say what is true; a film says
**look here, now**. A film is declared, all of it, like prose.

## The three rules

1. **A film is a view of named files.** Every scene says which model and which
   rule it is a view of (`of:`), with a link once pictures exist.
2. **Captions before pictures.** A film starts as a script (`films/<name>.script.md`):
   one sentence per scene. The script is reviewed and corrected before anything is
   drawn. A wrong sentence is cheaper than a wrong animation.
3. **Past the models is marked, and it splits two ways.** A scene that draws what no
   file says is marked in the script and listed on the closing card; a film never fills
   a hole quietly. **BEYOND** is dashed and means *nobody has this*. **SOURCED** is
   solid blue, carries a citation, and means *somebody has this and we do not*. The
   difference is a paper.

### A third register: **ANALOGY**

Solid and dashed are not enough. A film may borrow a made object — a switch, a lever,
a valve — to give a mechanism a shape before the parts arrive. That is neither a
picture of a model nor a hole in one, and dashing it would file it wrongly, as
something real that nobody has modelled. An analogy is marked **ANALOGY** in the
script, drawn flat and grey on its own bordered panel inside the stage, and listed on
the closing card in a list of its own, apart from the holes. The rules it comes with:

- Never dashed, and never drawn in the film's own cast. Its own panel, or not at all.
- It may not settle a question the models leave open. If the models are silent, the
  analogy is silent too, or it draws both answers and says so (the brake film does
  both: scene 0 leaves out the spring, scene 16b draws two broken switches).
- A name born in this register stays in it. Naming a pattern is cheap and useful, but
  the name is not a glossary term until a model declares it and a checker can test it.
  See the brake script's review notes for the chain that earns one.

### A fourth register: **SOURCED**

Added 2026-11-13, and **forced by the film's own text rather than by an idea.** Five
BEYOND marks in the brake film were already apologising in parentheses — *"from
structure work"*, *"known from structures, not modelled here"*, *"the structural
story"* — and the corner badge had grown a defensive clause: *dashed · not in any model
here (which is not the same as unknown)*. A register that needs a parenthesis to stop
being read wrongly is the wrong number of registers.

Because **BEYOND means two things and only looks like one.** *Nobody knows this* and
*we have not modelled this* are opposite situations with the same dash, and the second
one is a to-do list while the first is a frontier. Drawing a 1.9 Å crystal structure
dashed tells a reader that knowledge runs out there. It does not. **Our files do.**

**SOURCED** is for a claim that is established in the literature and absent from every
Hamburg model. The rules it comes with:

- **It carries a citation or it is not this register.** A DOI, and what the paper
  actually says — enough that a reader can check it in a minute. The film's `scene()`
  **throws** on a `sourced` with no `cite`, so this is enforced rather than hoped, the
  same way Nordstern refuses a `src` mapping without a quote. No paper, no blue: it
  stays dashed, and the dash now says it is a candidate waiting for one.
- **Solid, never dashed.** Dashing says *uncertain*; this is not uncertain, it is
  unmodelled. Drawn solid in blue (`#4f7fb3`), which is not a cast colour in the
  brake film.
- **One citation is not a consensus.** Where the literature holds more than one account
  of the same thing, SOURCED draws one and the caption names the others. This rule
  exists because of a live case: *what the brake is* has at least three published
  answers — a steric contact in cis, a positional one in trans that the ligand separates,
  and a catalytic one where JH2 phosphorylates Ser523 and Tyr570. The film drew the
  first and recorded nowhere that it was a choice.
- **It never quietly becomes solid ink.** The day a model says it, the mark comes off
  and the line turns ink — and *that is a finding to record on the closing card*, not a
  tidy-up. It is the test bench's unit of progress.
- **Its list is the backlog worth acting on first.** The closing card now carries three
  lists. Dashed items may need a new rung or a new language. Blue items need neither:
  somebody already did the work and wrote it down, and a model could say it today.

### What the test bench found, 2026-11-13 — the biggest one so far

Three papers arrived after the film was drawn, and between them they **overturned the
premise act I was built on** and **confirmed the frame the film had guessed**. Both
directions in one day, which is the clearest argument yet that a film is a test and not
an illustration.

**Overturned.** The film opened act I with the two receptors already standing together,
citing a crystal structure of the receptor's extracellular piece. Counted one molecule at
a time on living cells, at the density a real cell carries, **EpoR is monomeric before
the hormone** — 100% monomers, 50% dimers after Epo (Abraham 2024), with the same answer
across three receptors (Wilmes 2020). Scenes 3 and 6 were rebuilt.

**Confirmed.** Scene 7 had each wedge choosing between its own arm and the other wedge,
and the wedges taking each other at the release. That is the supported mechanism: JAK2
**dimerises through its pseudokinase domain**, and oncogenic JAK2 drives
ligand-independent receptor dimerisation through that same domain (Wilmes). The film had
it right and a redraw against an older study of a different receptor had it wrong; the
redraw lasted one day.

**And the mechanism that replaced the old one is arithmetic rather than geometry**, which
is a better film. Three weak holds — the two pseudokinases, the chains at the membrane,
and the hormone — added against a distance. Any two are not enough; all three are. The
hormone adds binding energy; V617F strengthens the first hold; **both move the same
quantity, which is how much of the time two receptors are together.** The film's own
closing line about the brake, *a rate of staying, never a bolt*, turns out to describe
the entire scene and not just the brake.

**Three register findings came out of the same day**, and they are in the fourth
register's section above and in the brake script: `BEYOND` was carrying two jobs; a
citation that is a *model* rather than a *measurement* has no mark of its own; and *one
citation is not a consensus* — a rule written two days earlier, which caught the redraw.

## What the chemistry can do, and what that allows

**This is the test bench's results file**, and it used to be a working note apologising
for not having a home. As of 2026-11-10 it has one, because the direction of work
changed: films are no longer downstream of the models, they are how the models get
tested, and what a film finds is the output. This section is where the findings
accumulate — the constraints, the moves, the patterns, and the coverage table that
decides which film gets made next. It is still not checked by anything and no Hamburg
model declares it, which is the honest status of any result before it becomes a rung.

**The premise.** A mechanism is only hard to follow while it looks like a list of facts
with names attached. It stops being hard the moment you know what the builder was *not
allowed to do*. The constraints are few, so the moves are few, so the patterns are few,
and the whole of a mechanism is one of those patterns plus a list of identifiers. A film
should teach the pattern and spend as little as possible on the identifiers.

### The prohibitions — what makes it a problem at all

1. **No wires.** Nothing is addressed. A thing reaches only what it bumps into, so every
   signal is local, or is carried by something that drifts.
2. **No names.** There is no lookup. Specificity is shape: a thing acts on what it fits.
3. **No commands.** Nothing is told to happen. There are only rates, and everything that
   can happen is happening at once, at its own rate, with no clock and no order.
4. **No free energy.** Anything uphill — building, pumping, holding a state against
   decay — is being paid for, usually in ATP.
5. **No clean erase.** Nothing un-happens. "Off" is a second mechanism, costing about
   what the on cost. It is never the absence of on. (The brake film's scene 13 is this
   rule catching the rulebook out.)
6. **Nothing is held still.** Heat is shaking every bond apart. A hold is not a state, it
   is a rate of staying.

### The moves — the whole instruction set

1. **Change a shape.** Bind here, and the thing sits differently over there.
2. **Change adjacency.** Bring two things together, or keep them apart: tethers,
   scaffolds, compartments, membranes.
3. **Make more, or less.** Transcription and translation. Slow: minutes to hours.
4. **Destroy.** One-way, costs energy, and the only true reset.
5. **Mark.** Hang a small group on — a phosphate, a methyl — and change what fits. It is
   reversible only where there is an eraser, and the eraser is a separate mechanism.
6. **Change how much is free.** Sequester, buffer, dilute, concentrate.
7. **Cut.** Edit a chain, irreversibly, and keep the pieces.

### What the moves allow — the patterns, and where the naming goes

A pattern is a sentence written in those moves, and the useful ones recur. The question
the prohibitions force again and again is *how do you get a brake off when you are not
allowed to reach in and pull it?* Each answer is a different pattern:

- **Trade it** — give the brake something it would rather hold (moves 1 and 2). The
  brake film's switch; proposed name *Griffwechsel*. Nothing broken, spent or made.
- **Destroy it** (move 4), **mark it** so it no longer fits (move 5), **sequester it**
  (move 6), or **cut it off** (move 7).

Those four are listed as slots, not claims: nothing here has been checked against a
file. A name only becomes a term when a model declares it and a checker can test it —
the chain for that is in `films/jak2-brake.script.md`, in the review notes.

### Coverage — which moves have actually been filmed

**The move list is the matrix, and it is how the next film gets chosen.** Before starting
one, say which moves it exercises that no existing film does. The rule is borrowed from
Prüfstand, where the same discipline governs which paper enters the corpus: *selection is
by structural diversity, not prestige.* An interesting mechanism that re-exercises three
moves already covered teaches the reader something and teaches the languages nothing.

| move | covered by |
|---|---|
| 1. change a shape | `jak2-brake` — the brake is the whole film |
| 2. change adjacency | `jak2-brake` — the hormone, and the trade |
| 3. make more, or less | `jak2-brake` — scenes 10-12, the survival programme |
| **4. destroy** | **`nfkb-ikb`, next** |
| 5. mark | `jak2-brake` — Y1007, and scene 13 is the eraser |
| **6. change how much is free** | **nothing yet** |
| **7. cut** | **nothing yet** |

**Four of seven after one film.** `destroy` is next and the case picks itself: the brake
film's review notes already name IkB as the contrast — *"a brake can also be destroyed
rather than traded, as IkB is, and that is a different pattern wanting a different
name."* Same question as the first film, *how do you get a brake off when you are not
allowed to reach in and pull it*, and a different answer, which is the only way the first
film's name comes to mean anything. It exercises **4** and should also exercise **3**,
since IkB's own transcription is the negative feedback that makes the system oscillate —
so it will put Schaltwerk's creation and destruction rung in front of a reader for the
first time.

### Why the names are the last thing, not the first

Chemistry is the language. A pattern is the high-level code. *JH2*, *Y1007*, *V617F* are
identifiers — and worse than the ones in an undocumented codebase, because there was no
author and no intent to recover. They were assigned by whoever got there first, in
whatever order, by the people reading rather than the one writing. Some carry an address
(*Y1007* is the tyrosine at position 1007) but none carries a meaning.

So the rule for a film: **name a part only where the name does work.** Drop the label,
keep whatever fact the label was carrying. *JH2* goes; "a second part of the same chain,
shaped like a kinase and unable to work as one" stays, because that fact is the whole
reason the brake exists. Where a name cannot be dropped without losing a fact, the fact
needed a sentence and never needed the name.

The test, and it is falsifiable: scene 0 of the brake film contains no biological word at
all. If a reader who has never studied biology can say back what the problem is after
those three frames, the film has earned the twenty-four that follow. Run it before
drawing the next one.

**This argument has an ancestor and it should be cited.** Yuri Lazebnik, *Can a biologist
fix a radio? — Or, what I learned while studying apoptosis* (Cancer Cell,
2002;2(3):179–182), made it as satire: a lucky postdoc finds a wire and names it the
**Serendipitously Recovered Component**, a rival lab finds the **Really Important
Component**, and the switch that decides which of the two matters becomes the
**Undoubtedly Most Important Component**. The joke is that every one of those names
records *who found it and how surprised they were*, and none records what it does. That
is the same observation as the paragraph above, twenty-four years earlier and funnier.
What follows is where the essay leads, and where it stops.

### What kind of system this is — the radio, and why it is really an FPGA

**Lazebnik's radio.** The essay cited above runs a thought experiment: take an old
transistor radio, about a hundred components, comparable to a signal transduction
pathway, and let biologists fix it. They obtain working radios, classify the objects
inside by shape and colour, test whether changing the colours matters, then remove
components one at a time. Eventually everything is catalogued, every removal is
documented, and only then does anyone ask whether this can repair the radio. Sometimes
it can — if a component is black and smells of burnt paint, replace it. *"The success of
this approach explains the pharmaceutical industry's mantra: 'Give me a target!'"*

His diagnosis is language. A biologist's diagram puts a favourite protein in the middle
with two-way arrows to everything, which is *"usually useless for a quantitative
analysis"*; the prose is *"not unlike that used by stock market analysts."* An
engineer's diagram follows invariable rules, so it is unambiguous, it carries each
component's parameters rather than its colour, and — the sentence worth keeping — the
shared notation lets an engineer *"identify familiar patterns or modules (a trigger, an
amplifier, etc.) in a diagram of an unfamiliar device."* **That sentence is what
Schaltwerk's `switch` line is for**, and it is a reasonable claim that the rung is a
small instance of what the essay asked for.

**The part of the essay that matters most is the part least quoted.** The radio has
tunable components. It can be broken by being mistuned, and mistuning is *"not reflected
in their appearance or their connections."* Not in the parts list. Not in the wiring
diagram. Lazebnik raises this as a complication and moves on.

**It is not a complication. It is the architecture, and this is where the radio stops
being the right object.** A radio is fixed-function: its circuit diagram determines its
behaviour completely, which is exactly why his engineer can fix it. The engineer's real
advantage is not only that the notation is shared — it is that **the artefact holds
still.** Biology's does not, and a better analogy for that is a **field-programmable gate
array**.

An FPGA is two things at once. There is a **fabric** — logic blocks and the routing
between them, fixed at manufacture — and there is a **configuration** loaded onto it,
which decides what circuit the fabric currently *is*. The same chip is a different machine
depending on what was loaded. Reading the fabric tells you the space of possible circuits;
it does not tell you the circuit. And the configuration can be rewritten while the device
runs.

Every clause of that is the thing the radio cannot say:

- **Same fabric, different machine.** One genome; a neuron and a hepatocyte.
- **The wiring is itself state.** Which proteins are present, where, in what modification
  state, with what accessible on the chromatin — none of it readable from the parts list,
  all of it deciding what the parts list does. Lazebnik's mistuned capacitor is a footnote;
  here it is the larger half of the device.
- **Reconfiguration at runtime.** Differentiation. The fetal-to-adult haemoglobin switch.
  Immune memory. The device rewrites itself and keeps running.
- **And a *group* of them.** Not one chip but very many, each loaded differently, signalling
  to each other, with the behaviour of the ensemble not recoverable from any single one —
  which is the step from a cell to a tissue, and the step this family has not taken.

**What this says about the shape of the Hamburg languages, which was not designed from the
analogy but fits it.** Strangschrift describes what the fabric is made of. Schaltwerk is
the netlist: which agents can meet and what changes when they do, declared as rules and
deliberately without rates. Strombild is the running state: quantities over time, with
rate laws. **The reason the middle two do not
merge is not an oversight.** A netlist and a signal trace are different artefacts and
always will be; you do not compose them, you run one on the other.

And Schaltwerk already demonstrates the analogy without naming it. `jak2-brake` and
`jak2-v617f` are **the same rulebook differing in one `mix` line**, and a test enforces
that they stay that way. The rules are the fabric. **The mix is the bitstream.** Same chip,
different configuration, different machine — which is also the file's own claim about the
disease: *"polycythemia vera is not a new mechanism, it is the old mechanism with the brake
rule missing its precondition."*

**What the analogy costs, stated so it is not just flattering.** If most of what a cell is
at any moment is configuration rather than fabric, then a parts list and a wiring
diagram — which is most of what molecular biology produces, and most of what a rule file
holds — describe the *space* of machines rather than the one in front of you. That is a
reason to be modest about what any declared rulebook can predict, and it is the same
composition problem the obstacle register carries as unanswered.

**One last thing, from Lazebnik's own figure caption.** The circuit diagram printed beside
the radio is not that radio's: *"the diagram of the radio was lost, which, in part,
explains why the radio remains broken."* He meant it as a joke. It is the whole problem.
Biology's diagram was never drawn — no author, no intent to recover, which is the sentence
this note already uses about identifiers — and an FPGA with no bitstream listing and no
netlist is not a device you read, it is a device you have to infer.

## Form

Stepped scenes, not video. Each scene animates in from the last, stops, shows its
caption, waits for next. One exception, used twice: a frame may hold a *loop*, a short
cycle of worlds the film replays while the reader stays there — the brake film's scene 4
("let go, and again") and scene 6 ("nothing is holding it"). Both are there because the
sentence they carry is one a still frame cannot say: *this keeps happening*, and
*nothing is holding it still*. A loop never advances the scene; its caption says it is running. Plain HTML + SVG in the family's paper theme, one file per
film, no framework. The only shared code is a scene list (caption + draw); anything
more general waits until three films force it.

How the first film is built, for the second to steal: each scene **declares a world**
(where every part is, which state it is in, where the camera points); a `layout()`
turns a world into keyed SVG primitives; the stage tweens primitive-by-primitive
between the last world and the next (numbers and colours blend, everything else
snaps, an id that vanishes fades). A phosphate always sits on a named host, so a
transfer is a tween of its host. The camera is a primitive like any other, so a zoom
is not a special case.

## Films

- **Next: `nfkb-ikb` — a brake that is destroyed rather than traded.** Chosen by the
  coverage table above, not by interest: it is the first film to exercise **destroy**,
  and it is the contrast case that earns the first film's pattern name. Not started.
- `films/jak2-brake.script.md` — the brake (healthy / one letter / the seam): the script.
- `films/jak2-brake.html` — the film of it: 40 frames over scenes 0 to 24, stepped,
  `?scene=N` opens one (`?scene=0`, `?scene=16b`, `?scene=4&sub=3`). Serve the Hamburg root (`./serve.sh`) so the "a view of" links
  reach the sibling players.
  **Scene 0 is the opening act and is four frames**, not a prologue to skip: the
  whole-body loop the mechanism serves, then the one step of that loop that happens
  inside a cell, then the analogy switch in two — which poses the problem and stops one
  move short of solving it, because the solving is the film's own job. Every act including this one has a
  button in the header — act 0 did not, which made the opening unreachable once you had
  left it.

## Review

**A film is finished when a second reader can say the mechanism back, and that reader
is the only instrument that measures it.** Rule 2 already says the author is the first
test subject; the author is also the one person who cannot be a fresh one. So outside
notes are a measurement this project needs, not a courtesy it tolerates.

The contract is **report, don't rewrite**, and the reason is the registers. The
register-correct sentence is reliably the clumsier one — "no model here says how the
brake lets go" against "the brake lets go" — so a well-meant edit upgrades a hole into
a fact, which is rule 3 broken from the outside by someone trying to help. A reader
reports; the author decides which register the fix belongs in.

The machinery is deliberately one form and no wiki. Films have single authors and a
voice; "anyone may edit" is a property that would have to be undone by hand, and a
GitHub wiki would sit outside the repository's history, which contradicts *the repo is
the artifact*.

- Every scene carries a **something wrong here?** link under the next button, which
  opens `.github/ISSUE_TEMPLATE/film-note.yml` with the film, the scene and a permalink
  back to it already filled in. Readers notice while reading, so that is where the
  button has to be.
- `CONTRIBUTING.md` is written for someone with neither git nor biology: what a useful
  note looks like, why *"I lost it in scene 9"* is a complete report, and the three
  registers in plain language.
- Two labels do the routing the project already needs. **`script`** — the sentence is
  wrong or unclear; fix it, redraw if the drawing was the problem. **`finding`** — the
  film is right and *the model* is wrong, or has no way to say the thing at all. Since
  Laufbild is the family's test bench, `finding` is the output and goes to the model's
  own repo with the rung it needs, exactly like the closing card's two lists.

Reviewing needs a free GitHub account, once, and nothing else. No write access to this
repo is involved — filing an issue never required it.
