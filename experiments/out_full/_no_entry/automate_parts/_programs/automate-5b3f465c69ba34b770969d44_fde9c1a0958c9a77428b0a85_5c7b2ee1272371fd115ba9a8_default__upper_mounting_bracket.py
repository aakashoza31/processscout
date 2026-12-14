import math

import sand3d as s3d


def upper_mounting_bracket_alone():
    b0 = upper_mounting_bracket_body()
    return s3d.assembly("upper_mounting_bracket_alone", b0)


def upper_mounting_bracket_body():
    return s3d.group(
        "upper_mounting_bracket_body",
        s3d.transform(
            upper_mounting_bracket("upper_mounting_bracket"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0
        ),
    )


def upper_mounting_bracket(
    name,
    w=342.9,
    d=139.7,
    t=25.4,
    inset=3.175,
    end_inset=15.875,
    neck=133.35,
    notch=7.4083,
    peg_d=19.05,
    peg_length=12.7,
    peg_y=-19.05,
    peg_pitch=317.5,
    fillet_r=2.54,
):
    flange = s3d.extrude(name, bracket_outline(w, d, neck, notch, t / 2), t / 4)
    upper = s3d.extrude("upper", bracket_outline(w, d, neck, notch, t / 2), t / 4)
    clip = s3d.at(s3d.box("inset", w - 2 * end_inset, d - 2 * inset, t / 4), z=0)
    upper = s3d.intersect(upper, clip)
    upper = s3d.at(upper, z=t / 4)
    flange = s3d.join(flange, upper)
    return add_pegs(flange, peg_d, peg_length, peg_pitch, peg_y, fillet_r)


def bracket_outline(w, d, neck, notch, tip):
    return s3d.poly(
        [
            (-w / 2, -d / 2),
            (-w / 2 + tip, -d / 2),
            (-neck / 2, notch),
            (neck / 2, notch),
            (w / 2 - tip, -d / 2),
            (w / 2, -d / 2),
            (w / 2, d / 2),
            (-w / 2, d / 2),
        ]
    )


def add_pegs(ob, diameter, length, pitch, y, radius):
    peg = s3d.at(s3d.cylinder("peg", diameter, length), z=-length)
    peg = s3d.fillet(peg, radius, edges="bottom")
    pegs = s3d.at(peg, on=s3d.grid(2, 1, pitch).move(y=y))
    return s3d.join(ob, pegs)
