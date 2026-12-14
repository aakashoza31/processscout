import math

import sand3d as s3d


def operating_lever_alone():
    b0 = operating_lever_body()
    return s3d.assembly("operating_lever_alone", b0)


def operating_lever_body():
    return s3d.group(
        "operating_lever_body",
        s3d.transform(operating_lever("operating_lever"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0),
    )


def operating_lever(
    name,
    length=152,
    width=30,
    height=35,
    head_length=30,
    arm_width=18,
    arm_depth=10,
    cheek=6,
    bend_radius=23.335,
    pivot_d=3,
):
    top = height / 2
    root = -length / 2
    arm_length = length - head_length + arm_depth
    arm = s3d.extrude(name, s3d.rect(arm_length, arm_width, r=3), arm_depth, both=True)
    arm = s3d.at(arm, x=(head_length - arm_depth) / 2, z=top - arm_depth / 2)
    arm = underside_channel(arm, arm_length - arm_depth, arm_width - 4.8, 4, top - arm_depth)
    cap = s3d.at(
        s3d.extrude("cap", s3d.rect(head_length, width), arm_depth, both=True),
        x=root + head_length / 2,
        z=top - arm_depth / 2,
    )
    side = fork_cheek(root, width, height, head_length, cheek, bend_radius, pivot_d)
    twin = s3d.transform(s3d.copy(side), mirror="y")
    arm = s3d.join(arm, cap, side, twin)
    arm = s3d.hole(arm, 4, on=s3d.Frame((length / 2 - 6, 0, top)), depth=arm_depth)
    arm = s3d.hole(arm, 4.5, on=s3d.grid(2, 1, 4.5).move(x=root + 8.5, z=top), depth=arm_depth)
    arm = s3d.pocket(arm, s3d.rect(5, 6.5), depth=arm_depth, on=s3d.Frame((root + 20, 0, top)))
    return arm


def underside_channel(ob, length, width, depth, bottom):
    return s3d.pocket(
        ob, s3d.rect(length, width), depth=depth, on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1))
    )


def fork_cheek(root, width, height, head_length, thickness, radius, bore):
    side = s3d.extrude("cheek", s3d.rect(head_length, height, r=5), thickness, both=True)
    side = s3d.at(side, rx=90, x=root + head_length / 2, y=width / 2 - thickness / 2)
    side = s3d.hole(
        side, radius * 2, on=s3d.Frame((root + 38.33, width / 2, -height / 2 + 5), normal=(0, 1, 0))
    )
    side = s3d.hole(
        side, bore, on=s3d.Frame((root + 10, width / 2, -height / 2 + 5), normal=(0, 1, 0))
    )
    return side
