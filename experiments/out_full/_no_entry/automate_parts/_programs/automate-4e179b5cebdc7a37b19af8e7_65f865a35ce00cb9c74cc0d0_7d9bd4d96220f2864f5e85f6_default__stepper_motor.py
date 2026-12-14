import math

import sand3d as s3d


def stepper_motor_alone():
    b0 = stepper_motor_body()
    return s3d.assembly("stepper_motor_alone", b0)


def stepper_motor_body():
    return s3d.group(
        "stepper_motor_body",
        s3d.transform(stepper_motor("stepper_motor"), x=0, y=0, z=30, rx=0, ry=0, rz=0),
    )


def stepper_motor(
    name,
    w=42.3,
    h=60,
    bolt=3.5,
    pitch=31,
    boss_d=22,
    boss_h=2,
    shaft_d=4.5,
    shaft_l=18,
    cap_h=8,
    cap_clip=4,
    body_clip=8,
    bore_depth=4.5,
    rear_bore=8,
    rear_depth=1,
):
    casing_h = h - shaft_l - boss_h
    bottom = -h / 2
    top = bottom + casing_h
    case = s3d.at(
        s3d.extrude(name, s3d.rect(w, w, chamfer=body_clip), casing_h - 2 * cap_h), z=bottom + cap_h
    )
    lower = s3d.at(s3d.extrude("lower_cap", s3d.rect(w, w, chamfer=cap_clip), cap_h), z=bottom)
    upper = s3d.at(s3d.extrude("upper_cap", s3d.rect(w, w, chamfer=cap_clip), cap_h), z=top - cap_h)
    case = s3d.join(case, lower, upper)
    case = mounting_bores(case, bolt, pitch, bore_depth, top)
    case = s3d.hole(case, rear_bore, depth=rear_depth, on=s3d.bbox(case, "-Z"))
    boss = s3d.at(s3d.cylinder("boss", boss_d, boss_h), z=top)
    spindle = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_l), z=top + boss_h)
    return s3d.join(case, boss, spindle)


def mounting_bores(ob, diameter, pitch, depth, top):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.grid(2, 2, pitch, pitch).move(z=top))
