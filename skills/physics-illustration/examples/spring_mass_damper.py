import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import illustration_style as T  # noqa: E402

FLOOR = 0
MX, MW, MH = 150, 70, 80


def system(ax):
    T.panel(ax, "a", (-15, 145))
    T.ground(ax, -10, 300, FLOOR)
    T.wall(ax, 0, FLOOR, 100)
    T.spring(ax, (0, 58), (MX, 58), coils=6, label=r"$k$", label_side=1)
    T.damper(ax, (0, 22), (MX, 22), label=r"$c$", label_side=1)
    T.mass(ax, MX, FLOOR, MW, MH, r"$m$")
    T.arrow(ax, (MX + MW, MH / 2), (MX + MW + 45, MH / 2), r"$F(t)$", label_xy=(MX + MW + 50, MH / 2))
    T.ray(ax, (MX, -8), (MX, 112))
    T.arrow(ax, (MX, 100), (MX + 35, 100), r"$x$", color=T.RED, label_xy=(MX + 40, 100))
    T.legend(ax, (250, 145), [(r"$m\ddot{x} + c\dot{x} + kx = F$", T.INK)], width=150)


def free_body(ax):
    T.panel(ax, "b", (-15, 145))
    cx, cy = 150, 50
    T.mass(ax, cx - MW / 2, cy - MH / 2, MW, MH, r"$m$")
    T.arrow(ax, (cx - MW / 2, cy + 12), (cx - MW / 2 - 55, cy + 12), r"$kx$", color=T.RED,
            label_xy=(cx - MW / 2 - 60, cy + 12), ha="right")
    T.arrow(ax, (cx - MW / 2, cy - 12), (cx - MW / 2 - 55, cy - 12), r"$c\dot{x}$", color=T.BLUE,
            label_xy=(cx - MW / 2 - 60, cy - 12), ha="right")
    T.arrow(ax, (cx + MW / 2, cy), (cx + MW / 2 + 55, cy), r"$F(t)$", label_xy=(cx + MW / 2 + 60, cy))
    T.arrow(ax, (cx, cy - MH / 2), (cx, cy - MH / 2 - 45), r"$m\vec{g}$", label_xy=(cx + 6, cy - MH / 2 - 45))
    T.arrow(ax, (cx, cy + MH / 2), (cx, cy + MH / 2 + 45), r"$\vec{N}$", label_xy=(cx + 6, cy + MH / 2 + 45))
    ax.text(cx, -62, "free-body diagram of the mass", ha="center", fontsize=12)


fig, (a, b) = T.canvas(13, 4.6, panels=2)
for ax in (a, b):
    ax.set_xlim(-20, 410)
    ax.set_ylim(-75, 150)
system(a)
free_body(b)
print(T.save(fig, str(HERE / "spring_mass_damper")))
