import math

import sand3d as s3d


def shaft_end_cap_alone():
    b0 = shaft_end_cap_body()
    return s3d.assembly("shaft_end_cap_alone", b0)


def shaft_end_cap_body():
    return s3d.group(
        "shaft_end_cap_body",
        s3d.transform(shaft_end_cap("shaft_end_cap"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def shaft_end_cap(name, diameter=70, thickness=20, bore_d=6, bore_length=17, sink_d=12):
    cap = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(cap, bore_d, depth=bore_length, csk=(sink_d, 90), on=cap.face("top"))
    return cap
