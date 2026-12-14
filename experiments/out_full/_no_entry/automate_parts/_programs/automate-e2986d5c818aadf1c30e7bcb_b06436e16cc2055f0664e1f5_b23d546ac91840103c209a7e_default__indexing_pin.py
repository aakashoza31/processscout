import math

import sand3d as s3d


def indexing_pin_alone():
    b0 = indexing_pin_body()
    return s3d.assembly("indexing_pin_alone", b0)


def indexing_pin_body():
    return s3d.group(
        "indexing_pin_body",
        s3d.transform(indexing_pin("indexing_pin"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def indexing_pin(name, d=5, length=9, end_d=4):
    shaft = s3d.extrude(name, s3d.circle(d), length, both=True)
    bevel_len = (d - end_d) / 2
    lower = s3d.at(s3d.cone(name + "_lower", end_d, bevel_len, d2=d), z=-length / 2 - bevel_len)
    upper = s3d.at(s3d.cone(name + "_upper", d, bevel_len, d2=end_d), z=length / 2)
    return s3d.join(shaft, lower, upper)
