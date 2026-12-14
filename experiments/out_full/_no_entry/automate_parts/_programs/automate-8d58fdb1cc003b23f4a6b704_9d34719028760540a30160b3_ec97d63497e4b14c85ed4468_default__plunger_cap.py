import math

import sand3d as s3d


def plunger_cap_alone():
    b0 = plunger_cap_body()
    return s3d.assembly("plunger_cap_alone", b0)


def plunger_cap_body():
    return s3d.group(
        "plunger_cap_body",
        s3d.transform(plunger_cap("plunger_cap"), x=0, y=0, z=4.25, rx=0, ry=0, rz=0),
    )


def plunger_cap(name, diameter=32.5, height=8.5, bore_diameter=30, bore_depth=7.5):
    cap = s3d.extrude(name, s3d.circle(diameter), height, both=True)
    s3d.hole(cap, bore_diameter, depth=bore_depth, on=s3d.local(cap, z=-height / 2, rx=180))
    return cap
