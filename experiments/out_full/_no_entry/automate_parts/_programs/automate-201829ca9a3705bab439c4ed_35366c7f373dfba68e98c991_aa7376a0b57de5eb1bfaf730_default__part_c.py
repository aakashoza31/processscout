import math

import sand3d as s3d


def part_c_alone():
    b0 = part_c_body()
    return s3d.assembly("part_c_alone", b0)


def part_c_body():
    return s3d.group(
        "part_c_body",
        s3d.transform(part_c("part_c"), x=0, y=0, z=8.95, rx=0, ry=0, rz=0),
    )


def part_c(
    name,
    w=148.07,
    d=40.86,
    h=17.89,
    rim=3,
    bridge=14,
    lens=56,
    brow=17,
    heel=60,
    hinge_d=3.96,
    bore=1.75,
    hinge_y=7.2,
):
    half = frame_half(name, w / 2, d / 2, rim, bridge / 2, lens, brow, heel)
    other = s3d.transform(s3d.copy(half), mirror="x")
    frame = s3d.join(half, other)
    lug = hinge("hinge", hinge_d, bore, rim + 1)
    lug = s3d.at(lug, x=w / 2 - rim, y=hinge_y, z=h / 2 - hinge_d / 2)
    stem = s3d.at(
        s3d.box("hinge_root", hinge_d, rim + 1, h / 2 - hinge_d / 2),
        x=w / 2 - rim,
        y=hinge_y,
        z=-rim / 2 + rim / 12,
    )
    rest = nose_rest(bridge / 2, rim, h / 2 - hinge_d / 2)
    s3d.join(
        frame,
        lug,
        stem,
        rest,
        s3d.transform(s3d.copy(lug), mirror="x"),
        s3d.transform(s3d.copy(stem), mirror="x"),
        s3d.transform(s3d.copy(rest), mirror="x"),
    )
    return frame


def frame_half(name, reach, depth, rim, neck, lens, brow, heel):
    outline = s3d.spline(
        [
            (0, depth - neck),
            (brow, depth - rim / 2),
            (reach / 2, depth),
            (heel, brow),
            (reach - rim / 2, depth - neck),
            (reach - 2 * rim, neck / 2),
            (heel + rim, -depth / 2),
            (heel, -brow),
            (lens, -depth + rim / 4),
            (reach / 2, -depth + rim / 4),
            (brow, -brow),
            (neck + rim, -depth / 2),
            (neck, neck),
            (0, depth - neck - rim),
        ],
        closed=True,
    )
    half = s3d.at(s3d.extrude(name, outline, rim), z=-rim / 2 + rim / 12)
    opening = s3d.spline(
        [
            (neck + rim, depth - neck),
            (brow + rim, brow),
            (reach / 2, depth - rim),
            (heel, depth - neck - rim),
            (heel + rim, neck),
            (heel, -brow + rim),
            (lens, -depth + rim),
            (reach / 2, -depth + rim),
            (brow, -brow + rim),
            (neck + rim, 0),
        ],
        closed=True,
    )
    s3d.pocket(half, opening, on=half.face("top"))
    return half


def hinge(name, diameter, bore, length):
    lug = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    s3d.hole(lug, bore)
    return s3d.at(lug, rx=90)


def nose_rest(neck, rim, height):
    path = s3d.spline(
        [(neck + rim, 0), (neck + rim / 2, neck / 2), (neck, neck)], tangents=((0, 1), (0, 1))
    )
    rest = s3d.extrude("nose_rest", s3d.stroke(path, rim), height - rim / 2)
    return s3d.at(rest, z=rim / 2)
