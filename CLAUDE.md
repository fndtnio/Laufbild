# CLAUDE.md

Laufbild: **one film per subject — a disease, or a biological process.** Read
`README.md`; it is the whole spec.

**The second kind was added 2026-11-29 and it reopens part of the 2026-11-13
correction.** That correction said a film is a disease, on the grounds that *a
mechanism has no act II*. It was right about `polycythaemia-vera` and
over-general. **A process film's act II is the correction of its act I**: the
textbook cartoon drawn fairly, then the measurements that show it is wrong, then
what nobody has. Transcription, translation, mitochondria are the first three
asked for, and the driver is a book that needs somewhere to send a reader when
prose gets dense.

**A process film keeps every register and loses the spine.** No Nordstern slug,
so no stakes and no `status`: the model set is the running order, the stakes are
*when this breaks it is these records* by reference, and where act II rests on one
paper **the caption says `one paper` in words**, because no field carries it.
A process film may **not** take a Nordstern slug as its name.

**Two rules specific to the second kind.** A process film is not finished until
something links to it — a disease film or a book section; **a film nobody arrives
at did not need making**, and that is the only accountability it has in place of
a register that can contradict it. And its act II must be thick: **a process film
cannot have an act II without producing blue items**, so a thin `SOURCED` list is
evidence the film did not look rather than evidence the field is settled.

**Laufbild is the high-level wrapper around the other tools, and that was restated on
2026-11-13 after noticing the first film had already become one.** Schaltwerk says what
one molecule does to another, Strombild how much of something there is over time,
Strangschrift what a molecule is. None of them is a disease. A film assembles whichever
of them the disease needs and points them at one illness — the existing film pulls three
— and where the tools leave a seam, the seam is a scene.

**Laufbild is the family's test bench, and that is a change of direction worth stating
plainly.** A film used to be downstream: the models said what was true and the film drew
it. It is now the other way round. **Trying to teach a mechanism to a person is the
hardest test the models get**, and what it turns up — a gap, a contradiction, a thing the
language cannot express — is the output, not a side effect. Schaltwerk gets built and
updated from what films find. Two precedents, both from the one film that exists:
writing the brake script found that **no Schaltwerk file re-brakes a kinase**, and
drawing it found that `jh2{braked, open}` is a flag where the mechanism is a geometry —
the first is a missing rule, the second is a missing dimension, and neither would have
come from writing more `.schalt` files.

Rules that hold here:

- **There is an order, and it is in `PROCESS.md`.** Select (Nordstern) → stakes → spine
  → **literature pass** → script → review → draw → card. Written 2026-11-15 after the
  second film, because the first two were made differently and the differences were all
  accidental.
- **Go and look before scripting, and write down what you found.** Stage 3 is a general
  literature search producing `films/<slug>.lit.md`: five queries (strength ·
  contest · altitude · open questions · what can be done), and every finding carries a
  DOI, what was actually read, the spine step and scene it touches, a verdict
  (`CONFIRMS`/`ADDS`/`CHANGES`/`CONTESTS`/`UNCHANGED`), and whether it is a drafting
  change or a **rating** change. `UNCHANGED` is a result — it records that a scene was
  tested. A press release is not a paper, a filing is not an approval, and a follow-up
  from the same lab is not a replication. Paywalls are recorded holes, not silences.
  The Huntington pass found the spine's "one paper" hole closed by an independent group
  on one step and its sharpest sentence contested on another — neither would have come
  from writing more script.
- **The film does not name the models to the reader — 2026-11-30.** The `of:` line stays
  in the script and is still verified against the real file; the **captions and canvas
  labels** do not say *strangschrift*, *schaltwerk* or *strombild*, because a reader who
  came to learn a process has no idea what those are and a sentence containing one teaches
  nothing. Say *the picture*, or *the working model behind this scene*, and where the
  claim is really about the tools, move it off the canvas. **The closing card is the
  exception and keeps the names in full**, because the card is the backlog and its reader
  is us. This does not touch the registers: dashed, blue and grey stay exactly as they
  are, and the tag strip now explains them in a reader’s words rather than the
  family’s.
- **The script is the source of the words, and `films/build.py` copies them into the film
  — 2026-11-30.** `python3 build.py <slug>` after editing a `.script.md`; `--check` to see
  what would change. The script owns act names, titles, captions and notes; the film owns
  the pictures, the scene order and the register fields. **The build refuses to write when
  the two disagree** — a scene in the script with no drawing, a drawing with no scene, a
  different order, or a `**SOURCED**` marker and a citation that do not match. Do not hand-edit
  the `<<<GENERATED` block in a film; edit the script and re-run. Written because Jeremy
  started editing a script after the film was drawn, which put the words in two files with
  the stale copy on screen. **Only `transcription` is wired up**; `polycythaemia-vera` and
  `huntington` are still hand-written and the build will not touch them.
- **Script first.** Write `films/<name>.script.md` (one caption per scene, each with
  `of:` naming the Hamburg model and rule it views) and stop for review before any
  drawing. The author is the first test subject; a sentence the reader cannot follow is a bug.
- **Never draw past the models without marking it, and mark it with the right one of
  two.** Anything no file says is listed in the film's last scene. `BEYOND` — dashed —
  means *nobody has this*. `SOURCED` — solid blue — means *somebody has this, with a
  paper, and no model here does*. Never fill a hole with a plausible drawing.
- **`SOURCED` carries a citation or it is not `SOURCED`.** A DOI and what the paper
  says. `scene()` throws without it. If the paper cannot be found, the claim stays
  dashed and says it is a candidate — do not promote it because it feels well known.
  And one citation is not a consensus: where the field holds several accounts, draw one
  and name the others in the caption.
- **An analogy is a third register, not a dashed drawing.** A borrowed object (the
  brake film's switch) is `ANALOGY` in the script, flat and grey on its own panel in
  the film, and listed apart on the closing card. It never settles what the models
  leave open: it stays silent there, or draws both answers. Read the README section.
- **Verify every `of:` against the real file** (rule names, site names, mix). A
  mismatch is a finding, and findings are what this project is for. They go in the
  script's review notes; the fix is carried out in the model's own repo and the note
  says which rung it needs.
- **The closing card is Schaltwerk's input queue**, and it already sorts itself. A
  film's last scene lists everything it drew that no model says, and the brake film's
  caption splits that list in two: items that "live at a level these tools do not have"
  are **rungs**, and items that are "missing **dimensions**" — oxygen in a stocks model,
  sidedness in a rules model — are **language changes**, which no amount of work on
  those files would supply. Read the card as a backlog, not as a disclaimer.
- **The inversion does not relax the registers — it is why they matter more.** A film
  may discover that a model should say something; it still draws it **dashed** until the
  model says it. Nothing is promoted to solid because it would explain better. The
  direction of work changed; what a film is allowed to assert did not.
- **A film is named for its disease and keyed to the Nordstern slug.** `films/<slug>.html`
  where `<slug>` is the register's. Nordstern holds the verdict, Fallakte the workspace,
  Laufbild the explanation, and the only thing joining them is the name — no imports, no
  shared code. The first film was renamed `jak2-brake` → `polycythaemia-vera` for this.
- **A Rückgrat spine is the film's outline; the Nordstern record is its stakes.**
  (Corrected 2026-11-13, hours after the wrong version was written.) The spine's steps
  are the scenes, its levels (`sequence` · `molecule` · `cell` · `population` · `body`)
  are the camera positions, and its `watch:` is this project's `of:`. Write or read the
  spine before scripting. An `open` step makes no claim and **the film must not resolve
  it**. Do not invent a structure per film, and do not let a film contradict either
  register.
- **Nordstern chooses the next film, not the coverage matrix.** The README's seven moves
  stopped being the selector on 2026-11-13; they are now the instrument for asking which
  moves a chosen disease needs and which languages can say them. Selection by burden, by
  open case, or by who is asking.
- **An undrawn act is a hole, and holes go on the closing card.** A disease is bigger
  than a mechanism; a film may say *this act is not drawn yet* in the same voice it says
  *no model says this*. Do not pad an act to avoid admitting it.
- **The film's confidence comes from the spine, not from the register.** `SOURCED` means
  *published, and in no model here*, and says nothing about weight — a frame resting on
  one recent paper and a frame resting on forty years both get the same badge. The
  spine's `status` carries that (`partial` with a `hole` naming *one paper*), so where
  the two disagree the spine wins and the frame says so. Found by `huntington`, whose
  three central scenes are one 2025 paper.
- **A film that produces no blue items has not been built honestly.** The `SOURCED` list
  on the closing card is how a film turns into a model, and it is the guard against the
  wrapper inverting the test bench — making the film right instead of the model right.
- **No abstraction yet.** One file per film, a scene list, nothing shared beyond
  that until three films exist and force it. Not a language.
- Stepped scenes, never autoplay. The one allowed motion is a frame's own `loop`
  (replays in place, never advances; its caption must say so). Paper theme shared with the family.
