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
3. **Past the models is dashed.** A scene that draws what no file says is marked
   **BEYOND** in the script and drawn dashed in the film, and the film ends with
   the list. A film never fills a hole quietly.

## Form

Stepped scenes, not video. Each scene animates in from the last, stops, shows its
caption, waits for next. Plain HTML + SVG in the family's paper theme, one file per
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

- `films/jak2-brake.script.md` — the brake (healthy / one letter / the seam): the script.
- `films/jak2-brake.html` — the film of it: 24 scenes (17 has four frames), stepped,
  `?scene=N` opens one. Serve the Hamburg root (`./serve.sh`) so the "a view of" links
  reach the sibling players.
