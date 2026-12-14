import math

import sand3d as s3d


def cover_knob_alone():
    b0 = cover_knob_body()
    return s3d.assembly("cover_knob_alone", b0)


def cover_knob_body():
    return s3d.group(
        "cover_knob_body",
        s3d.transform(cover_knob("cover_knob"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def cover_knob(name, bottom_d=10, top_d=24.4, height=20):
    body = s3d.at(s3d.cone(name, bottom_d, height, d2=top_d), z=-height / 2)
    s3d.fillet(body, 3, edges="top")
    return body
