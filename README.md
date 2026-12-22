# DigitalSculptingPE — The "Pro Enough" Guide to Organic Modeling & Digital Sculpting

A friendly, practical guide to digital sculpting, from a plain sphere to a painted, rendered, print-ready creature bust. Nomad Sculpt is the main tool, Blender's Sculpt Mode is the free path, and the ideas transfer to ZBrush and others.

## Files in This Repository

- **[`pro-enough-digital-sculpting-guide.md`](pro-enough-digital-sculpting-guide.md)** — Full Markdown source.
- **[`pro-enough-digital-sculpting-guide.html`](pro-enough-digital-sculpting-guide.html)** — Standalone, offline, print-ready HTML.
- **[`pro-enough-digital-sculpting-guide.pdf`](pro-enough-digital-sculpting-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — SVG figures and the scripts that generate them.
- **[`code/`](code/)** — The sample bust, a print-readiness checker for Blender with its tests, and the resolution measurements.

## What's Inside

1. **Part 1: Digital Clay Basics** — What digital clay is, choosing an app, hardware and hand care, finding your way around Nomad and Blender.
2. **Part 2: The Everyday Toolbelt** — Primitives, brushes, masks, symmetry, resolution strategy, cutting and combining, layers.
3. **Part 3: Seeing Form, Color and Light** — Form order, silhouette, planes, proportions, faces, bodies, creatures, hair, cloth, painting and lighting.
4. **Part 4: Running Project, "The Mosk"** — One original creature, sphere to print check, with a checkpoint at every stage.
5. **Part 5: Into the Real World** — Retopology, baking, 3D printing, exporting, practice, ethics and the lumpy-sculpt playbook.
6. **Appendices** — Cheat sheet, glossary, where to learn more, answers.

## The Code

```bash
# Make the sample STL files (written to code/out/)
uv run --no-project --with numpy --with scipy --with scikit-image python code/make_sample_bust.py

# Check any STL, OBJ, PLY or GLB before printing (needs Blender; never changes your file)
blender --background --factory-startup --python code/check_print_ready.py -- model.stl --height 100 --min-wall 1.0
```

The checker's thickness figure is an estimate from sample rays. The sample bust has not been physically printed.

## Build

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-digital-sculpting-guide.md
```

Regenerate the figures with `uv run --no-project --with numpy --with matplotlib --with scipy --with scikit-image python figures/make_figures.py`.

## Read It Online

The latest edition of every guide in the series is at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-digital-sculpting-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC" and share adaptations under the same license.
