import math

import sand3d as s3d


def flanged_bushing_alone():
    b0 = flanged_bushing_body()
    return s3d.assembly("flanged_bushing_alone", b0)


def flanged_bushing_body():
    return s3d.group(
        "flanged_bushing_body",
        s3d.transform(flanged_bushing("flanged_bushing"), x=0, y=0, z=0.6, rx=0, ry=0, rz=0),
    )


def flanged_bushing(name, bore_d=7.5, shaft_d=8.5, flange_d=13.5, flange_h=0.4, shaft_h=0.8):
    flange = s3d.at(s3d.extrude("flange", s3d.circle(flange_d), flange_h, both=True), z=-0.4)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_h, both=True), z=0.2)
    body = s3d.join(flange, shaft)
    s3d.hole(body, bore_d)
    return body
