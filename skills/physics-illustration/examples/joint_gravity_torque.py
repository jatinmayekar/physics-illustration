import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import illustration_style as T  # noqa: E402

O = (0, 0)
L, Q = 150, 40


fig, (ax,) = T.canvas(7, 6)
ax.set_xlim(-130, 230)
ax.set_ylim(-225, 110)

T.bar(ax, (0, 12), (0, 90), width=26)
T.pivot(ax, O)
T.ray(ax, O, T.polar(O, 0, L + 25))
tip = T.polar(O, Q, L)
T.bar(ax, O, tip, width=9)
ax.plot(*tip, "o", ms=16, mfc="white", mec=T.INK, mew=T.LINE, zorder=5)
ax.text(tip[0] + 14, tip[1] + 10, r"$m$", ha="left")

T.angle(ax, O, 60, 0, Q, r"$q$", label_r=80)
T.arrow(ax, tip, (tip[0], tip[1] - 70), r"$m\vec{g}$", label_xy=(tip[0] + 10, tip[1] - 45))
T.ray(ax, (tip[0], tip[1] + 8), (tip[0], O[1] - 8), color=T.GROUND)
T.dimension(ax, (0, -150 * math.cos(math.radians(Q)) - 95), (tip[0], -150 * math.cos(math.radians(Q)) - 95),
            r"$l\,\sin q$", offset=0)
T.ray(ax, (0, 0), (0, -215), color=T.GROUND)
T.torque(ax, O, 42, 120, 62, r"$\tau_\mathrm{g}$", color=T.BLUE, label_xy=(62, 22))
mid = T.polar(O, Q, L / 2)
ax.text(mid[0] + 12, mid[1] + 6, r"$l$")

T.legend(ax, (95, 105), [(r"$\tau_\mathrm{g} = m g\, l \sin q$", T.BLUE), (r"$q$: angle from down", T.RED)],
         width=130)
print(T.save(fig, str(HERE / "joint_gravity_torque")))
