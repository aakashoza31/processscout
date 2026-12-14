import sand3d as s3d
import math


def dial_spinner():
    part_a = part_a_body()
    part_b_body = pointer(part_a, "part_b_body", x=0.02, y=-0.03, z=25.44)
    return s3d.assembly("dial_spinner", part_a, part_b_body, part_b_body=part_b_body)


def pointer(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_fn(f"{name}_piece"), on=frame)
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def part_a_body():
    a_dial = s3d.transform(dial("a_dial"), x=0.02, y=-0.03, z=12.74)
    return s3d.group("part_a_body", a_dial)


def part_b_body_fn(name):
    piece = s3d.transform(part_b(name), x=-3.27, y=-21.41, z=5.08, rz=171.32)
    return s3d.group(name, piece)


def dial(name):
    return s3d.at(s3d.extrude(name, s3d.circle(133.67), 25.4, both=True))


def part_b(name, d=23.49, length=66.8, t=10.16):
    hub_y = -21.66
    r = d / 2
    tip_y = length / 2
    arm_width = d * 0.72
    hub = s3d.at(s3d.cylinder("hub", d, t), y=hub_y, z=-t / 2)
    arm_profile = s3d.poly([(-arm_width / 2, hub_y + 9), (arm_width / 2, hub_y + 9), (0, tip_y)])
    arm = s3d.extrude("arm", arm_profile, t, both=True)
    return s3d.join(hub, arm)
