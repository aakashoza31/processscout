import math

import sand3d as s3d


def pinion_gear_alone():
    b0 = pinion_gear_body()
    return s3d.assembly("pinion_gear_alone", b0)


def pinion_gear_body():
    return s3d.group(
        "pinion_gear_body",
        s3d.transform(pinion_gear("pinion_gear"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def pinion_gear(name, d=26, root_d=20, h=5, teeth=10, tip_width=3, root_width=4):
    root = s3d.extrude(name, s3d.circle(root_d), h, both=True)
    return add_teeth(root, d, root_d, h, teeth, tip_width, root_width)


def add_teeth(root, d, root_d, h, count, tip_width, root_width):
    profile = s3d.poly(
        [
            (root_d / 2 - tip_width / 2, -root_width / 2),
            (d / 2, -tip_width / 2),
            (d / 2, tip_width / 2),
            (root_d / 2 - tip_width / 2, root_width / 2),
        ]
    )
    tooth = s3d.extrude("tooth", profile, h, both=True)
    return s3d.join(root, s3d.at(tooth, on=s3d.ring(count, 0, start=90)))
