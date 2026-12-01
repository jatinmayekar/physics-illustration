import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import illustration_style as T  # noqa: E402

DEG = 20
BW, BH = 56, 40
L2, L3, L5, TOOL = 125, 115, 30, 22
J2 = (0, 70)


def add(p, v, s=1.0):
    return p[0] + v[0] * s, p[1] + v[1] * s


def slope_axes():
    a = math.radians(DEG)
    return (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))


def elbow_up_ik(target):
    dx, dy = target[0] - J2[0], target[1] - J2[1]
    d = math.hypot(dx, dy)
    c3 = (d * d - L2 * L2 - L3 * L3) / (2 * L2 * L3)
    q3 = -math.acos(max(-1.0, min(1.0, c3)))
    q2 = math.atan2(dy, dx) - math.atan2(L3 * math.sin(q3), L2 + L3 * math.cos(q3))
    elbow = (J2[0] + L2 * math.cos(q2), J2[1] + L2 * math.sin(q2))
    return elbow, q2, q3


def roll_band(ax, p0, p1, s, half=9):
    length, u, n = T.along(p0, p1)
    c = T.at(p0, u, n, length * s)
    T.line(ax, T.at(c, u, n, -3, half), T.at(c, u, n, -3, -half), lw=T.LINE)
    T.line(ax, T.at(c, u, n, 3, half), T.at(c, u, n, 3, -half), lw=T.LINE)


def label(ax, p, text, dx=0, dy=0, **kw):
    ax.text(p[0] + dx, p[1] + dy, text, fontsize=12, ha="center", va="center", **kw)


def scene():
    u, n = slope_axes()
    x0 = 150
    T.incline(ax_a, x0, 0, 230, DEG, hatch_ground=False)
    T.ground(ax_a, -70, 400, 0)
    centre = add(add((x0, 0), u, 115), n, BH / 2)
    T.tilted_box(ax_a, centre, BW, BH, DEG, r"$m$")
    contact = add(centre, u, -BW / 2)
    wrist = add(contact, u, -(L5 + TOOL))
    flange = add(contact, u, -TOOL)
    elbow, q2, q3 = elbow_up_ik(wrist)
    return u, n, centre, contact, wrist, flange, elbow, q2, q3


def panel_a():
    T.panel(ax_a, "a", (-65, 245))
    u, n, centre, contact, wrist, flange, elbow, q2, q3 = scene()
    T.block(ax_a, -22, 0, 44, 50, fill="white", hatch=None)
    T.bar(ax_a, (0, 50), J2, width=20)
    T.line(ax_a, (0, -6), (0, 32), color=T.GREEN, lw=T.THIN)
    T.bar(ax_a, J2, elbow, width=12)
    T.bar(ax_a, elbow, wrist, width=10)
    T.bar(ax_a, wrist, flange, width=8)
    T.line(ax_a, flange, contact, lw=T.LINE * 2.2)
    roll_band(ax_a, elbow, wrist, 0.35)
    roll_band(ax_a, wrist, flange, 0.75, half=7)
    for p in (J2, elbow, wrist):
        T.pivot(ax_a, p, r=7)
    label(ax_a, (0, 25), r"$J_1$", dx=-34)
    label(ax_a, J2, r"$J_2$", dx=-30, dy=-6)
    label(ax_a, elbow, r"$J_3$", dx=20, dy=16)
    label(ax_a, T.at(elbow, *T.along(elbow, wrist)[1:], T.along(elbow, wrist)[0] * 0.35), r"$J_4$", dx=14, dy=14)
    label(ax_a, wrist, r"$J_5$", dx=-22, dy=12)
    label(ax_a, T.at(wrist, *T.along(wrist, flange)[1:], T.along(wrist, flange)[0] * 0.75), r"$J_6$", dx=-4, dy=16)
    T.torque(ax_a, J2, 30, 210, 150, r"$\tau_2$", color=T.BLUE, label_xy=(J2[0] - 4, J2[1] + 44))
    T.torque(ax_a, elbow, 24, 250, 190, r"$\tau_3$", color=T.BLUE, label_xy=(elbow[0] - 34, elbow[1] + 20))
    start = add(contact, n, 30)
    T.arrow(ax_a, add(start, u, -34), start, r"$\vec{P}$", color=T.RED,
            label_xy=add(add(start, u, -17), n, 14), ha="center")
    ax_a.text(-60, -28, r"joint torques to push with $\vec{P}$:  $\boldsymbol{\tau} = J^{\top}(q)\,\vec{P}$", fontsize=13)


def panel_b():
    T.panel(ax_b, "b", (-15, 245))
    u, n = slope_axes()
    c = (170, 105)
    T.ray(ax_b, add(add(c, u, -120), n, -BH / 2), add(add(c, u, 110), n, -BH / 2), color=T.GROUND)
    T.tilted_box(ax_b, c, BW, BH, DEG)
    ax_b.plot(*c, "o", color=T.INK, ms=4, zorder=6)
    back = add(c, u, -BW / 2)
    base = add(c, n, -BH / 2)
    T.arrow(ax_b, add(back, u, -60), back, r"$\vec{P}$", color=T.RED, label_xy=add(add(back, u, -64), n, 14), ha="center")
    T.arrow(ax_b, c, (c[0], c[1] - 95), r"$m\vec{g}$", label_xy=(c[0] + 8, c[1] - 98), va="top")
    T.arrow(ax_b, c, add(c, n, 80), r"$\vec{N}$", label_xy=add(add(c, n, 86), u, -6), ha="right")
    T.arrow(ax_b, add(base, u, 10), add(base, u, -48), r"$\vec{f}$", color=T.BLUE,
            label_xy=add(add(base, u, -52), n, -14), ha="center")
    top = add(add(c, n, BH / 2 + 14), u, 8)
    T.arrow(ax_b, top, add(top, u, 34), r"$v$", color=T.INK, label_xy=add(add(top, u, 40), n, 4))
    T.legend(ax_b, (215, 245), [(r"$P = mg\,(\sin\theta + \mu\cos\theta)$", T.RED),
                                (r"$N = mg\cos\theta$", T.INK), (r"$f = \mu N$ (sliding)", T.BLUE)], width=165)


fig, (ax_a, ax_b) = T.canvas(15, 6.2, panels=2)
ax_a.set_xlim(-70, 390)
ax_a.set_ylim(-45, 250)
ax_b.set_xlim(-20, 390)
ax_b.set_ylim(-45, 250)
panel_a()
panel_b()
print(T.save(fig, str(HERE / "arm_push_incline")))
