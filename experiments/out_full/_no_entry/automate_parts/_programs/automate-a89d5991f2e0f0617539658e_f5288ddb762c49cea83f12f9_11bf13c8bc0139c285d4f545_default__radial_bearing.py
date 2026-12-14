import math

import sand3d as s3d


def radial_bearing_alone():
    b0 = radial_bearing_body()
    return s3d.assembly("radial_bearing_alone", b0)


def radial_bearing_body():
    return s3d.group(
        "radial_bearing_body",
        s3d.transform(radial_bearing("radial_bearing"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def radial_bearing(name, shaft_d=24, bore_d=10, thickness=4, fillet_r=1):
    body = s3d.extrude(name, s3d.circle(shaft_d), thickness, both=True)
    s3d.hole(body, bore_d)
    s3d.fillet(body, fillet_r, edges=[f"{name}.top", f"{name}.bottom"])
    return body
