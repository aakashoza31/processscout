import math

import sand3d as s3d


def part_e_alone():
    b0 = part_e_body()
    return s3d.assembly("part_e_alone", b0)


def part_e_body():
    return s3d.group(
        "part_e_body",
        s3d.transform(part_e("part_e"), x=0, y=0, z=531, rx=0, ry=0, rz=0),
    )


def part_e(name, w=140, d=250, h=1062):
    rise = w * 0.593
    profile = s3d.poly([(-w / 2, rise), (w / 2, 0), (w / 2, h), (-w / 2, h)])
    body = s3d.extrude(name, profile, d, both=True)
    return s3d.at(body, rx=90, z=-h / 2)
