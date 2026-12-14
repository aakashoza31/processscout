import math

import sand3d as s3d


def bobbin_half_alone():
    b0 = bobbin_half_body()
    return s3d.assembly("bobbin_half_alone", b0)


def bobbin_half_body():
    return s3d.group(
        "bobbin_half_body",
        s3d.transform(bobbin_half("bobbin_half"), x=0, y=0, z=2.25, rx=0, ry=0, rz=0),
    )


def bobbin_half(name, diameter=50, thickness=4.5):
    flange = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness / 3), z=-thickness / 2)
    hub = s3d.at(s3d.cylinder("hub", 25, thickness * 4 / 9), z=-0.75)
    s3d.join(flange, hub)
    s3d.hole(flange, 15, depth=3.5, on=s3d.Frame((0, 0, 1.25)))
    s3d.hole(flange, 3.5, depth=1.1, on=[s3d.Frame((0, -10, 1.8)), s3d.Frame((0, 10, 1.8))])
    s3d.hole(flange, 3, depth=1, on=[s3d.Frame((-10, 0, 1.25)), s3d.Frame((10, 0, 1.25))])
    return flange
