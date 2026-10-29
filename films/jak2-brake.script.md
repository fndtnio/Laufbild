# The brake — a Laufbild script

**What this is.** The script of a film: captions before pictures. Read it as a story.
If a sentence is wrong, the sentence gets fixed, not a drawing. Each scene names the
model it is a view of (`of:`). Where a picture goes past what any Hamburg model says,
the scene is marked **BEYOND** and will be drawn dashed. BEYOND means *no model in
Hamburg says this*; it does not mean *nobody knows*. Some dashed things are well
studied and simply live at a level these tools do not have (shape, motion). The BEYOND
list at the end is the set of holes this film admits to, and each says which kind.

**Cast.** A patch of membrane of a red-cell precursor, seen from the side: outside
above, cytosol below. Two erythropoietin receptors (EpoR) standing through it. Under
each, a JAK2 hung on the receptor's tail, drawn as three beads in a row: the anchor
(FERM, grips the receptor), JH2 (the brake: shaped like a kinase, cannot act as one),
JH1 (the kinase). Loose in the picture: EPO, ATP, STAT5. From scene 10 on, the camera
pulls back: cell, marrow, blood.

**Form.** Stepped scenes. Each scene animates in from the last, then stops with its
caption and a next button. Nothing moves on its own.

---

## Act I — healthy

### 1. The parts
`of:` schaltwerk jak2-brake · the agent lines
Two receptors in the membrane, two kinases loose below, ATP and EPO scattered. Every
part is drawn once and labelled; the brake bead on each kinase is shaded "braked".
*Caption:* Four kinds of part. Nothing is touching anything yet.
*Reading note:* How to read this film. Every scene is a picture of a model: a short
text of rules that a program can run, saying which molecules meet and what changes
when they do. Under each caption, "the model behind this scene" links to it. When a
caption says the model does not say something, it means exactly that: the rules do not
contain it. Anything drawn that is not in a model is dashed.

### 2. Dock
`of:` schaltwerk jak2-brake · `dock`
Each kinase rises to a receptor tail and its anchor bead clicks on.
*Caption:* A kinase hangs on each receptor's tail, inside the cell. It will stay
there.
### 3. Pair
`of:` schaltwerk jak2-brake · `pair`
The two receptors slide together and stand side by side.
*Caption:* The two receptors sit together before any hormone arrives. (The model says
this; so does the structure work: EpoR is pre-paired.)
### 4. The brake — three frames
`of:` schaltwerk jak2-brake · the site `jh2{braked, open}`
*Frame 1.* Camera into one kinase. JH1 gets a small open jaw drawn on its outer side,
labelled. No dashed line yet.
*Caption 1:* A kinase is an enzyme: its job is to move a phosphate onto another
protein. To do it, its working part, JH1, has to close like a jaw around two things at
once: the ATP that carries the phosphate, and the protein that will receive it. Jaw
open, nothing happens. The whole question of on and off is whether this part is free
to close. (The jaw is a picture, not a structure.)

*Frame 2.* **BEYOND** for the contact. The dashed line between JH2 and JH1 appears.
*Caption 2:* JAK2 carries its own brake. JH2 is a second part of the same chain,
shaped like a kinase but unable to work as one. It sits on JH1 across the hinge of the
jaw and holds it where it is. It is a brake, not a lock: nothing is bolted. It holds
by sticking, the way two shapes that fit stay together, and a kinase left alone is
held this way nearly all the time. Nothing outside the kinase is doing this. Braked is
its resting state.

*Frame 3.* Nothing moves.
*Caption 3:* In the models behind this film the brake is one fact with two values: on
or off. On, the jaw cannot close. Off, it can. That is all the models track. Where JH2
touches JH1 is known from solved structures; how that hold is tipped from on to off is
still argued about. Neither is in the models, which track states, not shapes, so the
contact is drawn dashed. Dashed means not modelled here. It does not mean unknown.

### 5. Nothing happens
`of:` schaltwerk jak2-brake · the enabled list at this state
Camera back out. The complex is assembled: paired receptors, two braked kinases, ATP
nearby. The enabled-firings list is shown empty of anything useful.
*Caption:* Everything is in place and nothing fires. A braked kinase is intact and
waiting. This is the resting state of a healthy cell, and it is held by nothing but
the kinase's own brake.
### 6. EPO
`of:` schaltwerk jak2-brake · `bridge` — **BEYOND** for the motion
An EPO molecule drifts down and bridges the two receptors' outer ends. Below the
membrane the two tails swing, bringing the two kinases toward each other. The swing is
dashed.
*Caption:* The hormone binds across both receptors. The model records only "EPO is
bound". That the tails turn and bring the kinases into reach is from structure
studies, not from any model here.
### 7. Release
`of:` schaltwerk jak2-brake · `release` — **BEYOND** for the physics
On each kinase the JH2 bead lifts off JH1. The shading changes from "braked" to "open".
*Caption:* With the hormone on its receptor, the brake lets go. In the model this is a
single rule, called release: a braked kinase whose receptor has the hormone bound
becomes open. The model states it; it does not explain it. The explanation from
structure work is that the hormone turns the paired receptors so the two kinases meet,
and the two brake domains take hold of each other across the gap, which pulls each one
off its kinase. That story is drawn dashed.
### 8. Reach across
`of:` schaltwerk jak2-brake · `transphos`, fired twice
The open JH1 of the left kinase reaches the right kinase; a phosphate leaves an ATP and
lands on the right kinase's Y1007. Then the right kinase does the same to the left.
*Caption:* Each open kinase reaches the other and moves one phosphate from an ATP onto
it, at a spot called Y1007. It cannot reach that spot on itself; it can reach it on
the far kinase only because the hormone brought them together. The ATP that gave up
its phosphate is shown emptied: in these models nothing is made from nothing, and the
picture keeps the books. Both kinases now carry a phosphate at Y1007.
### 9. Brake off, lock on
`of:` schaltwerk jak2-brake and jak2-stat5 · what `transphos` and `tail` each ask for
Camera into one kinase again. Two marks are shown on it: the brake bead lifted
(open), and the phosphate on Y1007.
*Caption:* Two different things have happened to this kinase. The brake came off in
scene 7, because the hormone arrived; that is what let it reach across. And in scene 8
the other kinase put a phosphate at its Y1007. Call that the lock: once it is on,
every later rule asks for the phosphate and none of them asks about the brake. Keep
these two apart; act III is about a kinase that has the lock without the brake off.
### 10. Downstream
`of:` schaltwerk jak2-stat5 · `tail`, `recruit`, `activate`, `leave`, `dimerise`
Fast sequence: a phosphate goes onto the receptor tail; a STAT5 docks there; it gets a
phosphate; it leaves; two of them pair up.
*Caption:* The locked kinase writes on the receptor's tail. A messenger protein docks
on the mark, gets its own mark, lets go, and pairs with another. That pair is the
signal that leaves the membrane.
### 11. The cell
`of:` strangschrift stat5-target · the factor finding its promoter
Camera back to a whole cell. The STAT5 pair travels to the nucleus and settles on a
stretch of DNA.
*Caption:* The pair finds its site on the DNA and turns on the genes that keep this
cell alive. A precursor that gets this signal survives and goes on to become a red
cell. One that does not, dies.
### 12. The loop
`of:` strombild erythropoiesis
Camera back to the marrow and the blood. A dial for oxygen, a dial for EPO from the
kidney, a count of red cells. Oxygen low: EPO rises, cells survive, count rises,
oxygen recovers, EPO falls.
*Caption:* The kidney makes EPO when oxygen is low and stops when it is not. More EPO,
more survivors, more red cells, more oxygen, less EPO. The loop closes on itself. This
is the normal output, and the brake is the first thing in it.
### 13. Off — two frames
`of:` schaltwerk jak2-off · `tail429`, `recruit_shp`, `off`
*Frame 1.* The kinase writes a second mark on the receptor's tail, at Y429. A
phosphatase, SHP-1, docks on that mark, reaches the kinase, and takes the phosphate
off Y1007. The phosphate goes to water.
*Caption 1:* This is the off, as the model has it. The kinase marks a second address
on the tail; a phosphatase docks there and strips the lock. The phosphate is not lost,
it goes to water. After this the kinase has no lock.

*Frame 2.* **BEYOND** for the brake returning and the hormone leaving. Nothing moves.
The brake bead is drawn settling back onto JH1, dashed. EPO is still on the receptor,
and a dashed arrow draws it leaving.
*Caption 2:* What you would expect next is not in the model. The hormone does not
leave: no rule removes it. The brake does not come back on: no rule re-brakes a
kinase. Both are drawn dashed, as what the film expected and could not find. So the
kinase is unlocked but still open, and the next reach-across is allowed at once.
---

## Act II — one letter

### 14. 617
`of:` schaltwerk jak2-v617f · the site `res617{V, F}` — **BEYOND** for the drawing of the residue
Same cast. Camera into the JH2 bead of one kinase; a single residue is marked 617, and
its label changes from V to F. The residue sits on the face where JH2 meets JH1.
*Caption:* One residue in the brake changes from valine to phenylalanine. The
phenylalanine is bigger. It sits where the brake touches the kinase. That is the whole
difference between this act and the last.
### 15. No hormone
`of:` schaltwerk jak2-v617f · the mix line
Camera out. Receptors paired, kinases docked, ATP present, and nowhere in the picture
an EPO.
*Caption:* The starting set of molecules is the healthy one with the hormone removed
and the letter changed. Every rule is the same as in act I. Put the two models side by
side and that one line is the only difference.
### 16. The brake lets go on its own
`of:` schaltwerk jak2-v617f · `V617F`
On each kinase the JH2 bead lifts off JH1 with nothing else present. The enabled list
shows the rule was available from step zero.
*Caption:* The rule for the mutation needs one molecule and nothing else. The brake
releases without the hormone, without the receptor, without anything having happened.
That is what "stuck on" means here: the trigger has been bypassed by something that
needs less.
### 17. Same as before
`of:` schaltwerk jak2-v617f, jak2-stat5 · `transphos`, then everything from scene 8 to 11
Scenes 8 to 11 replay greyed and fast, identical frames.
*Caption:* From here the film is act I again, frame for frame. Phosphate across, lock
on, tail, messenger, nucleus, survive. Nothing new is happening; the only difference
is that nothing asked for it.
### 18. Off does not help
`of:` schaltwerk jak2-off · `off`, then `transphos` again
The phosphatase strips the mark. Both brakes are still open, so the next reach-across
is enabled at once and the mark is back.
*Caption:* The off from scene 13 still works: the lock comes off. It is outvoted,
because the brake stayed open and the kinases mark each other again with nothing
present. An off that only strips the lock cannot stop a brake that no longer holds.
### 19. The loop, ignored
`of:` strombild erythropoiesis-pv
The dials again. The red-cell count climbs; the kidney sees plenty of oxygen and turns
EPO down to nearly nothing; the count keeps climbing.
*Caption:* The feedback loop is intact and does its job: EPO goes to almost zero. The
marrow ignores it. High red cell mass with low EPO is the signature of this disease,
and this is why: the loop pulls the lever and the lever is not connected.
### 20. Not fast, just not dying
`of:` strombild erythropoiesis-pv · the one edge that differs from erythropoiesis — **BEYOND** for the
cells shown dying
Side by side: the healthy marrow, where many precursors die without signal; the
mutant marrow, where they do not.
*Caption:* The cells are not dividing faster. Precursors that would have died for lack
of hormone now survive, because the survival signal is on all the time. Too many red
cells is mostly too few deaths.
---

## Act III — the seam

### 21. One of each
`of:` schaltwerk jak2-v617f · a mix of one V and one F, no EPO
Same picture as scene 15, but the left kinase is labelled V and the right one F.
*Caption:* Most clones start this way: one copy mutant, one copy normal, under the
same receptor pair. The F kinase lets go of its own brake. The V kinase does not.
### 22. The favour
`of:` schaltwerk jak2-v617f · `transphos`, fired once
The open F kinase reaches across and puts a phosphate on the V kinase's Y1007. The V
kinase's brake bead stays down.
*Caption:* The reach-across rule lets an open kinase mark a braked one; the kinase
being marked is never asked about its brake. So the V kinase now has the lock on and
the brake on at once.
### 23. Two definitions of active
`of:` schaltwerk jak2-v617f and jak2-stat5 · what `transphos` asks versus what `tail` asks
Camera into the V kinase. Its two marks are shown with a question mark between them.
Two captions are offered, one per rulebook.
*Caption:* In the model of this act, this kinase cannot return the favour: the reach-
across rule requires the kinase doing the reaching to have its brake off, and this
one's brake is on. In the model of the downstream steps (scene 10), this same kinase
marks the receptor's tail and the messenger: those rules ask only for the lock. The
two models have not decided what a locked, braked kinase can do. The film draws the
question, not an answer.

### 24. What the film drew that no model says
A card. The BEYOND list, each item linked to its scene.
*Caption:* Dashed in this film, each linked to its scene. Everything else drawn here
is a picture of a model you can open.
---

## Notes for the review

- The whole of act II is act I with one letter and no hormone. If the film does not
  make that feel like the same film twice, it has failed.
- Scene 9 exists only so that scene 23 lands. If it confuses on first read, it may be
  better as a single frame inside 8.
- Scene 14 draws a residue on a face. There are two stories in the literature for what
  the phenylalanine does: it loosens JH2's hold on JH1, or it strengthens the contact
  between the two JH2 beads across the pair so the kinases are held together without
  the hormone. The film draws neither as fact. Open question: which, if either, to
  source; both are holes in the spine.
- Writing scene 13 found a gap in the rulebook, not just in the film: no file has a
  rule that re-brakes a kinase or unbinds EPO, so in the healthy model the off is also
  outvoted once EPO is on. The healthy and mutant files differ at the on, not at the
  off. If that is wrong, the files need an `unbind` and a `rebrake` rule, which is a
  Schaltwerk rung with sourcing behind it, not a film decision.
- Scenes 12, 19 and 20 are the only ones that leave the membrane. If three films end
  up sharing a skeleton, it is probably that walk out through the levels.
