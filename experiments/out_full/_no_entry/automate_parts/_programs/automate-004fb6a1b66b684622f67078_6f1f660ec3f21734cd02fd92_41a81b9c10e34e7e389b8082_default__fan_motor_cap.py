import math

import sand3d as s3d


def fan_motor_cap_alone():
    b0 = fan_motor_cap_body()
    return s3d.assembly("fan_motor_cap_alone", b0)


def fan_motor_cap_body():
    return s3d.group(
        "fan_motor_cap_body",
        s3d.transform(fan_motor_cap("fan_motor_cap"), x=0, y=0, z=22.12, rx=0, ry=0, rz=0),
    )


def fan_motor_cap(
    name,
    diameter=45,
    thickness=4,
    bolt_d=2.5,
    counterbore_d=5.6,
    bore_d=6.5,
    bolt_radius=18.5,
    inner_pitch=14,
    bevel=1,
    tilt=105,
):
    cap = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.chamfer(cap, bevel, edges="bottom", angle=45)
    drill_pattern(cap, bolt_d, counterbore_d, thickness - bevel, bolt_radius, inner_pitch)
    s3d.hole(cap, bore_d, on=cap.face("top"))
    shift = bevel * math.sin(math.radians(tilt - 90)) / 2
    return s3d.at(cap, ry=tilt, x=-shift, z=shift)


def drill_pattern(cap, diameter, counterbore_d, depth, radius, pitch):
    rear = cap.face("bottom")
    s3d.hole(cap, diameter, cbore=(counterbore_d, depth), on=s3d.ring(6, radius, start=90, on=rear))
    s3d.hole(cap, diameter, cbore=(counterbore_d, depth), on=s3d.grid(1, 2, 0, pitch, on=rear))
