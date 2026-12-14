import math

import sand3d as s3d


def rod_bearing_alone():
    b0 = rod_bearing_body()
    return s3d.assembly("rod_bearing_alone", b0)


def rod_bearing_body():
    return s3d.group(
        "rod_bearing_body",
        s3d.transform(rod_bearing("rod_bearing"), x=0, y=0, z=65, rx=0, ry=0, rz=0),
    )


def rod_bearing(name, w=69, d=42.11, h=130, bore_d=8, bore_z=24):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(block, bore_d, on=s3d.Frame(origin=(-w / 2, 0, bore_z), normal=(1, 0, 0)))
    return block
