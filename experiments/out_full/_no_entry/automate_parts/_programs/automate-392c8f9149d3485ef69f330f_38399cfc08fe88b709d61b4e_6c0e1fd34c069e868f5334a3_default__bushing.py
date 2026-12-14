import math

import sand3d as s3d


def bushing_alone():
    b0 = bushing_body()
    return s3d.assembly("bushing_alone", b0)


def bushing_body():
    return s3d.group(
        "bushing_body",
        s3d.transform(bushing("bushing"), x=0, y=0, z=90, rx=0, ry=0, rz=0),
    )


def bushing(name, length=150, outer_d=180, bore_d=100):
    profile = [
        (bore_d / 2, -length / 2),
        (outer_d / 2, -length / 2),
        (outer_d / 2, length / 2),
        (bore_d / 2, length / 2),
    ]
    body = s3d.revolve(name, profile, angle=270)
    return s3d.at(body, ry=-90)
