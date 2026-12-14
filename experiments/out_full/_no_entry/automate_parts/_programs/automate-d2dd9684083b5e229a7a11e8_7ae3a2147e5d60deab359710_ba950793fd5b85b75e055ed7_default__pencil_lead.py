import math

import sand3d as s3d


def pencil_lead_alone():
    b0 = pencil_lead_body()
    return s3d.assembly("pencil_lead_alone", b0)


def pencil_lead_body():
    return s3d.group(
        "pencil_lead_body",
        s3d.transform(pencil_lead("pencil_lead"), x=0, y=0, z=55.23, rx=0, ry=0, rz=0),
    )


def pencil_lead(
    name,
    shaft_d=5,
    shaft_l=90.5,
    shoulder_d=4,
    shoulder_l=4,
    neck_d=3.5,
    neck_l=6.25,
    tip_d=2.86,
    tip_l=5.5,
    point_h=3.46,
):
    body = s3d.at(s3d.cylinder("main_shaft", shaft_d, shaft_l), z=-9.48 - shaft_l / 2)
    shoulder = s3d.at(s3d.cylinder("shoulder", shoulder_d, shoulder_l), z=37.77 - shoulder_l / 2)
    neck = s3d.at(s3d.cylinder("neck", neck_d, neck_l), z=43.15 - neck_l / 2)
    tipbase = s3d.at(s3d.cylinder("tipbase", tip_d, tip_l), z=49.02 - tip_l / 2)
    tip = s3d.at(s3d.cone("tip", tip_d, point_h, d2=0.06), z=51.77)
    s3d.join(body, shoulder, neck, tipbase, tip)
    return body
