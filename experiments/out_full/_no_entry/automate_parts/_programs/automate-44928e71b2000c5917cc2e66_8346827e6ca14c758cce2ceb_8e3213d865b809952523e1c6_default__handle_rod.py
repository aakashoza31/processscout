import math

import sand3d as s3d


def handle_rod_alone():
    b0 = handle_rod_body()
    return s3d.assembly("handle_rod_alone", b0)


def handle_rod_body():
    return s3d.group(
        "handle_rod_body",
        s3d.transform(handle_rod("handle_rod"), x=0, y=0, z=60, rx=0, ry=0, rz=0),
    )


def handle_rod(name, d=6, length=120):
    rod = s3d.extrude(name, s3d.circle(d), length, both=True)
    return rod
