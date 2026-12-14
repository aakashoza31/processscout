import math

import sand3d as s3d


def flanged_bushing_alone():
    b0 = flanged_bushing_body()
    return s3d.assembly("flanged_bushing_alone", b0)


def flanged_bushing_body():
    return s3d.group(
        "flanged_bushing_body",
        s3d.transform(flanged_bushing("flanged_bushing"), x=0, y=0, z=22.5, rx=0, ry=0, rz=0),
    )


def flanged_bushing(name, flange_d=20, flange_h=5, stem_d=15, stem_l=40, bore_d=11):
    flange = s3d.at(s3d.extrude("flange", s3d.circle(flange_d), flange_h, both=True), z=20)
    stem = s3d.at(s3d.extrude("stem", s3d.circle(stem_d), stem_l, both=True), z=-2.5)
    body = s3d.join(flange, stem)
    s3d.hole(body, bore_d)
    return body
