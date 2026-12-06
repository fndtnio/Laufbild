# How a film gets made

**One film per disease, and this is the order.** Written 2026-11-15, after the second
film, because the first two were made differently and the differences were all
accidental. `README.md` is the spec — what a film may assert. This is the pipeline —
what gets done, in what order, and what each stage hands to the next.

Nothing here is new policy except stage 3. Stages 0–2 and 4–7 are what PV and
Huntington actually went through; writing them down is so the third film does not
invent its own order again.

| # | Stage | Output | Whose call |
| --- | --- | --- | --- |
| 0 | Select | a Nordstern slug | **Jeremy** |
| 1 | Stakes | nothing — read the record | — |
| 2 | Spine | a Rückgrat spine for the slug (sibling tool, not yet public) | ratings **Jeremy**, prose Claude |
| 3 | **Literature pass** | `films/<slug>.lit.md` | Claude drafts, verdicts **Jeremy** |
| 4 | Script | `films/<slug>.script.md` | Claude |
| 5 | Review | **stop** | **Jeremy** |
| 6 | Draw | `films/<slug>.html` | Claude |
| 7 | Card | items filed to the model repos | Claude proposes |

---

## The pipeline for a process film — added 2026-11-29

Same stages, three of them different, and the differences are all consequences of
there being no register above the subject.

| # | Stage | a **disease** film | a **process** film |
| --- | --- | --- | --- |
| 0 | Select | a Nordstern slug · **Jeremy** | a process, and the book usually names it · **Jeremy** |
| 1 | Stakes | read the record; carry its four facts | **no record.** Name the disease records this process fails into, as references. The film's stakes are borrowed and it must not claim them as its own |
| 2 | Spine | a Rückgrat spine (sibling tool, not yet public) | **no spine.** The model set is the running order: Strangschrift → Schaltwerk → Strombild, in whatever order the process needs. **List the models before scripting**, which is the stage-2 discipline surviving without the file |
| 3 | Literature pass | `films/<slug>.lit.md`, five queries | **same file, same five queries, and query 2 (contest) becomes the most important one**, because act II is built out of it |
| 4 | Script | one caption per scene, `of:` verified | same. **Plus: the act I/II/III split declared in the header** |
| 5 | Review | **stop** | **stop** |
| 6 | Draw | `films/<slug>.html` | same |
| 7 | Card | items filed to the model repos | same, **and the card is the deliverable rather than a by-product** |

**Why query 2 is promoted.** For a disease film, *has anyone published against
it* tests a spine step. For a process film it **is act II** — the measurements
that contradict the cartoon are the middle of the picture, so the pass has to find
them or there is no film. The transcription pass that already exists found seven
such findings before anyone asked for a film, which is what suggested the form
would work.

**And a process film has no `status` to hide behind.** A disease film can rest a
scene on `partial` with a hole saying *one paper*. A process film has no field for
that, so the caption carries it in words or the film is overclaiming.

---

## 0 · Select

Nordstern chooses the next film — by burden, by open case, or by who is asking. Not
the coverage matrix; the seven moves are the instrument for asking *which moves does
this disease need and which language can say them*, not the selector.

## 1 · Stakes

Read the Nordstern record and carry its four facts into the script's header unchanged:
`mechanism`, `intervention`, reach, survival gain, and what kind every blocker is. The
record is the film's stakes and a film may not contradict it. If the film's work
suggests the record is wrong, that is a finding and it goes to Nordstern as a proposal.

## 2 · Spine

Write or read `Rueckgrat/examples/<slug>.rueckgrat` **before scripting**. The spine is
the running order: its steps are the scenes, its levels are the camera positions, its
`watch:` is the script's `of:`, its `status` is the film's confidence. An `open` step
makes no claim and **the film must not resolve it**. A `hypothesis` block that the
spine holds dark stays dark in the film.

## 3 · Literature pass  ← the new stage

**Before the script, after the spine: go and look.** The spine says what we believe and
how sure we are. This stage asks the field whether that is still true. It produces one
file, `films/<slug>.lit.md`, and that file is the script's bibliography and the register's
evidence queue.

It is a **general search** — abstracts, reviews, preprints, trial registries, company
releases — and it will hit paywalls. That is fine and it is recorded; it is not a reason
to skip the stage, and it is not a reason to promote a claim because the abstract sounded
right.

### The five queries

Run all five. Each exists to put pressure on a different part of the spine.

1. **Strength.** For every step rated `partial`, and every step whose hole says *one
   paper*: has anyone replicated it, and is the group **independent**? A follow-up from
   the same lab, however good, is an extension and not a replication, and the file says
   which it is.
2. **Contest.** Has anyone published *against* it? This is the spine's `refuted_if`
   read backwards — somebody may already have run the test.
3. **Altitude.** Is there a recent **review** saying the field has moved? This is the
   one query that distinguishes *one paper* from *a paradigm*, and it is the one the
   Huntington pass most needed. A step can be one-paper at the level of its numbers and
   consensus at the level of its claim; the film has to say which.
4. **Open questions.** What does the field itself name as unknown? Review "outstanding
   questions" boxes are the cheapest source there is. These map onto `open` steps and
   onto which `hypothesis` is worth drawing.
5. **What can be done.** Trials, targets, failures. This is the one that moves the
   Nordstern record, and the one that goes stalest fastest.

### What a finding has to carry

A line in the lit file is not usable by a script unless it has all five:

- **Citation + DOI**, and what was actually read (abstract / full text / press release).
- **What it says**, in the paper's own numbers where there are numbers.
- **Which spine step and which scene** it touches, by name.
- **A verdict**: `CONFIRMS` · `ADDS` · `CHANGES` · `CONTESTS` · `UNCHANGED`.
- **Whose call it is**: a *drafting* change (Claude edits the script) or a *rating*
  change (a `status`, a Nordstern field, a blocker — Jeremy decides, Claude proposes).

### Rules for the pass

- **A press release is not a paper, and a filing is not an approval.** Both may be
  cited; both are labelled as what they are. A company's own efficacy number is the
  company's own number and the file says so.
- **Same-group follow-up is not replication.** See query 1.
- **A paywall is a recorded hole**, not a silence. Name the paper, name the DOI, say
  only what the abstract supports, and put it on the list of things to read when journal
  access exists.
- **`UNCHANGED` is a result.** A scene that survives a literature pass has been tested,
  and the file records that it was looked at and nothing moved. Without this the pass
  looks like it only ever adds.
- **Never resolve an `open` step from a search.** A search finds candidates; `open`
  means the spine makes no claim. New candidates become new `hypothesis` blocks, dark.
- **Date-stamp it.** The file carries an `as of` date, and so does any scene whose
  caption depends on a trial result. Stage 5's answer can go out of date between the
  review and the drawing.

### When to run it again

Before drawing (stage 6) if the script has been sitting, and at any revisit of a
finished film. Trial facts are the part that rots; mechanism findings accumulate.

## 4 · Script

`films/<slug>.script.md`. One caption per scene, each with `of:` naming the model and
rule it views, verified against the real file. Registers per `README.md`: dashed
`BEYOND`, blue `SOURCED` with its citation, grey `ANALOGY` on its own panel. Confidence
comes from the spine, not from the register.

## 5 · Review

**Stop.** Captions before pictures; a wrong sentence is cheaper than a wrong animation.

### The script is the source of the words — added 2026-11-30

Review used to be a one-way gate: Claude writes the script, Jeremy reads it, Claude draws.
That broke the moment Jeremy started editing a script **after** the film was drawn, because
the words then lived in two files and the HTML copy was the one on screen.

**So the words now have one home.** `films/build.py` copies them from the script into the
film:

```sh
cd Laufbild/films
python3 build.py transcription            # write the words into transcription.html
python3 build.py transcription --check    # say what would change, write nothing
```

**What the script owns:** act names, scene titles, captions, notes. Edit the `.script.md`,
run the build, reload the page.

**What the film owns:** the pictures, and the scene order — a scene is a drawing and a
drawing is code. It also owns the register fields (`beyond`, `sourced`, `cite`, `analogy`),
because *which element is dashed or blue* is a drawing decision, not a sentence.

**And the build refuses to run when the two disagree**, which is the whole point of it:

- a `### <id>` in the script with no drawing → **refused**, naming the scene
- a drawing with no `### <id>` in the script → **refused**
- same scenes in a different order → **refused**, printing both orders
- a scene the script marks `**SOURCED**` with no citation in the film → **refused**
- a scene the film draws **blue** that the script does not mark `**SOURCED**` → **refused**

That last pair is the honest part. A register is a promise about evidence, so the words and
the picture are not allowed to drift on it silently — and a dropped `**SOURCED**` line is
how a cited finding quietly becomes decoration.

**The format the parser reads** is the one the scripts already use:

```markdown
## Act I — <act name>

### I/0 · <scene title>
**SOURCED** `<doi>` — <what was published>
*Caption:* <text, blank lines are paragraph breaks>
*Caption, second frame:* <text>      → splits this scene into frames 1/2 and 2/2
*Note:* <text>                        → repeatable
```

`**loop**`, `**ANALOGY**`, `**SOURCED**` and `**BEYOND**` in a heading are markers and are
stripped from the title. `**bold**`, `*italic*` and `` `code` `` become HTML in captions and
are flattened in titles, which go in as plain text.

**Known limit, stated rather than hidden:** adding a scene still takes two steps — the
words in the script and a drawing in the film — and the build tells you which one is
missing instead of inventing the other. Reordering scenes means editing both. Neither is
automated because neither can be: there is no way to derive a picture from a caption.

## 6 · Draw

`films/<slug>.html`. Stepped scenes, never autoplay. The only motion is a frame's own
`loop`, and its caption says so.

## 7 · Card

The closing card lists everything the film drew that no model says, sorted into **rungs**
(a level these tools do not have) and **language changes** (a missing dimension). Read it
as a backlog. The items are then filed in the model's own repo, and the card's note says
which rung each needs.
