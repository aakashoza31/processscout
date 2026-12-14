import math

import sand3d as s3d


def turntable_alone():
    b0 = turntable_body()
    return s3d.assembly("turntable_alone", b0)


def turntable_body():
    return s3d.group(
        "turntable_body",
        s3d.transform(turntable("turntable"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def turntable(name, diameter=152.4, thickness=50.8):
    base = s3d.at(s3d.cylinder("base", diameter, thickness / 2), z=-thickness / 2)
    hub = s3d.at(s3d.cone("hub", diameter / 3, thickness / 2, d2=0), z=0)
    return s3d.join(base, hub)
