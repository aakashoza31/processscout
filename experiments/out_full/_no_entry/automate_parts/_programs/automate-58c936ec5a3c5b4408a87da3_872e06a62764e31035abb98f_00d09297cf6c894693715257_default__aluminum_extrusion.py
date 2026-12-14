import math

import sand3d as s3d


def aluminum_extrusion_alone():
    b0 = aluminum_extrusion_body()
    return s3d.assembly("aluminum_extrusion_alone", b0)


def aluminum_extrusion_body():
    return s3d.group(
        "aluminum_extrusion_body",
        s3d.transform(aluminum_extrusion("aluminum_extrusion"), x=0, y=0, z=275, rx=0, ry=0, rz=0),
    )


def aluminum_extrusion(name, width=38.1, length=550, bore=6.65):
    body = s3d.extrude(name, s3d.rect(width, width, r=2.5), length, both=True)
    s3d.hole(body, bore, on=(0, 0))
    slot_width = width * 0.24
    depth = width * 0.31
    top = s3d.at(
        s3d.extrude("slot_top", s3d.rect(slot_width, depth, r=1.5), length, both=True),
        y=width / 2 - depth / 2,
    )
    bottom = s3d.transform(s3d.copy(top), mirror="y")
    right = s3d.at(
        s3d.extrude("slot_right", s3d.rect(depth, slot_width, r=1.5), length, both=True),
        x=width / 2 - depth / 2,
    )
    left = s3d.transform(s3d.copy(right), mirror="x")
    s3d.cut(body, top, bottom, right, left)
    return body
