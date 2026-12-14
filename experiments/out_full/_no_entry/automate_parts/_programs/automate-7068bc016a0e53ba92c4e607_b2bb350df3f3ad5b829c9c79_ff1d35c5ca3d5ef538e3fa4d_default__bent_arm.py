import math

import sand3d as s3d


def bent_arm_alone():
    b0 = bent_arm_body()
    return s3d.assembly("bent_arm_alone", b0)


def bent_arm_body():
    return s3d.group(
        "bent_arm_body",
        s3d.transform(bent_arm("bent_arm"), x=0, y=0, z=273.64, rx=0, ry=0, rz=0),
    )


def bent_arm(name, width=13, reach=188.24, height=547.28):
    radius = width / 2
    upright_y = reach / 2 - radius
    tip_y = -reach / 2 + radius / 2
    tip_z = height / 2 - radius * math.sqrt(3) / 2
    bend_z = tip_z - (upright_y - tip_y) / math.sqrt(3)
    return s3d.wire(
        name, [(0, upright_y, -height / 2), (0, upright_y, bend_z), (0, tip_y, tip_z)], width
    )
