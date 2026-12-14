import math

import sand3d as s3d


def bushing_alone():
    b0 = bushing_body()
    return s3d.assembly("bushing_alone", b0)


def bushing_body():
    return s3d.group(
        "bushing_body",
        s3d.transform(bushing("bushing"), x=0, y=0, z=52.5, rx=0, ry=0, rz=0),
    )


def bushing(name, height=105, bottom_d=55, top_d=73, bore_bottom=52.86, bore_top=70.4, base=5):
    z0 = -height / 2
    z1 = height / 2
    profile = [
        (0, z0),
        (bottom_d / 2, z0),
        (top_d / 2, z1),
        (bore_top / 2, z1),
        (bore_bottom / 2, z0 + base),
        (0, z0 + base),
    ]
    return s3d.revolve(name, profile)
