import math

import sand3d as s3d


def stepped_bushing_alone():
    b0 = stepped_bushing_body()
    return s3d.assembly("stepped_bushing_alone", b0)


def stepped_bushing_body():
    return s3d.group(
        "stepped_bushing_body",
        s3d.transform(stepped_bushing("stepped_bushing"), x=0, y=0, z=31.75, rx=0, ry=0, rz=0),
    )


def stepped_bushing(
    name, length=76.2, bore_d=44.96, body_d=52.78, flange_d=63.5, flange_length=22.22
):
    body_length = length - flange_length
    body_center = -length / 2 + body_length / 2
    flange_center = length / 2 - flange_length / 2
    body = s3d.extrude("body", s3d.circle(body_d), body_length, both=True)
    body = s3d.at(body, rx=90, y=body_center)
    flange = s3d.extrude("flange", s3d.circle(flange_d), flange_length, both=True)
    flange = s3d.at(flange, rx=90, y=flange_center)
    part = s3d.join(body, flange)
    bore = s3d.extrude("bore", s3d.circle(bore_d), length, both=True)
    bore = s3d.at(bore, rx=90)
    return s3d.cut(part, bore)
