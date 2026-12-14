import math

import sand3d as s3d


def guide_bushing_alone():
    b0 = guide_bushing_body()
    return s3d.assembly("guide_bushing_alone", b0)


def guide_bushing_body():
    return s3d.group(
        "guide_bushing_body",
        s3d.transform(guide_bushing("guide_bushing"), x=0, y=0, z=40.2, rx=0, ry=0, rz=0),
    )


def guide_bushing(
    name,
    outer_d=59.18,
    height=80.39,
    bore_d=31.75,
    bore_length=54.99,
    cavity_d=50.8,
    cavity_length=76.2,
    shaft_d=40.34,
    shaft_length=50.8,
):
    outer = s3d.extrude(name, s3d.circle(outer_d), height, both=True)
    cavity = s3d.at(s3d.extrude("cavity", s3d.circle(cavity_d), cavity_length, both=True), z=-2.1)
    outer = s3d.cut(outer, cavity)
    shaft = s3d.at(s3d.extrude("inner_shaft", s3d.circle(shaft_d), shaft_length, both=True), z=10.6)
    s3d.join(outer, shaft)
    s3d.hole(outer, bore_d)
    return outer
