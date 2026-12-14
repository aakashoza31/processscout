import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=5.08, rx=0, ry=0, rz=0),
    )


def part_b(name, d=23.49, length=66.8, t=10.16):
    hub_y = -21.66
    r = d / 2
    tip_y = length / 2
    arm_width = d * 0.72
    hub = s3d.at(s3d.cylinder("hub", d, t), y=hub_y, z=-t / 2)
    arm_profile = s3d.poly([(-arm_width / 2, hub_y + 9), (arm_width / 2, hub_y + 9), (0, tip_y)])
    arm = s3d.extrude("arm", arm_profile, t, both=True)
    return s3d.join(hub, arm)
