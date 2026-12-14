import math

import sand3d as s3d


def drill_chuck_alone():
    b0 = drill_chuck_body()
    return s3d.assembly("drill_chuck_alone", b0)


def drill_chuck_body():
    return s3d.group(
        "drill_chuck_body",
        s3d.transform(drill_chuck("drill_chuck"), x=0, y=0, z=22.1, rx=0, ry=0, rz=0),
    )


def drill_chuck(
    name,
    length=41.4,
    diameter=44.2,
    rear_bore=40.98,
    rear_step=42.51,
    nose=25.4,
    neck=24.03,
    shoulder=30.48,
    bore=20.62,
    recess=4.76,
    step_depth=1.02,
    nose_depth=6.35,
    bevel=0.51,
):
    h = length / 2
    r = diameter / 2
    shoulder_x = h - nose_depth + (diameter - 41.15) / 2
    neck_x = shoulder_x + 0.79
    nose_x = neck_x + step_depth
    cone_length = (nose - 24.54) / 2 / (3**0.5)
    ob = s3d.revolve(
        name,
        [
            (0, -h),
            (r - bevel, -h),
            (r, -h + bevel),
            (r, h - nose_depth),
            (41.15 / 2, shoulder_x),
            (shoulder / 2, shoulder_x),
            (shoulder / 2, neck_x),
            (neck / 2, neck_x),
            (neck / 2, nose_x),
            (24.54 / 2, nose_x),
            (nose / 2, nose_x + cone_length),
            (nose / 2, h - cone_length),
            (24.54 / 2, h),
            (0, h),
        ],
    )
    ob = s3d.at(ob, ry=90)
    rear_recess(ob, rear_bore, rear_step, recess, step_depth, h)
    s3d.hole(ob, bore, depth=nose_depth, on=s3d.bbox(ob, "+X"))
    return ob


def rear_recess(ob, bore, step, depth, step_depth, half_length):
    s3d.hole(ob, bore, depth=depth, on=s3d.bbox(ob, "-X"))
    frame = s3d.Frame(origin=(-half_length + depth, 0, 0), normal=(1, 0, 0))
    s3d.hole(ob, step, depth=step_depth, on=frame)
    return ob
