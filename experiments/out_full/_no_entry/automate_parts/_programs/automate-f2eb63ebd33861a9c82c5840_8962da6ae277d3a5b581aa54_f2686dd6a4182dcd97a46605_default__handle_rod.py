import math

import sand3d as s3d


def handle_rod_alone():
    b0 = handle_rod_body()
    return s3d.assembly("handle_rod_alone", b0)


def handle_rod_body():
    return s3d.group(
        "handle_rod_body",
        s3d.transform(handle_rod("handle_rod"), x=0, y=0, z=7.94, rx=0, ry=0, rz=0),
    )


def handle_rod(name):
    rod = s3d.extrude(name, s3d.circle(15.88), 200.03, both=True)
    rod = s3d.transform(rod, rx=90)
    rod = s3d.chamfer(rod, 1.59, edges="top bottom", angle=45)
    return rod
