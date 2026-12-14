import math

import sand3d as s3d


def box_base_alone():
    b0 = box_base_body()
    return s3d.assembly("box_base_alone", b0)


def box_base_body():
    return s3d.group(
        "box_base_body",
        s3d.transform(box_base("box_base"), x=0, y=0, z=39.5, rx=0, ry=0, rz=0),
    )


def box_base(name, w=230, d=140, h=79):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    return s3d.shell(block, 19, open="top")
