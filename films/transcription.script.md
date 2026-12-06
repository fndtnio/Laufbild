# Transcription — a Laufbild script

**STATUS: script only, for review. Nothing drawn.** Captions before pictures; a wrong
sentence is cheaper than a wrong animation.

**This is the first film of the second kind** — a **process film**, added to the spec on
2026-11-29. It has no Nordstern slug, no Rückgrat spine and **no `status` field
anywhere**, so where a frame rests on one paper the caption says `one paper` in words.

**This script is a view of four models**, which is what a process film has instead of a
spine (`PROCESS.md`, stage 2):

| model | what it contributes |
|---|---|
| `strangschrift regulatory-circuit` (rung 10) | who can regulate whom |
| `schaltwerk transcription` (rung 10b) | a polymerase reading one base at a time |
| `strombild gene-express` | how much accumulates, and a latch |
| `strangschrift chromatin` (rung 11) | a door that can be shut |

**And the acts are not a disease's acts.** A disease film runs *healthy · the break ·
the consequence*. Nothing breaks in transcription, so this one runs:

**I — the cartoon, drawn as fairly as we can draw it, which means drawing our own
models.** **II — the correction: measurements that show the cartoon is not merely
simplified but wrong.** **III — what nobody has.**

**Act I is deliberately our own four files rather than a textbook's sentences.** That is
the point and the risk: every blue mark in Act II is therefore a finding **against this
family**, which is the test bench working, and it means the film never states the
textbook account in a textbook's words. Recorded as a hole in the lit pass.

**Five of Act II's nine findings are preprints.** Labelled in every frame that uses one,
and said again on the card.

**Stakes, borrowed and not claimed.** Nordstern holds **19 records whose stated mechanism
runs through transcriptional control, nine of them rated `mechanism: established`**
(gaps.md #260). This film points at them and owns none of them. The two places where
changing transcription *is* a treatment — APL, and the undruggable fusion factors of
`ewing-sarcoma` and `rhabdomyosarcoma` — are named in Act III and treated in their own
films.

**Literature pass:** `films/transcription.lit.md`, 2026-11-29, plus one addition on
2026-11-30 (the nuclear-export review for I/0). Every citation below is abstract-only;
no full text was read.

**THE FILM NO LONGER NAMES THE MODELS TO THE READER — 2026-11-30, and it is a standing
change.** The `of:` lines stay in this script, which is the audit trail, and every one is
still verified against the real file. But the film's own captions and canvas labels no
longer say *strangschrift* or *schaltwerk* or *strombild*, because **a reader who came to
learn what transcription is has no idea what those words mean** and the sentence that
contains one teaches nothing. Where a caption needs to refer to its own source it says
*the picture* or *the working model behind this scene*. The **closing card keeps the
model names in full** — the card is the backlog and its reader is us, not them.
What did **not** change: the registers. Dashed still means nobody has it, blue still
means somebody measured it, grey is still an analogy, and the tag strip now explains
those three in reader's words instead of in the family's.

---

## Act I — Transcription Overview

### I/0 · Transcription
**SOURCED** `10.1080/15476286.2023.2293339` *(review, RNA Biology 2024)* — the nucleus and the cytoplasm as two separate rooms, and the pore between them as a filter. **No picture in this family has any notion of *where* anything is**, so the most ordinary fact in the film is already past all of them. Delete this line and the blue goes away.
*Caption:* A cell needs a new protein made, to carry oxygen, to digest a sugar, to hold a cell wall together. The
instructions for making it are written in the DNA, and the DNA is shut inside the
nucleus.

While the nucleus contains the DNA and instructions for creating proteins, it can not create them directly, so it makes a temporary structure, called mRNA that can leave the nucleus to then be created in a process called **translation** in a different part of the cell. 

**This process is transcription.**  This film is about how the cell
decides which instruction to transcribe, when, and how many times.

### I/1 · "A factor finds its site, and the gene is read"
`of:` strangschrift `regulatory-circuit` — `motif trig = CACGTG`, `factor signal recognizes trig`
*Caption:* A protein called a transcription factor recognises a
short stretch of DNA — here six letters, `CACGTG` — binds it, and the gene downstream is
read. A lock and a key. 

### I/2 · The whole wiring diagram, computed by searching
`of:` strangschrift `regulatory-circuit` — `circuit net = wire(switch, target)`
*Caption:* Now the useful trick. A factor is itself made by a gene — `factor swf
recognizes swbox from switch` — so one gene's output is the next gene's operator. Wire
those up and you get a circuit, and the model **computes** it from three facts: a factor
recognises a motif (declared), a factor is made by a gene (declared), and **that motif
occurs in that gene's promoter — which is a search.**

Three edges fall out. The signal reaches `switch`. `switch` makes a factor that binds
`switch`'s own promoter — **a gene whose product keeps its own promoter occupied.** And
`switch` reaches `target`.
*Note:* The model's own comment calls this step *"just the topology of who can regulate
whom"* and *"the grep."* **Hold that word. Act II is about what the grep gets wrong.**

### I/3 · One letter at a time  · **loop**
`of:` schaltwerk `transcription` — `initiate`, `read_T`, `read_A`, `read_G`, `read_C`, `terminate`
*Caption:* Inside the gene, this is the event. A polymerase takes hold at the first
letter, reads the letter underneath it, writes the letter that answers it onto a growing
transcript, and steps on. T answers A, A answers U, G answers C, C answers G. Eighteen
letters here, one event each, then it lets go.

**Then it may take hold again.** The loop replays that: a gene is read, and read again.
*Note:* **The four `read_` rules are declared, and that is the honest part.** Schaltwerk
knows no chemistry — Strangschrift's `transcribe` is the computed function, and a test
runs this game to the end and asserts the transcript matches it letter for letter. Two
tools, one seam, checking each other.
*Note:* Dashed, because the file says so in its own comment: **where the four bases come
from is not modelled.** They arrive from an unmodelled pool.

### I/4 · How much, and a gene that holds itself on
`of:` strombild `gene-express` — `machine -> protein : hill(of = protein, max = 8, k = 25, n = 4)`
*Caption:* Step back and stop counting letters. Over hours what matters is how much
protein there is, and this model has one node and two arrows: production that **reads its
own output**, and decay that does not. Start it above the line and the protein settles
high and stays there; start it below and it settles at nearly nothing. The threshold is computed from the arithmetic, so it
cannot drift out of step with the picture.

**A gene with a memory of whether it is on.** That is most of what a cell's identity is
made of, in two arrows.

### I/4a · **"On" is at least six different things**
`of:` strombild `gene-express` — `pathway gene : machine->protein, protein->void`
*Caption:* Stop on the word. This film has already used *on* three ways and they are not
the same claim. A gene can be any of these and not the others, **at the same moment**:

1. its promoter is **accessible** — the door of I/5 is open;
2. a factor is **bound** there;
3. a polymerase is **engaged**, perhaps paused and going nowhere;
4. a burst is **happening right now**;
5. **mRNA is present**, possibly from a burst that finished minutes ago;
6. **protein is present**, which lags further still.

**Nothing in this film says "on" again without saying which of the six it means.**
*Note:* And the word *gene* is no better. In this very model it names **a pathway** —
`pathway gene : machine->protein, protein->void`, production plus decay — while
`strangschrift` splits the same object into `promoter(1..18)` and `exon(19..38)`, and
common usage also means the locus, the transcript, the product and the unit of
inheritance. **Six states and seven meanings for two words**, which is why the Glossary
now carries a `gene` card whose content is almost entirely what it is not.

### I/5 · And a door that shuts regardless of the signal
`of:` strangschrift `chromatin` — `chromatin switch : closed(1..18)`
*Caption:* One line changes everything. `closed(1..18)` wraps the first eighteen bases —
exactly the promoter — out of reach. The sequence is unchanged. The factor's key still
fits. **The lock is behind a shut door.**

Watch the circuit from I/2 go dark: the signal's edge in and the self-loop both go
**blocked**, because both their motifs are inside the closed stretch. The switch cannot
be occupied, no matter what arrives.
*Note:* This is **declared** and the model refuses to derive it. Its own comment says
why, and it is the best sentence in the family: *"Which stretches are open is not in the
genome; it's run-time history. Two cells with identical DNA diverge because different
doors are open."*

---

## Act II — the correction

**Each frame here puts one measurement against one of the five frames above.**

### II/1 · Most of those edges are not real
`of:` strangschrift `regulatory-circuit` — the computed `wire` step · **SOURCED** `10.64898/2026.04.27.721015` *(preprint)*
*Caption:* Redraw I/2's circuit, then start deleting. Sixty human factors were measured
across a whole genome, and *"TFs occupy only a small fraction of their motif
occurrences."* **The motif being present is not the factor being there.** And what
explains which ones are used is not the sequence at all — *"nucleosome abundance
explained this selectivity."*

The grep is an upper bound. **Most of its edges are covered up.**
*Note:* Blue, and a preprint, and sixty human factors tested in yeast. One study.

### II/2 · The gene does not hum. It fires.
`of:` schaltwerk `transcription` · strombild `gene-express` · **SOURCED** `10.1016/j.xpro.2026.104821`
*Caption:* I/3 showed a steady walk and I/4 a smooth flow. Neither is what a gene does.
Transcription comes in **bursts** — quiet, then a volley of transcripts, then quiet
again — and a factor's job is to change **how often a burst happens, or how big it is.**

So "the factor turns the gene on" is the wrong verb. **It changes the odds and the size.**
*Note:* **Dashed as well as blue, and the reason is a refusal rather than a gap.** A
burst is stochastic, discrete and timed. Schaltwerk forbids rates and probabilities **on
purpose** — *"a rate per rule would be a guess per rule"* — and Strombild's flows are
continuous. **No file in this family is any of those three things**, so this frame is
drawn past every model here and cannot be fixed by writing more of them.

### II/3 · How long it stays, not how much there is
`of:` — nothing · **SOURCED** `10.1101/2020.11.26.400069` *(preprint, `one paper`)* · `10.1016/j.bpj.2022.03.026`
*Caption:* Watching single molecules changed the question. A factor does not settle onto
its site and sit there; it arrives, holds for **seconds**, and leaves — and tracking shows
*"multiple populations of DNA-binding events characterized by their distinctive DNA
residence times."*

Then the result that inverts the intuition: with concentration and residence time varied
independently, **residence time dominates over concentration.** Not *how much factor*.
**How long it stays.**
*Note:* **The `of:` line is empty and that is the finding.** Nothing in this family can
state a duration — Strombild has time only inside a run, and no card, record or rule
carries seconds. Nordstern's own gaps file says it: *"Tempo is still nowhere in the
schema."*
*Note:* The dominance claim is `one paper`, and a preprint since 2020. The existence of
distinct residence times is multi-group.

### II/3a · Why it lets go — **the first frame in this act that answers**
`of:` — nothing · **SOURCED** `10.1039/d6cc03731c` *(2026)* · `10.1016/j.str.2021.07.011`
*Caption:* II/3 left a question: if a factor leaves after seconds, what makes it leave?
The boring part of the answer is that nothing has to — binding is an equilibrium and
heat shakes it off. **But a good match in a test tube holds for minutes, and in a cell
it holds for seconds, so something is taking it off.**

Watching one factor closely says what. **Before it fully lets go, CREB flickers** —
*"many cycles of microscopic dissociation and reassociation"* — releasing and re-gripping
over and over while still counting as bound. **It is partly let go, most of the time.**

And those flickers are the way in: *"the hidden rebinding dynamics allows competitor
proteins to displace CREB efficiently."* **The name for this is facilitated
dissociation**, and it means the departure is usually not spontaneous. **Something takes
the site.**
*Caption, second frame:* And it is a handoff rather than a vacancy. In a different
system — CITED2 displacing HIF-1α from the coactivators CBP and p300 — the displacement
runs *"by a facilitated dissociation mechanism involving a transient ternary
intermediate."* **For a moment both are bound at once.** Nobody waits for an empty site;
the newcomer levers the incumbent off.
*Note:* **So two questions turn out to be one.** *Why does it let go* and *is something
waiting* have the same answer: it is flickering, and a competitor converts a flicker into
a departure. Blue, and `of:` is empty — **no model here has a bound state that is
partly unbound**, which is a new item for the card.

### II/3b · Is there a queue? Yes — and the tidy version did not survive
`of:` strangschrift `regulatory-circuit` — `factor signal recognizes trig`, `factor swf recognizes swbox` · **SOURCED** `10.1016/s0092-8674(03)00934-6` *(2003)* · `10.7554/elife.40854` *(2018)*
*Caption:* If departure is a handoff, the obvious picture is a rota. And somebody drew
it: **46 transcription factors tracked at one promoter**, arriving and leaving in order,
published as *"ordered, cyclical, and combinatorial recruitment of cofactors on a natural
target promoter"* and named **a transcriptional clock.** That is your rota, measured.
*Caption, second frame:* Then it was measured again, wider. **"Genome-wide Estrogen
Receptor-α activation is sustained, not cyclical"** — six replicates, ten timepoints,
across the whole genome — finding *"a sustained increase in affinity"* instead of cycles.
And the stated reason the clock held: earlier work was *"limited to individual ER target
genes and without replicates."*

**Draw the clock, then widen the camera and watch it stop ticking.**
*Note:* **Not quite a refutation and the frame must say so.** The 2003 work tracked
*cofactor* recruitment at one promoter; the 2018 work measured *receptor* binding
genome-wide. Different measurements. **What is gone is the generality, not the
observation.**
*Note:* **AND THIS IS THE THIRD TIME IN THIS FILM, WHICH IS THE REAL SUBJECT.** A
single-locus, under-replicated study produced an elegant model that proper measurement
did not support — here, in the motif-occupancy result of II/1, and in the toggle of
III/1. **Each time the published cause is the same: too few replicates, one gene at a
time, or population averages instead of single cells.** Three instances is a pattern and
the film should name it as one.

### II/4 · It is never one factor, and the gene answers back
`of:` schaltwerk `transcription` — `agent pol` · **SOURCED** `10.21203/rs.3.rs-9572312/v1` *(preprint)*
*Caption:* I/3 drew one polymerase. Before a gene fires, factors **cluster** at the
enhancer and concentrate the machinery there through many weak interactions at once.

And then the part that is hard to draw and harder to forget: **the transcription feeds
back on the cluster that caused it.** The output changes the thing that produced it.
*Note:* Blue and a preprint. The field also reads these clusters as condensates; that
reading is contested and this film draws the cluster, which is the paper's own word, and
names the other account here rather than choosing.

### II/4a · **ANALOGY** — the instrument plays the player back
*Caption:* Borrowed, flat and grey, and it settles nothing. Think of a keyboard where
holding a chord **retunes the instrument**: the same key struck later does something
different, most keys sit under a lid only a few fingers can lift, and the lid's position
records everything played so far.
*Note:* An analogy is a third register. It is not a model and not evidence, and it is
listed apart on the card. It is here because II/1 through II/5 are one idea seen five
times and a reader needs somewhere to put it.

### II/5 · Even a pioneer waits its turn
`of:` strangschrift `chromatin` — `chromatin switch : closed(1..18)` · **SOURCED** `10.64898/2026.03.19.712999` *(preprint, `one paper`)*
*Caption:* I/5's door is open or shut. Reality has a third setting. **ASCL1 is a pioneer
factor — the class defined by being able to bind closed chromatin and open it** — and it
still cannot drive a neuronal programme until the cell has left pluripotency and the
chromatin at its targets has been progressively remodelled and marked permissive.

**Same factor. Same targets. Pressed earlier: nothing.** The door is not open or shut, it
is open, shut, or *primed* — and the key that opens it is itself a factor whose effect
depends on how far open the door already is.
*Note:* Dashed where it goes past the model: `chromatin` has `closed(…)` and no third
state, and no notion that a factor could change it. **One paper, preprint.**

### II/6 · The mark that outlives the cell, and the refusal underneath it
`of:` schaltwerk `methylation` — the transfer rule, and the file's own closing comment
*Caption:* A methyl group goes onto a cytosine. Schaltwerk draws the transfer and checks
the arithmetic — nothing comes from nowhere. **But the whole reason this mark matters is
that it survives the cell dividing**: copied to the new strand, so a daughter inherits
which doors were shut.

**That is how one genome runs two programmes.** It is the answer to I/5's question of
where run-time history is kept.
*Note:* **Quoted from the model file, because the model says it better than this script
can:** *"Schaltwerk has no replication and, by its own rule, no base pairing… There is
no second strand here and no position to copy to. **The one thing methylation is for is
the one thing its natural home cannot represent**, and no amount of rule-writing fixes
it."* Dashed, and the dash was drawn by the model's author in July.

---

## Act III — what nobody has

### III/1 · The prettiest model of this kind was wrong for twenty years
**SOURCED** `10.1038/nature18320` · `10.1038/s41467-018-05037-3` · `10.1038/nmeth.4182`
*Caption:* I/4 drew a gene that holds itself on. Put two of those facing each other, each
repressing the other, and you get the textbook account of how a cell chooses what to
become — GATA1 against PU.1, blood's first fork. It is elegant, it is in every course,
and **it has been refuted.** Continuous imaging of single cells found that *"myeloid
lineage decisions happen generations before lineage marker onsets."* A separate study
reads the choice off plain microscope images **three generations before any molecular
marker appears.**

The decision happens upstream of everything the model contains.
*Caption, second frame:* And the stated reason it survived is the part to take home. The
toggle was *"developed on the basis of RNA expression data from snapshot and/or
population-averaged analyses."* **The measurement method made the wrong model and held it
for two decades** — because to read a cell's genes you usually have to kill it.
*Note:* Two of these three are the same group; the third is a different method reaching
the same conclusion, which is worth more than a second paper.

### III/2 · And nobody can say which genes are on
**SOURCED** `10.1126/sciadv.aee1766` · `10.64898/2026.11.03.763968` *(preprint)*
*Caption:* The cast is **1626 human transcription factors**. On or off alone is more
combinations than there are atoms in the observable universe, and the number actually
used is somewhere in the hundreds — **nobody can count it even in one organ.**

So: can we compute it? A benchmark fixed its analysis plan **before** seeing results,
then tested nine foundation models and the network methods against plain baselines.
Deleting one factor in silico and predicting what happens **met the predefined criterion
in none of 81 tests**, and within a species the learned representations **did not beat
principal components.**
*Caption, second frame:* What they are good at is ranking which deletions will matter.
**Not what one does.** They interpolate across what they have seen; they do not compute a
consequence.

And one place the full answer does exist: the *lac* operon. Complete, quantitative,
predictive — **in bacteria, for a handful of genes, in an organism with no chromatin.**
The answer-shape is known. The method did not transfer.

### III/3 · The card
*Caption:* Everything this film drew that no model here says, split the way the family
splits it: **rungs** are details a tool could grow; **language changes** are dimensions
no amount of work on these files would supply.

**Rungs**
- `schaltwerk transcription` has `initiate` as **one rule**, and initiation is where all
  the regulation is. The file names this hole itself.
- **No model has a bound state that is partly unbound.** II/3a's flicker — bound,
  releasing, re-gripping, still counting as bound — is a site state between bound and
  free, and Schaltwerk's sites are one or the other. **A rung, and facilitated
  dissociation is the real example that forces it.**
- **No rule hands a site from one agent to another.** II/3a's ternary intermediate has
  both bound at once; Schaltwerk's own notes say *a bond is not moved in one step*, and
  its unbuilt pattern rung is named for exactly this (*Griffwechsel*). **This film is a
  second instance asking for it.**
- Nothing holds **repression by occupancy** — a gene off because something sits on it.
- No model holds a factor's **own destruction**, so abundance has no upstream. (III/2)
- `strangschrift chromatin` wants a **third state** — open / shut / primed — and a
  mechanism for the door. (II/5)

**Language changes**
- **Duration.** II/3's `of:` line is empty. Nothing here can say *seconds*.
- **Bursting.** Stochastic, discrete and timed at once. Schaltwerk refuses rates by
  design and Strombild's flows are continuous — **this is a missing dimension, not a
  missing rung**, and it is the clearest statement yet of what a restarted Werdenfaltung
  would be for.
- **Replication**, so a mark can be copied to a daughter. (II/6, quoted from the model.)

**Analogy** — II/4a, the retuned keyboard. Listed apart, settles nothing.

**Vocabulary** — "on" means six things (I/4a) and "gene" means seven. The Glossary now
carries a `gene` card for the second; **the six states of "on" have no home yet** and may
want one.

**Not drawn, and said rather than padded:** translation, splicing, the three-dimensional
folding that brings an enhancer to a promoter, and RNA's own lifetime. Each is a film or
a hole, not a scene this one skipped.

---

## Review notes

**R1 · Act I may be too good.** Drawing our own models fairly makes Act I persuasive, and
a reader who stops after I/5 leaves with the cartoon. The huntington film solved the
equivalent problem by putting the refusal in the frame; here the mitigation is that
**every Act I frame already carries the note that undercuts it.** Worth checking at
review whether that is enough or whether Act I needs an explicit "and now watch this
fall over."

**R8 · The opening scene turned up a missing dimension nobody had written down: there is
no compartment anywhere in this family.** Schaltwerk has sites but no rooms; Strombild has
stocks but no space; Strangschrift has positions along a sequence and nothing off it. The
film could not draw a nucleus without going past all three at once, and the nuclear
envelope is not decoration — the review cited at I/0 has the compartment boundary doing
quality control. **Filed as a language change on the card, since no rung on any of the
three would produce it.** It also means every `of:` in this script describes something
happening *nowhere in particular*, which has been true since the first film and was never
visible until a scene had to draw a wall.

**R2 · II/3 has an empty `of:` and the form has not seen one before.** Rule 1 says *a
film is a view of named files*. A frame whose honest `of:` is *nothing* either breaks that
rule or is the strongest thing the register can do. **Jeremy's call**, and if it breaks
the rule the frame has to go.

**R3 · The `one paper` convention is new** and replaces a spine's `status`. Used in II/3
and II/5. If it is the right form it should go in `README.md` beside the four registers.

**R4 · Scene count is now 19 frames over 15 scenes.** Added 2026-11-29: I/4a (what "on"
conflates), II/3a (why it lets go — two frames), II/3b (the queue and its contest — two
frames). Still smaller than the PV film's 41.

**R6 · II/3a is the only frame in Act II that answers rather than contests**, and it was
added because a reader asked the question the act leaves hanging. Worth checking at
review whether Act II now has the right shape: five corrections, one mechanism, one
analogy.

**R7 · The methodological pattern is now named three times** (II/1, II/3b, III/1) and
II/3b's note calls it out. **If that is the film's real subject it should be in Act 0 or
the title**, and it is not. Jeremy's call whether the film is about transcription or
about how we came to believe the wrong things about it.

**R5 · This film has no disease film pointing at it yet.** Per the new spec, *a process
film is not finished until something links to it.* The APL film will, and the book
section will. **Until one does, this is unfinished by its own rule.**
