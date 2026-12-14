import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=8, rx=0, ry=0, rz=0),
    )


def mounting_plate(
    name,
    d=70,
    h=16,
    bore_pitch=27,
    inner_pitch=15.75,
    outer_d=8,
    inner_d=5.5,
    recess_d=41,
    recess_depth=2.5,
    ball_d=5,
    bevel=1,
    inner_csk=11.2,
):
    plate = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.chamfer(plate, bevel, edges="top bottom")
    mounting_holes(
        plate, outer_d, outer_d + 2 * bevel, h / 2, s3d.ring(8, bore_pitch).move(z=h / 2)
    )
    mounting_holes(
        plate,
        inner_d,
        inner_csk,
        h - recess_depth,
        s3d.ring(7, inner_pitch, start=135, angle=270).move(z=h / 2),
    )
    s3d.hole(plate, ball_d, depth=ball_d, on=s3d.Frame((0, inner_pitch, h / 2)))
    s3d.hole(
        plate,
        recess_d,
        depth=recess_depth,
        csk=(recess_d + 2 * bevel, 90),
        on=s3d.Frame((0, 0, -h / 2), normal=(0, 0, -1)),
    )
    ball = s3d.at(s3d.sphere("ball", ball_d), y=inner_pitch, z=-h / 2)
    return s3d.join(plate, ball)


def mounting_holes(plate, diameter, mouth, depth, frames):
    return s3d.hole(plate, diameter, depth=depth, csk=(mouth, 90), on=frames)
