import math

import sand3d as s3d


def keyed_shaft_alone():
    b0 = keyed_shaft_body()
    return s3d.assembly("keyed_shaft_alone", b0)


def keyed_shaft_body():
    return s3d.group(
        "keyed_shaft_body",
        s3d.transform(keyed_shaft("keyed_shaft"), x=0, y=0, z=18.75, rx=0, ry=0, rz=0),
    )


def keyed_shaft(name, shaft_d=14, length=37.5, bore_d=4.5, key_w=5, key_depth=3, key_length=20.5):
    shaft = s3d.extrude(name, s3d.circle(shaft_d), length, both=True)
    shaft = s3d.at(shaft, y=-1)
    s3d.hole(shaft, bore_d, on=(0, -1))
    key = s3d.extrude("key", s3d.rect(key_w, key_depth), key_length)
    key = s3d.at(key, y=6.5, z=-4.25)
    s3d.join(shaft, key)
    return shaft
