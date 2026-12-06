#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regenerate a film's words from its script.

    python3 build.py transcription          # write the words into the film
    python3 build.py transcription --check  # say what would change, write nothing

THE CONTRACT. The script owns the words: act names, scene titles, captions and
notes. The HTML owns the pictures and the scene order, because a scene is a
drawing and a drawing is code. This script copies the words across and **fails
if the two disagree** about which scenes exist or what order they come in — a
film whose words and pictures have drifted apart is the one thing this is for.

WHAT IT DOES NOT TOUCH. The register fields (`beyond`, `sourced`, `cite`,
`analogy`) stay in the HTML next to the drawing, because which element is dashed
or blue is a drawing decision. The build only checks that a scene the script
marks **SOURCED** has a citation in the film, and vice versa.
"""
import json, re, sys, pathlib

# ─── the script format ──────────────────────────────────────────────────────
#   ## Act I — <act title>
#   ### I/0 · <scene title>            (trailing · **loop** / **ANALOGY** etc. are markers)
#   `of:` ... | **SOURCED** <doi> ...  (read only to check the registers)
#   *Caption:* <text, may be several paragraphs>
#   *Caption, second frame:* <text>    → makes this scene's frames 1/2 and 2/2
#   *Note:* <text>                     (repeatable → note, note2)

ACT_RE   = re.compile(r'^##\s+(Act\s+\S+\s*[—–-]\s*.+?)\s*$')
SCENE_RE = re.compile(r'^###\s+(\S+)\s*(?:·\s*(.*))?$')
FIELD_RE = re.compile(r'^\*(Caption|Caption, second frame|Note)\:\*\s*(.*)$')
# Marker tokens can sit at either end of a heading, so they are removed as
# tokens: deleting to end-of-line would eat a title that follows one.
MARKER_RE = re.compile(r'\*\*(?:loop|ANALOGY|SOURCED|BEYOND)\*\*', re.I)
# END OF READER-FACING CONTENT. Everything from here down in a script is written
# for us — what the `of:` check turned up, what the next rung needs, what is still
# the author's call — and it must never reach a film. Without this the parser kept
# appending those lines to the last open field, and they shipped inside the closing
# card's caption. The three scripts spell the section three ways ("Review notes",
# "Notes for the review", "§C · Open for review"), so the test is the word rather
# than the heading. Scenes are `###` and can never match.
STOP_RE = re.compile(r'^#{1,2}\s+.*\breview\b', re.I)
EDGE_RE   = re.compile(r'^[\s·—–-]+|[\s·—–-]+$')

def md_inline(t: str) -> str:
    """Escape, then turn the inline markdown the scripts actually use into HTML."""
    t = (t.replace('&', '&amp;').replace('<', '&lt;')
          .replace('>', '&gt;').replace('"', '&quot;'))
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*([^*\n]+)\*(?![\w*])', r'<em>\1</em>', t)
    return t

def md_plain(t: str) -> str:
    """Titles go in through textContent, so their markdown is stripped, not converted."""
    t = re.sub(r'\*\*([^*]+)\*\*', r'\1', t)
    t = re.sub(r'(?<![\w*])\*([^*\n]+)\*(?![\w*])', r'\1', t)
    return re.sub(r'`([^`]+)`', r'\1', t)

def tidy(block: list) -> str:
    """Join wrapped lines into paragraphs; blank lines stay paragraph breaks."""
    paras, cur = [], []
    for line in block:
        if line.strip():
            cur.append(line.strip())
        elif cur:
            paras.append(re.sub(r'\s{2,}', ' ', ' '.join(cur))); cur = []
    if cur:
        paras.append(re.sub(r'\s{2,}', ' ', ' '.join(cur)))
    # A horizontal rule that separated the content from a review section is now a
    # dangling trailing rule, so drop rules at the end of a block.
    while paras and re.fullmatch(r'-{3,}|\*{3,}|_{3,}', paras[-1]):
        paras.pop()
    return '\n\n'.join(md_inline(p) for p in paras)

def parse(md_path: pathlib.Path):
    acts, scenes = [], []
    act_i = -1
    cur = None          # the scene being filled
    field = None        # which field the following lines belong to
    buf = []

    def flush():
        if cur is not None and field is not None:
            cur['_f'].setdefault(field, []).extend(buf)

    stopped_at = None
    for raw in md_path.read_text(encoding='utf-8').split('\n'):
        m = ACT_RE.match(raw)
        if m:
            flush(); buf = []; field = None
            acts.append(m.group(1).strip()); act_i += 1
            continue
        if STOP_RE.match(raw):
            stopped_at = raw.strip()
            break
        m = SCENE_RE.match(raw)
        if m and act_i >= 0:
            flush(); buf = []; field = None
            title = EDGE_RE.sub('', MARKER_RE.sub('', m.group(2) or ''))
            title = md_plain(re.sub(r'\s{2,}', ' ', title))
            # unwrap a title that is fully quoted; never strip one lone quote
            if len(title) > 1 and title[0] in '"“' and title[-1] in '"”':
                title = title[1:-1]
            cur = {'n': m.group(1).strip(), 'act': act_i, 'title': title,
                   '_f': {}, '_sourced': False}
            scenes.append(cur)
            continue
        if cur is None:
            continue
        if raw.lstrip().startswith('`of:`') or re.match(r'^\*\*(SOURCED|BEYOND)\*\*', raw.strip()):
            flush(); buf = []; field = None
            if '**SOURCED**' in raw:
                cur['_sourced'] = True
            continue
        m = FIELD_RE.match(raw)
        if m:
            flush(); buf = []
            field = {'Caption': 'cap', 'Caption, second frame': 'cap2',
                     'Note': 'note'}[m.group(1)]
            if field == 'note':
                i = 1
                while f'note{i}' in cur['_f']:
                    i += 1
                field = f'note{i}'
            buf = [m.group(2)]
            continue
        if field:
            buf.append(raw)
    flush()
    # Say so. A silent truncation is the same class of bug as the leak it prevents.
    if stopped_at:
        print(f'  script content ends at: {stopped_at}  (not copied into the film)')

    # fold the collected text into the shape the film wants
    out = []
    for sc in scenes:
        f = sc.pop('_f')
        notes = [tidy(f[k]) for k in sorted(k for k in f if k.startswith('note'))]
        base = {'n': sc['n'], 'act': sc['act'], 'title': sc['title']}
        if 'cap2' in f:                     # a two-frame scene
            for j, cap in enumerate((f.get('cap', []), f['cap2'])):
                d = dict(base, sub=f'{j+1}/2', cap=tidy(cap))
                if j == 1:                  # notes belong to the second frame
                    for i, nt in enumerate(notes):
                        d['note' if i == 0 else f'note{i+1}'] = nt
                out.append((f"{sc['n']} {j+1}/2", d, sc['_sourced']))
        else:
            d = dict(base, cap=tidy(f.get('cap', [])))
            for i, nt in enumerate(notes):
                d['note' if i == 0 else f'note{i+1}'] = nt
            out.append((sc['n'], d, sc['_sourced']))
    return acts, out

# ─── the film's side ────────────────────────────────────────────────────────
def film_scenes(html: str):
    """The order and register fields the HTML declares, from its words(...) calls."""
    got = []
    for m in re.finditer(r'scene\(words\(\s*"([^"]+)"(.*?)\)\s*,\s*(?:\(\)|w)\s*=>', html, re.S):
        extra = m.group(2)
        got.append({'key': m.group(1),
                    'sourced': bool(re.search(r'\bsourced\s*:', extra)),
                    'cite': bool(re.search(r'\bcite\s*:', extra))})
    return got

def js(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2)

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    slug = sys.argv[1]
    check = '--check' in sys.argv
    here = pathlib.Path(__file__).parent
    md, page = here / f'{slug}.script.md', here / f'{slug}.html'
    for f in (md, page):
        if not f.exists():
            sys.exit(f"missing {f}")

    acts, parsed = parse(md)
    html = page.read_text(encoding='utf-8')
    drawn = film_scenes(html)

    # ── the contract: same scenes, same order ──
    want = [k for k, _, _ in parsed]
    have = [d['key'] for d in drawn]
    problems = []
    if want != have:
        only_md = [k for k in want if k not in have]
        only_js = [k for k in have if k not in want]
        for k in only_md:
            problems.append(f'"### {k}" is in the script with no drawing in {slug}.html '
                            f'— a new scene needs a picture, which is code')
        for k in only_js:
            problems.append(f'scene {k} is drawn in {slug}.html but has no "### {k}" '
                            f'in the script — add it or delete the drawing')
        if not only_md and not only_js:
            problems.append(f'same scenes, different order\n  script: {" ".join(want)}\n  film  : {" ".join(have)}')
    # registers are checked per SCENE, not per frame: a two-frame scene may carry
    # its citation on whichever frame makes the claim.
    by_scene = {}
    for (k, _, src), d in zip(parsed, drawn):
        if k != d['key']:
            continue
        base = k.split(' ')[0]
        a, b, c = by_scene.get(base, (False, False, False))
        by_scene[base] = (a or src, b or d['sourced'], c or d['cite'])
    for base, (src, blue, cite) in by_scene.items():
        if src and not cite:
            problems.append(f'{base}: the script marks it **SOURCED** but no frame of it carries a cite')
        if blue and not src:
            problems.append(f'{base}: the film draws it blue but the script does not mark it **SOURCED** '
                            f'\u2014 add a "**SOURCED** <doi>" line under its heading, or drop the blue from the drawing')
    if problems:
        print(f"{slug}: NOT written — the script and the film disagree\n")
        for p in problems:
            print("  · " + p)
        sys.exit(1)

    content = {k: d for k, d, _ in parsed}
    block = (f'const ACTS = {js(acts)};\n'
             f'const CONTENT = {js(content)};')
    start, end = '// <<<GENERATED\n', '\n// GENERATED>>>'
    i, j = html.index(start), html.index(end)
    old = html[i + len(start):j]
    if old.strip() == block.strip():
        print(f"{slug}: already up to date ({len(content)} scenes)")
        return
    if check:
        print(f"{slug}: would rewrite {len(content)} scenes ({len(old)} → {len(block)} chars)")
        return
    page.write_text(html[:i + len(start)] + block + html[j:], encoding='utf-8')
    words = sum(len(re.sub(r'<[^>]+>', '', d.get('cap', '')).split()) for d in content.values())
    print(f"{slug}: wrote {len(content)} scenes, {len(acts)} acts, ~{words} caption words")

if __name__ == '__main__':
    main()
