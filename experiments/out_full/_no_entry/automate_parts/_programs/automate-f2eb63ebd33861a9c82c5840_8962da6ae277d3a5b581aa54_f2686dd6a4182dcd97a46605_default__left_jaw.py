import math

import sand3d as s3d


def left_jaw_alone():
    b0 = left_jaw_body()
    return s3d.assembly("left_jaw_alone", b0)


def left_jaw_body():
    return s3d.group(
        "left_jaw_body",
        s3d.transform(left_jaw("left_jaw"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def left_jaw(name="a left_jaw", w=19.05, d=101.6, h=76.2):
    jaw = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    notch = s3d.extrude("notch_tool", s3d.rect(w / 2, 19.05), h, both=True)
    notch = s3d.transform(notch, x=-w / 4, y=15.875)
    s3d.cut(jaw, notch)
    return jaw
