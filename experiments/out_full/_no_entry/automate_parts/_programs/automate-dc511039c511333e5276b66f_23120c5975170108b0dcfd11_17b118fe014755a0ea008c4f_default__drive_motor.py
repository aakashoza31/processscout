import math

import sand3d as s3d


def drive_motor_alone():
    b0 = drive_motor_body()
    return s3d.assembly("drive_motor_alone", b0)


def drive_motor_body():
    return s3d.group(
        "drive_motor_body",
        s3d.transform(drive_motor("drive_motor"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def drive_motor(
    name,
    w=28.5,
    d=28.16,
    h=20,
    shaft_d=14,
    shaft_l=14,
    flange_d=17.5,
    flange_l=4.2,
    small_d=6.4,
    small_l=5.2,
    bore_d=2,
    bore_l=3,
    pitch=25,
    axis_y=-0.08,
    end_l=5.1,
):
    shoulder = -w / 2 + flange_l + shaft_l
    lap = bore_d / 100
    case = s3d.at(
        s3d.extrude(name, s3d.rect(end_l, d + 2 * axis_y), h, both=True),
        x=w / 2 - end_l / 2,
        y=axis_y,
    )
    neck = s3d.at(
        s3d.extrude("neck", s3d.rect(small_l + lap, h), h, both=True),
        x=shoulder + (small_l + lap) / 2,
        y=axis_y,
    )
    case = s3d.join(case, neck)
    small = round_shaft(
        "small", small_d, small_l + lap, shoulder + (small_l + lap) / 2, axis_y - h / 2
    )
    rear = s3d.transform(s3d.copy(small), mirror="y", y=2 * axis_y)
    case = s3d.join(case, small)
    case = s3d.join(case, rear)
    shaft = round_shaft("shaft", shaft_d, shaft_l + 2 * lap, shoulder - shaft_l / 2, axis_y)
    case = s3d.join(case, shaft)
    flange = round_shaft("flange", flange_d, flange_l + lap, -w / 2 + (flange_l + lap) / 2, axis_y)
    case = s3d.join(case, flange)
    drill_mounts(
        case, bore_d, bore_l, w / 2 - bore_d / 2 - bore_d / 20, -h / 4, (pitch + bore_l) / 2, axis_y
    )
    return case


def round_shaft(name, d, length, x, y):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), x=x, y=y, ry=90)


def drill_mounts(ob, d, depth, x, z, half_depth, y):
    frame = s3d.Frame((x, y + half_depth, z), normal=(0, 1, 0))
    s3d.hole(ob, d, on=frame, depth=depth)
    frame = s3d.Frame((x, y - half_depth, z), normal=(0, -1, 0))
    s3d.hole(ob, d, on=frame, depth=depth)
