# Reviewing a film

**The job is to read a film and say where you fell off.** That is the whole
contribution, and it is the one the author cannot do for himself.

A Laufbild film is a teaching film of a biological mechanism — how one thing in a cell
actually works, drawn one step at a time. It is finished when someone who has never
studied the subject can say the mechanism back in their own words. There is no way to
test that from the inside: by the time you have drawn a thing forty times you can no
longer tell which sentence carried the reader and which one lost them. **A second
reader is the only instrument that measures this**, and everything below exists to get
what you noticed into the repository with as little ceremony as possible.

You do not need git, an editor, or any biology. You need an opinion about whether a
sentence made sense.

## How to file a note

**From inside the film** — every scene has a small **something wrong here?** link under
the next button. It opens a form with the film, the scene and a link back to that exact
scene already filled in. This is the easy path, and it exists because the moment you
notice something is while you are reading, not later.

**From GitHub** — [open a new
issue](https://github.com/fndtnio/Laufbild/issues/new/choose) and pick **A note on a
film**. Same form; you type the scene number yourself.

You will need a free GitHub account, once. If that is genuinely in the way, send the
note however you normally reach the author and he will file it — the account is a
convenience, not a gate.

## What makes a note useful

**"I lost it in scene 9" is a complete report.** File it even with nothing after it.
Where a reader stops following is the single most valuable fact this project collects,
and it is the one that never gets reported, because it feels like not having done the
work. It is the work.

If you can add to it, these are the things worth adding:

- **What you expected the next sentence to say.** A reader who is lost is usually lost
  because the film answered a question they were not yet asking. Knowing which question
  you *were* asking fixes the scene.
- **The word that did it.** Often one term is carrying a meaning the film never gave it.
- **Where the picture and the words came apart.** The caption says one thing, the drawing
  shows another — this is a real and common bug, and only a reader catches it.

If you are correcting a fact, **say how settled it is**: a paper, a textbook, or "this is
what I was taught and I would have to look it up." All three are worth having. They are
just handled differently, and the film should not end up sounding more certain than its
source.

## Report, don't rewrite

Please send notes rather than rewritten captions. This is not about ownership of the
prose — it is that **a film draws in three registers, and a rewrite will quietly break
them**, because the register-correct sentence is almost always the clumsier one.

- **Solid** — a model in this project says this. Not "it is true"; *a file states it and
  a program can run it.*
- **Dashed** — this is real, and no model here says it. A film is allowed to draw past
  its models, but never silently: it draws dashed, and the last scene lists every
  instance. **Dashed does not mean unknown.** Much of it is thoroughly studied and simply
  lives at a level these tools do not reach — shape, motion, which side of a membrane
  something is on.
- **Analogy** — a borrowed object, like a switch or a lever, used to give a mechanism a
  shape before the real parts arrive. Drawn flat and grey on its own panel, listed apart
  from the holes, and never a claim about molecules at all. An analogy is not allowed to
  settle a question the models leave open: where they are silent, it stays silent too.

The failure mode this guards against: "the brake lets go" reads better than "no model
here says how the brake lets go," so a well-meant edit upgrades a hole into a fact. The
hole was the honest part. **Never fill a hole with a plausible drawing** is the project's
oldest rule, and it is easiest to break while trying to help.

So: tell the author the sentence is clumsy, or wrong, or lost you. He decides what
register the fix belongs in.

## What happens to your note

Notes get read and sorted into two kinds, which is what the labels mean:

- **`script`** — the film is wrong about something, or unclear. The sentence gets fixed,
  and the film is redrawn if the drawing was the problem.
- **`finding`** — *the film is right and the model is wrong*, or the model has no way to
  say the thing at all. These are the valuable ones. The films are this project's test
  bench for a family of small modelling languages, and a note that exposes a gap in one
  of them gets carried into that language's own repository as work. The note is credited
  in the film's review notes and the fix happens upstream.

A note that turns out to be a `finding` has done more than correct a film. If you are
wondering whether something is too small to file: it isn't.
