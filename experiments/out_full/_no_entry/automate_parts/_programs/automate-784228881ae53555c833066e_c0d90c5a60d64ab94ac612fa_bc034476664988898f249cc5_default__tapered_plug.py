import math

import sand3d as s3d


def tapered_plug_alone():
    b0 = tapered_plug_body()
    return s3d.assembly("tapered_plug_alone", b0)


def tapered_plug_body():
    return s3d.group(
        "tapered_plug_body",
        s3d.transform(tapered_plug("tapered_plug"), x=0, y=0, z=32.3, rx=0, ry=0, rz=0),
    )


def tapered_plug(name, height=64.6, small_d=52.86, large_d=64.19):
    taper_angle = math.degrees(math.atan((large_d - small_d) / 2 / height))
    plug = s3d.extrude(name, s3d.circle(small_d), height, taper=-taper_angle, both=True)
    return plug
