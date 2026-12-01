---
name: physics-illustration
description: "Draw clean physics and engineering illustrations: test setups, free-body diagrams, mechanism and joint schematics, angle/force/torque sketches. Fine black line art, serif math labels, colour-coded angle arcs, dashed construction rays, a value box and hatched ground, in the style of hand-made journal figures. Use when the user asks for an illustration, schematic, FBD, setup diagram or mechanism figure."
---

# Physics illustration

Style references: `examples/*.png`, each drawn by the `.py` of the same name (6-axis arm pushing a block uphill,
spring–mass–damper, joint gravity torque, incline FBD). Look at the closest one before drawing and start from its script.

## Style rules
- White background, no title, no frame, no grid. Panels labelled `a.` `b.` large serif top-left.
- Line art only: black outlines ~1.2 pt, thin 0.8 pt for construction. Parts are white-filled outlines, rounded ends.
- Text: serif (STIX Two Text, falls back to STIXGeneral) + STIX math. Symbols in math italic with upright
  subscripts: `$q_\mathrm{c}$`, `$\varphi_\mathrm{a}$`. Forces as vectors: `$\vec{F}_\mathrm{a}$`.
- Colour carries meaning, nothing decorative:
  - red `#D84040`: the primary variable / state being explained
  - blue `#4078B8`: secondary or derived quantities
  - green `#489050` dashed: construction rays from a pivot
  - black: geometry, forces, motion arrows
- Angles: arc with arrowheads at both ends, label just outside the arc middle, same colour as the arc.
- Motion: a long curved black arrow outside the part, with its symbol next to it.
- Ground: light gray line with short 45° hatch strokes below.
- State values go in a rounded gray box (`#E0E0E8`) top-right, one `symbol = value` per row, coloured as above.
- Labels sit right next to what they name; short leader lines over legends. Nothing overlaps.
- Every symbol on the figure (forces, torques, angles, lengths, inertia, rates) is defined in words, with its
  value or unit where known, either next to it or in a "symbols" key panel. Every part (joint, link, contact
  point, reference line, path) carries a name. Before delivering, list every symbol drawn and check each one is
  defined.
- In a free-body diagram show every force and torque on the isolated body: weight at the centre of mass,
  contact forces, joint reaction, actuator torque, friction torque. Give the balance equation in the value box.
- Several small panels showing a sequence (a→b→c) beat one busy panel.
- If a clearer standard convention exists for something, use it: clarity wins over these defaults.

## How to draw
Use `illustration_style.py` in this skill's folder (matplotlib). Coordinates in mm of the real object.

```python
import sys; sys.path.insert(0, "<this skill's folder>")
import illustration_style as T
fig, (ax,) = T.canvas(8, 6)
T.ground(ax, -200, 200, -170)
T.pivot(ax, (0, 0))
T.bar(ax, (0, 0), T.polar((0, 0), 15, 159))
T.angle(ax, (0, 0), 60, 0, 15, r"$q$")
T.arrow(ax, (50, -150), (20, -150), r"$\vec{F}_\mathrm{c}$")
T.legend(ax, (120, 150), [(r"$q = 15°$", T.RED)])
T.save(fig, "out/figure")   # .png (300 dpi), .svg (editable in Illustrator/Inkscape), .pdf
```

Helpers:
- layout: `canvas, panel, legend, save`
- geometry: `polar, along, at, ground, wall, incline, pivot, bar (ghost=True for faded poses), block, mass, tilted_box`
- lines/arrows: `ray, line, arrow, motion, torque, angle, dimension, path` (dashed trajectory arc), `tangent` (direction of motion on an arc)
- elements: `spring, damper`

`polar(center, deg_from_down, r)` measures angles from straight down.

## Process
1. Get the geometry from real dimensions (CAD, measurements, the user's numbers), not guesses.
2. Draw, save, then **look at the PNG** and fix every overlap or cramped label before showing it.
3. Deliver PNG + SVG; the SVG opens in Illustrator or Inkscape for hand finishing.
