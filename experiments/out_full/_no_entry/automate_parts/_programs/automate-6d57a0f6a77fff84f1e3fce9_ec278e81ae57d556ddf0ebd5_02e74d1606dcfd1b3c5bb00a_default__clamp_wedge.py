import math

import sand3d as s3d


def clamp_wedge_alone():
    b0 = clamp_wedge_body()
    return s3d.assembly("clamp_wedge_alone", b0)


def clamp_wedge_body():
    return s3d.group(
        "clamp_wedge_body",
        s3d.transform(clamp_wedge("clamp_wedge"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def clamp_wedge(name, w=120.7, d=84.56, t=25.4, bore=12.7):
    half = w / 2
    base_y = -39.69
    apex_y = 44.87
    profile = s3d.poly([(-half, base_y), (half, base_y), (0, apex_y)])
    body = s3d.extrude(name, profile, t, both=True)
    s3d.hole(body, bore, on=[(-60.06, base_y), (60.06, base_y), (0, apex_y)])
    return body
