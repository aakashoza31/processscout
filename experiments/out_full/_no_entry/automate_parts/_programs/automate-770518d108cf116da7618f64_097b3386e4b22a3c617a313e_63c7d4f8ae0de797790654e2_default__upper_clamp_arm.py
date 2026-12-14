import math

import sand3d as s3d


def upper_clamp_arm_alone():
    b0 = upper_clamp_arm_body()
    return s3d.assembly("upper_clamp_arm_alone", b0)


def upper_clamp_arm_body():
    return s3d.group(
        "upper_clamp_arm_body",
        s3d.transform(upper_clamp_arm("upper_clamp_arm"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def upper_clamp_arm(
    name,
    w=75,
    d=12,
    h=12,
    ramp_length=30,
    tip=2,
    bore_d=6,
    bore_x=0.5,
    pilot_d=1.5,
    pilot_x=-7.5,
    pilot_y=-0.26,
    recess_d=5,
    recess_x=-29.5,
    recess_depth=4,
):
    outline = s3d.poly(
        [(-w / 2, 0), (w / 2, 0), (w / 2, tip), (w / 2 - ramp_length, h), (-w / 2, h)]
    )
    body = s3d.extrude(name, outline, d, both=True)
    body = s3d.at(body, rx=90, z=-h / 2)
    body = drill_arm(
        body, bore_d, bore_x, pilot_d, pilot_x, pilot_y, recess_d, recess_x, recess_depth, h
    )
    return body


def drill_arm(body, bore_d, bore_x, pilot_d, pilot_x, pilot_y, recess_d, recess_x, recess_depth, h):
    s3d.hole(body, bore_d, on=s3d.Frame((bore_x, 0, h / 2)), depth=h)
    s3d.hole(body, pilot_d, on=s3d.Frame((pilot_x, pilot_y, h / 2)), depth=h / 2)
    body = s3d.transform(body, rx=180)
    s3d.hole(body, recess_d, on=s3d.Frame((recess_x, 0, h / 2)), depth=recess_depth)
    return s3d.transform(body, rx=180)
