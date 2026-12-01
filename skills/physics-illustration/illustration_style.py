import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle, Circle  # noqa: E402

INK = "#111111"
RED = "#D84040"
BLUE = "#4078B8"
GREEN = "#489050"
BOX = "#E0E0E8"
GROUND = "#C8C8C8"
FILL = "#F2F2F2"

LINE = 1.2
THIN = 0.8
FONT = 15


def serif_font():
    installed = {f.name for f in font_manager.fontManager.ttflist}
    return "STIX Two Text" if "STIX Two Text" in installed else "STIXGeneral"


def setup():
    plt.rcParams.update({
        "font.family": serif_font(),
        "mathtext.fontset": "stix",
        "font.size": FONT,
        "svg.fonttype": "none",
        "pdf.fonttype": 42,
    })


def canvas(width_in=8, height_in=6, panels=1):
    setup()
    fig, axs = plt.subplots(1, panels, figsize=(width_in, height_in))
    axs = [axs] if panels == 1 else list(axs)
    for ax in axs:
        ax.set_aspect("equal")
        ax.axis("off")
    return fig, axs


def polar(center, deg_from_down, r):
    a = math.radians(deg_from_down)
    return center[0] + r * math.sin(a), center[1] - r * math.cos(a)


def panel(ax, letter, xy):
    ax.text(*xy, f"{letter}.", fontsize=FONT * 1.9, ha="left", va="top", color=INK)


def ground(ax, x0, x1, y, step=8, depth=8):
    ax.plot([x0, x1], [y, y], color=GROUND, lw=LINE, solid_capstyle="butt")
    x = x0 + depth
    while x <= x1:
        ax.plot([x, x - depth], [y, y - depth], color=GROUND, lw=THIN)
        x += step


def pivot(ax, xy, r=6):
    ax.add_patch(Circle(xy, r, fc="white", ec=INK, lw=LINE, zorder=6))
    ax.add_patch(Circle(xy, r * 0.3, fc=INK, ec=INK, zorder=7))


def bar(ax, p0, p1, width=7, color=INK, fill="white", ghost=False, zorder=3):
    style = dict(solid_capstyle="round", zorder=zorder)
    edge = GROUND if ghost else color
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=edge, lw=width + 2.2, **style)
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=fill, lw=width, **style)


def ray(ax, p0, p1, color=GREEN, lw=THIN):
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=color, lw=lw, ls=(0, (4, 3)))


def line(ax, p0, p1, color=INK, lw=THIN):
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=color, lw=lw)


def angle(ax, center, r, deg0, deg1, label=None, color=RED, both=True, label_r=None, label_offset=(0, 0)):
    n = 40
    pts = [polar(center, deg0 + (deg1 - deg0) * i / n, r) for i in range(n + 1)]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=color, lw=LINE)
    heads = [(pts[-2], pts[-1])] + ([(pts[1], pts[0])] if both else [])
    for a, b in heads:
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>,head_length=0.6,head_width=0.3", mutation_scale=12,
                                     color=color, lw=0, shrinkA=0, shrinkB=0))
    if label:
        lx, ly = polar(center, (deg0 + deg1) / 2, label_r or r + 18)
        ax.text(lx + label_offset[0], ly + label_offset[1], label, color=color, ha="center", va="center")


def arrow(ax, p0, p1, label=None, color=INK, label_xy=None, ha="left", va="center", lw=LINE):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=12, color=color, lw=lw,
                                 shrinkA=0, shrinkB=0, zorder=8))
    if label:
        ax.text(*(label_xy or p1), label, color=color, ha=ha, va=va)


def motion(ax, center, r, deg0, deg1, label=None, color=INK, label_xy=None):
    n = 40
    pts = [polar(center, deg0 + (deg1 - deg0) * i / n, r) for i in range(n + 1)]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=color, lw=LINE * 1.2)
    ax.add_patch(FancyArrowPatch(pts[-2], pts[-1], arrowstyle="-|>,head_length=0.8,head_width=0.35",
                                 mutation_scale=14, color=color, lw=0, shrinkA=0, shrinkB=0))
    if label:
        ax.text(*(label_xy or pts[-1]), label, color=color, ha="center", va="center")


def path(ax, center, r, deg0, deg1, color=GROUND, lw=THIN):
    n = 60
    pts = [polar(center, deg0 + (deg1 - deg0) * i / n, r) for i in range(n + 1)]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=color, lw=lw, ls=(0, (4, 3)))


def tangent(center, deg_from_down):
    a = math.radians(deg_from_down)
    return math.cos(a), math.sin(a)


def block(ax, x, y, w, h, label=None, fill=FILL, hatch="....", color=INK):
    ax.add_patch(Rectangle((x, y), w, h, fc=fill, ec=color, lw=LINE, hatch=hatch, zorder=2))
    if label:
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", zorder=3,
                bbox=dict(boxstyle="round,pad=0.15", fc=fill, ec="none"))


def along(p0, p1):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    length = math.hypot(dx, dy)
    return length, (dx / length, dy / length), (-dy / length, dx / length)


def at(p0, u, n, s, t=0):
    return p0[0] + u[0] * s + n[0] * t, p0[1] + u[1] * s + n[1] * t


def wall(ax, x, y0, y1, side="left", step=8, depth=8):
    ax.plot([x, x], [y0, y1], color=INK, lw=LINE * 1.3, solid_capstyle="butt")
    sign = -1 if side == "left" else 1
    y = y0
    while y <= y1 - depth:
        ax.plot([x, x + sign * depth], [y + depth, y], color=GROUND, lw=THIN)
        y += step


def spring(ax, p0, p1, coils=6, width=14, lead=12, label=None, label_side=1, color=INK):
    length, u, n = along(p0, p1)
    zig = length - 2 * lead
    pts = [p0, at(p0, u, n, lead)]
    for i in range(2 * coils):
        pts.append(at(p0, u, n, lead + zig * (i + 0.5) / (2 * coils), width / 2 * (1 if i % 2 == 0 else -1)))
    pts += [at(p0, u, n, length - lead), p1]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=color, lw=LINE, solid_joinstyle="miter")
    if label:
        ax.text(*at(p0, u, n, length / 2, label_side * (width / 2 + 12)), label, ha="center", va="center")


def damper(ax, p0, p1, width=16, label=None, label_side=-1, color=INK):
    length, u, n = along(p0, p1)
    cup0, cup1, piston = length * 0.3, length * 0.68, length * 0.55
    line(ax, p0, at(p0, u, n, cup0), color, LINE)
    for t in (width / 2, -width / 2):
        line(ax, at(p0, u, n, cup0, t), at(p0, u, n, cup1, t), color, LINE)
    line(ax, at(p0, u, n, cup0, width / 2), at(p0, u, n, cup0, -width / 2), color, LINE)
    line(ax, at(p0, u, n, piston, width / 2 - 3), at(p0, u, n, piston, -width / 2 + 3), color, LINE * 1.6)
    line(ax, at(p0, u, n, piston), p1, color, LINE)
    if label:
        ax.text(*at(p0, u, n, length / 2, label_side * (width / 2 + 12)), label, ha="center", va="center")


def mass(ax, x, y, w, h, label=None, fill="white"):
    ax.add_patch(Rectangle((x, y), w, h, fc=fill, ec=INK, lw=LINE, zorder=4))
    if label:
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", zorder=5)


def torque(ax, center, r, deg0, deg1, label=None, color=INK, label_xy=None):
    motion(ax, center, r, deg0, deg1, label, color, label_xy)


def dimension(ax, p0, p1, label, offset=20, color=INK):
    length, u, n = along(p0, p1)
    a, b = at(p0, u, n, 0, offset), at(p0, u, n, length, offset)
    for p, q in ((p0, a), (p1, b)):
        ax.plot([p[0], q[0] + n[0] * 4], [p[1], q[1] + n[1] * 4], color=GROUND, lw=THIN)
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="<|-|>,head_length=0.5,head_width=0.22", mutation_scale=12,
                                 color=color, lw=THIN, shrinkA=0, shrinkB=0))
    mid = at(p0, u, n, length / 2, offset)
    ax.text(*mid, label, ha="center", va="center", color=color,
            bbox=dict(boxstyle="square,pad=0.12", fc="white", ec="none"))


def incline(ax, x0, y0, base, deg, hatch_ground=True):
    h = base * math.tan(math.radians(deg))
    ax.plot([x0, x0 + base, x0 + base, x0], [y0, y0, y0 + h, y0], color=INK, lw=LINE)
    if hatch_ground:
        ground(ax, x0 - 15, x0 + base + 15, y0)
    return (x0, y0), (x0 + base, y0 + h)


def tilted_box(ax, center, w, h, deg, label=None, fill="white", hatch=None):
    a = math.radians(deg)
    u, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    corners = [(center[0] + u[0] * sx * w / 2 + n[0] * sy * h / 2, center[1] + u[1] * sx * w / 2 + n[1] * sy * h / 2)
               for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    ax.add_patch(matplotlib.patches.Polygon(corners, closed=True, fc=fill, ec=INK, lw=LINE, hatch=hatch, zorder=4))
    if label:
        ax.text(*center, label, ha="center", va="center", zorder=5)


def legend(ax, xy, rows, width=None, row_h=22, pad=8):
    x, y = xy
    h = row_h * len(rows) + pad
    w = width or 14 * max(len(r[0]) for r in rows) * 0.55 + 2 * pad
    ax.add_patch(FancyBboxPatch((x, y - h), w, h, boxstyle="round,pad=0,rounding_size=8",
                                fc=BOX, ec="#666666", lw=THIN, zorder=9))
    for i, (text, color) in enumerate(rows):
        ax.text(x + pad, y - pad / 2 - row_h * (i + 0.5), text, color=color, va="center", zorder=10)


def save(fig, stem):
    fig.tight_layout()
    for ext in ("png", "svg", "pdf"):
        fig.savefig(f"{stem}.{ext}", dpi=300 if ext == "png" else None, facecolor="white")
    return [f"{stem}.{e}" for e in ("png", "svg", "pdf")]
