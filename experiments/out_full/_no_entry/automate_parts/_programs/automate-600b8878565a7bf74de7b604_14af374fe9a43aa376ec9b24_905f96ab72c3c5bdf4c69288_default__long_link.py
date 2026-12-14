import math

import sand3d as s3d


def long_link_alone():
    b0 = long_link_body()
    return s3d.assembly("long_link_alone", b0)


def long_link_body():
    return s3d.group(
        "long_link_body",
        s3d.transform(long_link("long_link"), x=0, y=0, z=52.5, rx=0, ry=0, rz=0),
    )


def long_link(name, width=30, thickness=10, length=105, bore_d=10, spacing=75):
    plate = s3d.at(s3d.extrude(name, s3d.slot(length, width), thickness, both=True), ry=90)
    frames = s3d.grid(1, 2, 0, spacing, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))
    s3d.hole(plate, bore_d, on=frames, depth=2 * thickness)
    return plate
