import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=7.88, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name,
    w=27.21,
    t=0.8,
    bore=16.12,
    small=2.22,
    radius=14.25,
    web=2.52,
    height=15.77,
    wall_x=9.62,
    heel=7.56,
    notch_y=8.05,
    notch_r=1.1,
):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, w, r=1.6), t), z=-height / 2)
    s3d.hole(plate, bore)
    s3d.hole(plate, small, on=s3d.ring(4, radius, start=45))
    s3d.hole(plate, 9.07, on=(0, -16.62))
    rib = upright(web, height, t, wall_x, heel, notch_y, notch_r)
    s3d.join(plate, rib, s3d.transform(s3d.copy(rib), mirror="x"))
    return plate


def upright(web, height, t, wall_x, heel, notch_y, notch_r):
    bottom = -height / 2 + t
    top = height / 2
    outline = s3d.poly(
        [
            (-heel, bottom),
            (2.8, 3.4),
            (5.7, top - 0.1),
            (6.2, top),
            (notch_y - notch_r, top - 1),
            (notch_y - notch_r, top - 2),
            s3d.arc(center=(notch_y, top - 2), r=notch_r, start=180, end=360),
            (notch_y + notch_r, top - 1),
            (10.2, top),
            s3d.spline([(10.2, top), (11, top - 1.6), (10.4, top - 3.4), (8.3, 0.5), (heel, -2)]),
            (heel, bottom),
        ]
    )
    return s3d.extrude(
        "upright", outline, web, on=s3d.Frame((wall_x, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    )
