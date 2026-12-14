import math

import sand3d as s3d


def flower_ornament_alone():
    b0 = flower_ornament_body()
    return s3d.assembly("flower_ornament_alone", b0)


def flower_ornament_body():
    return s3d.group(
        "flower_ornament_body",
        s3d.transform(flower_ornament("flower_ornament"), x=0, y=0, z=1.59, rx=0, ry=0, rz=0),
    )


def flower_ornament(
    name, w=110.95, d=64.73, t=3.18, ring_w=62.5, ring_d=39, opening_w=50, opening_d=26, leaf_t=1.52
):
    rim = s3d.extrude(name, s3d.ellipse(ring_w, ring_d), t, both=True)
    s3d.pocket(rim, s3d.ellipse(opening_w, opening_d), on=rim.face("top"))
    end = flower_end(w, d, leaf_t, t)
    return s3d.join(rim, end, s3d.transform(s3d.copy(end), mirror="x"))


def flower_end(w, d, leaf_t, t):
    root = (24, 10)
    tip = (42, d / 2)
    notch = (38, 11)
    side_tip = (w / 2, 10.4)
    valley = (41, 0)
    outline = s3d.poly(
        [
            root,
            round_run(root, tip, 21.4),
            round_run(tip, notch, 17.64),
            round_run(notch, side_tip, 14.825),
            round_run(side_tip, valley, 24.45),
            (24, 0),
        ]
    )
    leaf = s3d.at(s3d.extrude("petals", outline, leaf_t), z=-t / 2)
    return s3d.join(leaf, s3d.transform(s3d.copy(leaf), mirror="y"))


def round_run(a, b, radius):
    dx, dy = b[0] - a[0], b[1] - a[1]
    chord = math.hypot(dx, dy)
    rise = math.sqrt(radius * radius - chord * chord / 4)
    cx = (a[0] + b[0]) / 2 + dy * rise / chord
    cy = (a[1] + b[1]) / 2 - dx * rise / chord
    start = math.degrees(math.atan2(a[1] - cy, a[0] - cx))
    finish = math.degrees(math.atan2(b[1] - cy, b[0] - cx))
    while finish > start:
        finish -= 360
    return s3d.arc(center=(cx, cy), r=radius, start=start, end=finish)
