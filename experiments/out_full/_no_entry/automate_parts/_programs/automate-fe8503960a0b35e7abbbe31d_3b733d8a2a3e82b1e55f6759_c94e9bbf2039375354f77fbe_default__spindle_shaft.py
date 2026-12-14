import math

import sand3d as s3d


def spindle_shaft_alone():
    b0 = spindle_shaft_body()
    return s3d.assembly("spindle_shaft_alone", b0)


def spindle_shaft_body():
    return s3d.group(
        "spindle_shaft_body",
        s3d.transform(spindle_shaft("spindle_shaft"), x=0, y=0, z=11, rx=0, ry=0, rz=0),
    )


def spindle_shaft(
    name,
    length=134,
    main_d=19,
    end_d=22,
    tip_d=16,
    main_length=70,
    end_length=25,
    tip_length=39,
    bore_d=10,
    bore_depth=44,
    cross_d=8.3,
    cross_x=30,
):
    shoulder = length / 2 - end_length
    tip_shoulder = -length / 2 + tip_length
    body = s3d.at(
        s3d.extrude(name, s3d.circle(main_d), main_length, both=True),
        x=(shoulder + tip_shoulder) / 2,
        ry=90,
    )
    large = s3d.at(
        s3d.extrude("large_end", s3d.circle(end_d), end_length, both=True),
        x=(length - end_length) / 2,
        ry=90,
    )
    left = s3d.at(
        s3d.extrude("left_end", s3d.circle(tip_d), tip_length, both=True),
        x=-(length - tip_length) / 2,
        ry=90,
    )
    body = s3d.join(body, large, left)
    body = axial_bore(body, bore_d, bore_depth, length / 2)
    body = cross_bore(body, cross_d, cross_x, main_d / 2)
    return body


def axial_bore(body, diameter, depth, end_x):
    return s3d.hole(body, diameter, depth=depth, on=s3d.Frame((end_x, 0, 0), normal=(1, 0, 0)))


def cross_bore(body, diameter, x, top):
    return s3d.hole(body, diameter, on=s3d.Frame((x, 0, top)))
