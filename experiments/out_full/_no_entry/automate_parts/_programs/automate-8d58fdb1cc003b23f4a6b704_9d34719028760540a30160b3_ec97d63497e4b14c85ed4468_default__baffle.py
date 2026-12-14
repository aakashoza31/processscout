import math

import sand3d as s3d


def baffle_alone():
    b0 = baffle_body()
    return s3d.assembly("baffle_alone", b0)


def baffle_body():
    return s3d.group(
        "baffle_body",
        s3d.transform(baffle("baffle"), x=0, y=0, z=1.25, rx=0, ry=0, rz=0),
    )


def baffle(name, d=30, bore_d=21.5, t=2.5, slot_width=2.14):
    ring = s3d.extrude(name, s3d.circle(d), t, both=True)
    s3d.hole(ring, bore_d)
    tool = s3d.extrude("opening", s3d.rect(4, slot_width), t + 2, both=True)
    tools = s3d.at(tool, on=s3d.ring(6, bore_d / 2 + 0.8))
    s3d.cut(ring, tools)
    return ring
