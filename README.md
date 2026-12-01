# physics-illustration

A Claude Code skill that draws clean physics and engineering illustrations: free-body diagrams, joint and
mechanism schematics, test setups. The style follows hand-made journal figures: fine black line art, serif
math labels, colour-coded angle arcs, dashed construction rays, a value box and hatched ground.

| | |
|---|---|
| ![arm](skills/physics-illustration/examples/arm_push_incline.png) | ![spring](skills/physics-illustration/examples/spring_mass_damper.png) |
| 6-axis arm pushing a block uphill: joint torques $\tau = J^\top P$ and the block's free-body diagram | Spring–mass–damper and its free-body diagram |
| ![torque](skills/physics-illustration/examples/joint_gravity_torque.png) | ![incline](skills/physics-illustration/examples/incline_fbd.png) |
| Gravity torque on a joint, $\tau = mgl\sin q$ | Block on an incline and its free-body diagram |

## Install (Claude Code)
```
/plugin marketplace add jatinmayekar/physics-illustration
/plugin install physics-illustration@physics-illustration
```
Then ask: *"draw a free-body diagram of …"* or *"illustrate this test setup"*.

Needs Python 3 with matplotlib. Output: PNG (300 dpi), SVG (editable in Illustrator/Inkscape), PDF.

## Examples
Each figure above is drawn by the script of the same name in `skills/physics-illustration/examples/`.

## License
MIT
