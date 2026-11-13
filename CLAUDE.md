# CLAUDE.md

Laufbild: one-off teaching films of mechanisms. Read `README.md`; it is the whole
spec.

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
- **Choose the next film by coverage, not by interest.** The README's seven moves are
  the matrix; before starting one, say which moves it exercises that no existing film
  does. Borrowed from Prüfstand, where the same rule governs which paper enters the
  corpus.
- **No abstraction yet.** One file per film, a scene list, nothing shared beyond
  that until three films exist and force it. Not a language.
- Stepped scenes, never autoplay. The one allowed motion is a frame's own `loop`
  (replays in place, never advances; its caption must say so). Paper theme shared with the family.
