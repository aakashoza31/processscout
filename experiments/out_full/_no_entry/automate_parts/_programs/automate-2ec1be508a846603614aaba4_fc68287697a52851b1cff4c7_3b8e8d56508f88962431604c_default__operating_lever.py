import math

import sand3d as s3d


def operating_lever_alone():
    b0 = operating_lever_body()
    return s3d.assembly("operating_lever_alone", b0)


def operating_lever_body():
    return s3d.group(
        "operating_lever_body",
        s3d.transform(operating_lever("operating_lever"), x=0, y=0, z=13.97, rx=0, ry=0, rz=0),
    )


def operating_lever(
    name,
    length=185.42,
    thick=6.35,
    height=27.94,
    bore_d=19.05,
    neck_x=-61.14,
    stem_half=3.81,
    step_x=60.96,
    step_end=86.36,
    hollow_x=51.43,
    hollow_z=-20.32,
    hollow_r=16.51,
    heel_x=64.38,
    tip_curve_x=78.47,
    tip_x=90.17,
):
    eye_x = -length / 2 + height / 2
    neck_r = thick
    neck_z = stem_half + neck_r
    heel_z = 11.43
    heel_r = heel_z + thick
    bend_angle = math.degrees(math.atan2(heel_z - hollow_z, heel_x - hollow_x))
    tip_r = thick - stem_half
    tip_z = tip_r / 2
    tip_curve_z = 2 * thick
    tip_curve_r = bore_d
    outline = s3d.poly(
        [
            (neck_x, stem_half),
            (step_x, stem_half),
            (step_x, tip_z),
            (step_end, tip_z),
            (step_end, stem_half),
            (tip_x, stem_half),
            s3d.arc(center=(tip_x, tip_z), r=tip_r, start=90, end=-45),
            s3d.arc(center=(tip_curve_x, tip_curve_z), r=tip_curve_r, start=-45, end=-90),
            (heel_x, -thick),
            s3d.arc(center=(heel_x, heel_z), r=heel_r, start=-90, end=bend_angle - 180),
            s3d.arc(center=(hollow_x, hollow_z), r=hollow_r, start=bend_angle, end=90),
            (neck_x, -stem_half),
            s3d.arc(center=(neck_x, -neck_z), r=neck_r, start=90, end=150),
            s3d.arc(center=(eye_x, 0), r=height / 2, start=330, end=30 - 360),
            s3d.arc(center=(neck_x, neck_z), r=neck_r, start=210, end=270),
        ]
    )
    part = s3d.extrude(name, outline, thick, both=True)
    part = eye_bore(part, bore_d, eye_x)
    return s3d.at(part, rx=90)


def eye_bore(part, diameter, x):
    return s3d.hole(part, diameter, on=(x, 0))
