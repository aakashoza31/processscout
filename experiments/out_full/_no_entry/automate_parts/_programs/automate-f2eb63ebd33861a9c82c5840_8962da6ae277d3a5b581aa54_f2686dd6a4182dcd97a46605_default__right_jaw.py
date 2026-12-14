import math

import sand3d as s3d


def right_jaw_alone():
    b0 = right_jaw_body()
    return s3d.assembly("right_jaw_alone", b0)


def right_jaw_body():
    return s3d.group(
        "right_jaw_body",
        s3d.transform(right_jaw("right_jaw"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def right_jaw(name, width=19.05, length=101.6, height=76.2):
    jaw = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    recess = s3d.extrude("recess", s3d.rect(width / 2, 19.05), height, both=True)
    recess = s3d.at(recess, x=-width / 4, y=15.875)
    s3d.cut(jaw, recess)
    return jaw
