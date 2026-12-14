import math

import sand3d as s3d


def cylinder_alone():
    b0 = cylinder_body()
    return s3d.assembly("cylinder_alone", b0)


def cylinder_body():
    return s3d.group(
        "cylinder_body",
        s3d.transform(cylinder("cylinder"), x=0, y=0, z=127, rx=0, ry=0, rz=0),
    )


def cylinder(name, d=54.47, bore_d=27.18, length=254, bore_length=177.8):
    body = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(body, bore_d, depth=bore_length, on=s3d.local(body, z=length / 2))
    return body
