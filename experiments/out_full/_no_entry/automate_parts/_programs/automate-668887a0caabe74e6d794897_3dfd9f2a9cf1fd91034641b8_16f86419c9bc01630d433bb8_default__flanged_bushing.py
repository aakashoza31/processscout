import math

import sand3d as s3d


def flanged_bushing_alone():
    b0 = flanged_bushing_body()
    return s3d.assembly("flanged_bushing_alone", b0)


def flanged_bushing_body():
    return s3d.group(
        "flanged_bushing_body",
        s3d.transform(flanged_bushing("flanged_bushing"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def flanged_bushing(name, flange_d=25, flange_t=2, shaft_d=15, shaft_l=18, bore_d=5):
    flange = s3d.at(s3d.extrude("flange", s3d.circle(flange_d), flange_t, both=True), z=-9)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), z=1)
    body = s3d.join(flange, shaft)
    s3d.hole(body, bore_d)
    return body
