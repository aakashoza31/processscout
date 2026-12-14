import math

import sand3d as s3d


def lead_screw_alone():
    b0 = lead_screw_body()
    return s3d.assembly("lead_screw_alone", b0)


def lead_screw_body():
    return s3d.group(
        "lead_screw_body",
        s3d.transform(lead_screw("lead_screw"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def lead_screw(
    name, length=279.4, diameter=25.4, root_d=20.32, pitch=4.19, groove_width=1.27, bore_d=12.7
):
    shaft = s3d.transform(s3d.extrude("shaft", s3d.circle(diameter), length, both=True), ry=90)
    return shaft
