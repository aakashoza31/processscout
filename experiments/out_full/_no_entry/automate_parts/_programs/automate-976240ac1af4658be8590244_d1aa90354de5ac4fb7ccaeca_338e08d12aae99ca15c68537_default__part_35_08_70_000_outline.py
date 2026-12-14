import math

import sand3d as s3d


def part_35_08_70_000_outline_alone():
    b0 = part_35_08_70_000_outline_body()
    return s3d.assembly("part_35_08_70_000_outline_alone", b0)


def part_35_08_70_000_outline_body():
    return s3d.group(
        "part_35_08_70_000_outline_body",
        s3d.transform(
            part_35_08_70_000_outline("part_35_08_70_000_outline"),
            x=0,
            y=0,
            z=22.1,
            rx=0,
            ry=0,
            rz=0,
        ),
    )


def part_35_08_70_000_outline(
    name,
    length=41.4,
    diameter=44.2,
    rear_depth=5.78,
    rear_bore=40.98,
    rear_relief=42.51,
    relief_length=1.02,
    bore=20.62,
    bore_depth=6.35,
    shoulder=30.48,
    neck=24.03,
    nose=25.4,
    nose_length=2.45,
    rim=0.51,
):
    h = length / 2
    r = diameter / 2
    front = h - bore_depth
    shoulder_end = h - 3.96
    neck_end = shoulder_end + relief_length
    cone_length = (nose - 24.54) / 2 / 1.73
    nose_start = h - cone_length - nose_length
    profile = [
        (0, -h),
        (r - rim, -h),
        (r, -h + rim),
        (r, front),
        (r - 1.525, shoulder_end - 0.79),
        (shoulder / 2, shoulder_end - 0.79),
        (shoulder / 2, shoulder_end),
        (neck / 2, shoulder_end),
        (neck / 2, neck_end),
        (24.54 / 2, neck_end),
        (nose / 2, nose_start),
        (nose / 2, h - cone_length),
        (24.54 / 2, h),
        (0, h),
    ]
    ob = s3d.revolve(name, profile)
    ob = blind_bores(ob, h, bore, bore_depth, rear_bore, rear_depth, rear_relief, relief_length)
    return s3d.at(ob, ry=90)


def blind_bores(
    ob, half_length, bore, bore_depth, rear_bore, rear_depth, rear_relief, relief_length
):
    ob = s3d.hole(ob, bore, on=s3d.Frame((0, 0, half_length)), depth=bore_depth)
    rear = s3d.Frame((0, 0, -half_length), normal=(0, 0, -1))
    ob = s3d.hole(ob, rear_bore, on=rear, depth=rear_depth - relief_length)
    inner = s3d.Frame((0, 0, -half_length + rear_depth - relief_length), normal=(0, 0, -1))
    return s3d.pocket(ob, s3d.circle(rear_relief), on=inner, depth=relief_length)
