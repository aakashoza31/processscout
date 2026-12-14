import math

import sand3d as s3d


def notched_stretcher_alone():
    b0 = notched_stretcher_body()
    return s3d.assembly("notched_stretcher_alone", b0)


def notched_stretcher_body():
    return s3d.group(
        "notched_stretcher_body",
        s3d.transform(notched_stretcher("notched_stretcher"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def notched_stretcher(name, length=914.4, width=88.9, height=38.1):
    bar = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    return s3d.cut(
        bar,
        s3d.extrude("end_reliefs", s3d.rect(length * 0.12, width * 0.04), height * 0.12, both=True),
    )
