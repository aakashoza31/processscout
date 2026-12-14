import math

import sand3d as s3d


def flanged_spindle_alone():
    b0 = flanged_spindle_body()
    return s3d.assembly("flanged_spindle_alone", b0)


def flanged_spindle_body():
    return s3d.group(
        "flanged_spindle_body",
        s3d.transform(flanged_spindle("flanged_spindle"), x=0, y=0, z=75.77, rx=0, ry=0, rz=0),
    )


def flanged_spindle(
    name,
    length=114.28,
    diameter=151.53,
    bore_d=46.44,
    shaft_d=51.52,
    shaft_length=61.84,
    flange_t=1.51,
    waist_x=-36,
    waist_r=54,
    bend_x=-20,
    bend_r=46,
):
    end = length / 2
    neck = end - shaft_length
    rim = diameter / 2
    outer = shaft_d / 2
    inner = bore_d / 2
    wall = outer - inner
    outline = s3d.poly(
        [
            (rim, -end),
            (rim, -end + flange_t),
            s3d.spline([(rim, -end + flange_t), (68, -47), (61, -40), (waist_r, waist_x)]),
            s3d.spline([(waist_r, waist_x), (bend_r, bend_x), (36, -12), (outer, neck)]),
            (outer, end),
            (inner, end),
            (inner, neck - flange_t),
            s3d.spline(
                [
                    (inner, neck - flange_t),
                    (33, -13),
                    (bend_r - wall, bend_x - flange_t),
                    (waist_r - wall, waist_x - flange_t),
                ]
            ),
            s3d.spline([(waist_r - wall, waist_x - flange_t), (59, -41), (66, -48), (rim, -end)]),
        ]
    )
    return s3d.at(s3d.revolve(name, outline), ry=90)
