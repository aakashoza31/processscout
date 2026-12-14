import math

import sand3d as s3d


def end_knob_alone():
    b0 = end_knob_body()
    return s3d.assembly("end_knob_alone", b0)


def end_knob_body():
    return s3d.group(
        "end_knob_body",
        s3d.transform(end_knob("end_knob"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def end_knob(name, d=25.4, length=12.7, bore_d=6.6, bore_depth=6.98):
    body = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(body, bore_d, depth=bore_depth, on=s3d.local(body, 0, 0, -length / 2))
    return s3d.at(body, rx=90)
