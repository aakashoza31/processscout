import sand3d as s3d
import math


def telescoping_arm():
    fixed_arm = fixed_arm_body()
    sliding_arm = arm(fixed_arm, "sliding_arm", x=19.3, y=-11.6, rx=-90)
    return s3d.assembly("telescoping_arm", fixed_arm, sliding_arm, fixed_arm=fixed_arm, sliding_arm=sliding_arm)


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_arm = s3d.at(sliding_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_arm, frame, kind="prismatic", range=(-24.1, 0))
    return sliding_arm


def fixed_arm_body():
    arm_left_piece = arm_left("arm_left_piece")
    arm_left_piece = s3d.transform(arm_left_piece, x=15.77, y=-12.02, z=6, rz=90)
    return s3d.group("fixed_arm", arm_left_piece)


def sliding_arm_body(name):
    arm_right_piece = arm_right(f"{name}_piece")
    arm_right_piece = s3d.transform(arm_right_piece, x=-35.03, y=-6, z=23.71, ry=-90, rz=90)
    return s3d.group(name, arm_right_piece)


def arm_left(name, length=359.85, width=36, thickness=12):
    strip_width = width - 8
    end_length = (length - 335.85) / 2
    strip = s3d.extrude(name, s3d.rect(length, strip_width), thickness, both=True)
    strip = s3d.at(strip, y=-4)
    pad = s3d.extrude("end_pad", s3d.rect(end_length, width), thickness, both=True)
    pads = s3d.at(pad, x=length / 2 - end_length / 2)
    other = s3d.transform(s3d.copy(pads), mirror="x")
    s3d.join(strip, pads, other)
    s3d.hole(strip, 4, on=[(-169.93, -10), (-169.93, 10), (169.92, -10), (169.92, 10)])
    s3d.hole(strip, 4, on=(-169.93, 10))
    return strip


def arm_right(name, length=359.85, width=36, thickness=12):
    half = length / 2
    inset = 8
    shoulder = half - 18
    profile = s3d.poly(
        [
            (-half, -width / 2),
            (-half, width / 2),
            (half, width / 2),
            (half, -width / 2),
            (shoulder, -width / 2),
            (shoulder, -width / 2 + inset),
            (-shoulder, -width / 2 + inset),
            (-shoulder, -width / 2),
            (-half, -width / 2),
        ]
    )
    body = s3d.extrude(name, profile, thickness, both=True)
    s3d.hole(body, 4, on=[(-169.93, -10), (-169.93, 10), (169.92, 10), (169.92, -10)])
    return body
