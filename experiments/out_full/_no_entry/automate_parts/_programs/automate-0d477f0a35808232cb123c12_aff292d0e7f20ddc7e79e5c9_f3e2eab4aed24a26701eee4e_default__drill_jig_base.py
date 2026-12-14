import math

import sand3d as s3d


def drill_jig_base_alone():
    b0 = drill_jig_base_body()
    return s3d.assembly("drill_jig_base_alone", b0)


def drill_jig_base_body():
    return s3d.group(
        "drill_jig_base_body",
        s3d.transform(drill_jig_base("drill_jig_base"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def drill_jig_base(name, w=76.2, d=76.2, h=38.1):
    part = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(part, 38.35, depth=6.35, on=s3d.Frame((0, 0, h / 2)))
    s3d.hole(part, 30.48, depth=12.7, on=s3d.Frame((0, 0, 12.7)))
    s3d.hole(part, 12.7, depth=19.05, on=s3d.Frame((0, 0, -h / 2), normal=(0, 0, -1)))
    s3d.hole(part, 5.11, depth=19.05, on=s3d.Frame((20.21, 20.21, h / 2)))
    s3d.hole(part, 5.11, depth=19.05, on=s3d.Frame((-20.21, -20.21, h / 2)))
    s3d.hole(part, 5.08, depth=19.05, on=s3d.Frame((-28.57, 28.57, h / 2)))
    return part
