import math

import sand3d as s3d


def blind_vane_alone():
    b0 = blind_vane_body()
    return s3d.assembly("blind_vane_alone", b0)


def blind_vane_body():
    return s3d.group(
        "blind_vane_body",
        s3d.transform(blind_vane("blind_vane"), x=0, y=0, z=570, rx=0, ry=0, rz=0),
    )


def blind_vane(name, w=88.9, d=38.1, length=1140, bore_d=10):
    r = 50
    profile = s3d.poly(
        [
            (-w / 2, -d / 2),
            (w / 2, -d / 2),
            s3d.arc(center=(-4.11, -30.95), r=r, start=14, end=90),
            (-w / 2, d / 2),
        ]
    )
    vane = s3d.extrude(name, profile, length, both=True)
    s3d.hole(vane, bore_d, on=s3d.local(vane, -16.95, 0, length / 2 - 512.38, rx=90), depth=d)
    return vane
