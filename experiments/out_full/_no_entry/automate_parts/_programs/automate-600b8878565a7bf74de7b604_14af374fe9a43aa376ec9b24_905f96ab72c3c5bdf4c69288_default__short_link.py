import math

import sand3d as s3d


def short_link_alone():
    b0 = short_link_body()
    return s3d.assembly("short_link_alone", b0)


def short_link_body():
    return s3d.group(
        "short_link_body",
        s3d.transform(short_link("short_link"), x=0, y=0, z=35, rx=0, ry=0, rz=0),
    )


def short_link(name, w=10, d=30, h=70, bore_d=10, pitch=40):
    ob = s3d.at(s3d.extrude(name, s3d.slot(h, d), w, both=True), ry=90)
    base = s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
    frames = s3d.grid(1, 2, 0, pitch, on=base)
    s3d.hole(ob, bore_d, on=frames)
    return ob
