import sand3d as s3d
import math


def rotating_pointer():
    dial_base = dial_base_body()
    pointer_arm = arm(dial_base, "pointer_arm", x=0.04, y=-0.04, z=5.6)
    return s3d.assembly("rotating_pointer", dial_base, pointer_arm)


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pointer_arm = s3d.at(pointer_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pointer_arm, frame, kind="continuous")
    return pointer_arm


def dial_base_body():
    dial_plate_piece = s3d.transform(dial_plate("dial_plate"), x=0.04, y=-0.04, z=9.54)
    return s3d.group("dial_base", dial_plate_piece)


def pointer_arm_body(name):
    pointer_arm_piece = s3d.transform(pointer(f"{name}_piece"), x=-11.17, y=15.11, z=-2.79, rz=36.46)
    return s3d.group(name, pointer_arm_piece)


def dial_plate(name):
    return s3d.at(s3d.extrude(name, s3d.circle(112.18), 7.87, both=True))


def pointer(name, diameter=19.95, length=57.54, thickness=5.59):
    radius = diameter / 2
    hub_y = -18.79
    tip_y = length / 2
    outline = s3d.poly(
        [
            s3d.arc(center=(0, hub_y), r=radius, start=135, end=405),
            (0, tip_y),
        ]
    )
    return s3d.extrude(name, outline, thickness, both=True)
