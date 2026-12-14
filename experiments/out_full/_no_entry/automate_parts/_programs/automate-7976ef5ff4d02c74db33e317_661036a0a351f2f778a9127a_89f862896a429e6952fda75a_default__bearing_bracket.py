import math

import sand3d as s3d


def bearing_bracket_alone():
    b0 = bearing_bracket_body()
    return s3d.assembly("bearing_bracket_alone", b0)


def bearing_bracket_body():
    return s3d.group(
        "bearing_bracket_body",
        s3d.transform(bearing_bracket("bearing_bracket"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def bearing_bracket(
    name,
    w=22.23,
    d=12.7,
    h=25.4,
    bore_d=15.88,
    mount_d=4.57,
    split_w=1.59,
    bore_z=1.59,
    mount_z=-9.53,
):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    body = bearing_bore(body, bore_d, bore_z)
    body = clamp_bore(body, mount_d, mount_z)
    return split_clamp(body, split_w, d, h, bore_z)


def bearing_bore(body, diameter, height):
    return s3d.hole(body, diameter, on=s3d.Frame((0, 0, height), normal=(0, 1, 0)))


def clamp_bore(body, diameter, height):
    return s3d.hole(body, diameter, on=s3d.Frame((0, 0, height), normal=(1, 0, 0)))


def split_clamp(body, width, depth, height, bore_height):
    tool = s3d.extrude("split", s3d.rect(width, depth), height / 2 + bore_height)
    tool = s3d.at(tool, z=-height / 2)
    return s3d.cut(body, tool)
