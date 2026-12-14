import math

import sand3d as s3d


def rear_frame_half_alone():
    b0 = rear_frame_half_body()
    return s3d.assembly("rear_frame_half_alone", b0)


def rear_frame_half_body():
    return s3d.group(
        "rear_frame_half_body",
        s3d.transform(rear_frame_half("rear_frame_half"), x=0, y=0, z=3.67, rx=0, ry=0, rz=0),
    )


def rear_frame_half(
    name,
    w=46.93,
    d=25.87,
    t=7.35,
    rod_d=2.54,
    ear_d=6.6,
    ear_t=1.9,
    rod_x=20.83,
    ear_y=-9.26,
    top_y=11.57,
    blend_l=6.4,
):
    ear_x = w / 2 - ear_t / 2
    end_y = ear_y + blend_l
    frame = s3d.wire(
        name, [(-rod_x, end_y, 0), (-rod_x, top_y, 0), (rod_x, top_y, 0), (rod_x, end_y, 0)], rod_d
    )
    ear = eye_transition("eye", ear_d, ear_t, rod_d, ear_x, rod_x, ear_y, blend_l)
    twin = s3d.transform(s3d.copy(ear), mirror="x")
    return s3d.join(frame, ear, twin)


def eye_transition(name, diameter, thickness, bore, eye_x, rod_x, eye_y, length):
    ear = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    ear = s3d.at(ear, ry=90, x=eye_x, y=eye_y)
    transition = s3d.loft(
        "transition",
        s3d.station(0, thickness, diameter, x=eye_x),
        s3d.station(length, bore, bore, x=rod_x),
    )
    transition = s3d.at(transition, rx=-90, y=eye_y)
    ear = s3d.join(ear, transition)
    return s3d.hole(ear, bore, on=s3d.Frame((eye_x + thickness / 2, eye_y, 0), normal=(1, 0, 0)))
