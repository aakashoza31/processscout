import math

import sand3d as s3d


def part_c_alone():
    b0 = part_c_body()
    return s3d.assembly("part_c_alone", b0)


def part_c_body():
    return s3d.group(
        "part_c_body",
        s3d.transform(part_c("part_c"), x=0, y=0, z=5.11, rx=0, ry=0, rz=0),
    )


def part_c(
    name,
    width=141.93,
    depth=48.96,
    thick=10.21,
    rim_t=3,
    rim_w=2.3,
    seat=1,
    hinge_d=3.96,
    hinge_l=4,
    hinge_y=15.47,
    bore_d=1.75,
):
    lens = lens_outline(width, depth)
    rim = s3d.at(s3d.extrude(name, s3d.offset(lens, rim_w), seat), z=-thick / 2)
    s3d.pocket(rim, lens)
    wall = s3d.at(
        s3d.extrude("rim wall", s3d.offset(lens, rim_w), rim_t - seat), z=-thick / 2 + seat
    )
    s3d.pocket(wall, s3d.offset(lens, rim_w / 2))
    s3d.join(rim, wall)
    twin = s3d.transform(s3d.copy(rim), mirror="x")
    bridge = s3d.at(
        s3d.extrude(
            "bridge",
            s3d.spline(
                [
                    (-width * 0.10, depth * 0.35),
                    (-width * 0.07, depth * 0.38),
                    (0, depth * 0.42),
                    (width * 0.07, depth * 0.38),
                    (width * 0.10, depth * 0.35),
                    (width * 0.065, depth * 0.21),
                    (0, depth * 0.30),
                    (-width * 0.065, depth * 0.21),
                ],
                closed=True,
            ),
            rim_t,
        ),
        z=-thick / 2,
    )
    s3d.join(rim, twin, bridge)
    pad = s3d.loft(
        "nose pad",
        s3d.station(-thick / 2 + seat, 4, depth * 0.28, x=width * 0.06, y=depth * 0.16),
        s3d.station(thick * 0.25, 3, depth * 0.20, x=width * 0.045, y=depth * 0.16),
    )
    s3d.join(rim, pad, s3d.transform(s3d.copy(pad), mirror="x"))
    add_hinges(rim, width, thick, hinge_d, hinge_l, hinge_y, bore_d, seat)
    return rim


def lens_outline(w, d):
    # Surveyed lens boundary: brow, temple, lower rim, then nasal sweep.
    return s3d.spline(
        [
            (w * 0.067, d * 0.28),
            (w * 0.16, d * 0.41),
            (w * 0.28, d * 0.44),
            (w * 0.40, d * 0.38),
            (w * 0.445, d * 0.25),
            (w * 0.435, -d * 0.08),
            (w * 0.395, -d * 0.36),
            (w * 0.33, -d * 0.43),
            (w * 0.21, -d * 0.42),
            (w * 0.13, -d * 0.32),
            (w * 0.085, -d * 0.06),
        ],
        closed=True,
    )


def add_hinges(ob, w, h, d, l, y, bore, t):
    frame = s3d.grid(2, 1, w - 2 * d).move(y=y, z=h / 2 - d / 2)
    barrel = s3d.at(s3d.extrude("hinge", s3d.circle(d), l, both=True), on=frame, rx=90)
    support = s3d.at(
        s3d.box("hinge upright", d, l, h - d / 2), on=s3d.grid(2, 1, w - 2 * d).move(y=y, z=-h / 2)
    )
    feet = s3d.at(
        s3d.box("hinge foot", 2 * d, l, t), on=s3d.grid(2, 1, w - 2 * d).move(y=y, z=-h / 2)
    )
    s3d.join(ob, barrel, support, feet)
    s3d.hole(ob, bore, on=frame.turn(rx=90))
