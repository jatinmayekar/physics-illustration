import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import illustration_style as T  # noqa: E402

DEG = 30
W, H = 60, 40


def on_slope(start, s, t):
    a = math.radians(DEG)
    return start[0] + s * math.cos(a) - t * math.sin(a), start[1] + s * math.sin(a) + t * math.cos(a)


def setup(ax):
    T.panel(ax, "a", (-15, 175))
    start, _ = T.incline(ax, 0, 0, 260, DEG)
    T.tilted_box(ax, on_slope(start, 150, H / 2), W, H, DEG, r"$m$")
    T.angle(ax, start, 70, 90, 90 + DEG, r"$\theta$", label_r=88)
    T.arrow(ax, on_slope(start, 100, H + 18), on_slope(start, 60, H + 18), r"$v$", color=T.RED,
            label_xy=on_slope(start, 55, H + 22), ha="right")


def free_body(ax):
    T.panel(ax, "b", (-15, 175))
    c = (130, 80)
    a = math.radians(DEG)
    T.tilted_box(ax, c, W, H, DEG)
    ax.plot(*c, "o", color=T.INK, ms=4, zorder=6)
    u, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    T.ray(ax, (c[0] - u[0] * 100 - n[0] * H / 2, c[1] - u[1] * 100 - n[1] * H / 2), (c[0] + u[0] * 70 - n[0] * H / 2, c[1] + u[1] * 70 - n[1] * H / 2), color=T.GROUND)
    T.arrow(ax, c, (c[0], c[1] - 130), r"$m\vec{g}$", label_xy=(c[0] + 6, c[1] - 134), va="top")
    T.arrow(ax, c, (c[0] + n[0] * 75, c[1] + n[1] * 75), r"$\vec{N}$", label_xy=(c[0] + n[0] * 80 - 4, c[1] + n[1] * 80),
            ha="right")
    base = (c[0] - n[0] * H / 2, c[1] - n[1] * H / 2)
    T.arrow(ax, base, (base[0] + u[0] * 60, base[1] + u[1] * 60), r"$\vec{f}$", color=T.BLUE,
            label_xy=(base[0] + u[0] * 64 + 4, base[1] + u[1] * 64 - 8), va="top")
    p = (c[0] - u[0] * 130 * math.sin(a), c[1] - u[1] * 130 * math.sin(a))
    q = (c[0] - n[0] * 130 * math.cos(a), c[1] - n[1] * 130 * math.cos(a))
    T.ray(ax, c, p, color=T.RED)
    T.ray(ax, c, q, color=T.RED)
    ax.text(p[0] - 6, p[1] + 2, r"$mg\sin\theta$", color=T.RED, ha="right", va="bottom", fontsize=13)
    ax.text(q[0] + 8, q[1] - 2, r"$mg\cos\theta$", color=T.RED, ha="left", va="top", fontsize=13)
    T.legend(ax, (205, 175), [(r"$N = mg\cos\theta$", T.INK), (r"$f \leq \mu N$", T.BLUE)], width=120)


fig, (a, b) = T.canvas(13, 5.2, panels=2)
for ax in (a, b):
    ax.set_xlim(-20, 330)
    ax.set_ylim(-70, 180)
setup(a)
free_body(b)
print(T.save(fig, str(HERE / "incline_fbd")))
