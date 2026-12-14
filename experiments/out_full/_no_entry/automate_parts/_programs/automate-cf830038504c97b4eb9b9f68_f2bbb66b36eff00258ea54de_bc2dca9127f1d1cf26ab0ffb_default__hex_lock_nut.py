import math

import sand3d as s3d


def hex_lock_nut_alone():
    b0 = hex_lock_nut_body()
    return s3d.assembly("hex_lock_nut_alone", b0)


def hex_lock_nut_body():
    return s3d.group(
        "hex_lock_nut_body",
        s3d.transform(hex_lock_nut("hex_lock_nut"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def hex_lock_nut(name, across_flats=23.68, height=20, bore_d=20, rim_r=1, angle=39.12):
    body = s3d.extrude(
        name, s3d.polygon(6, across_flats / math.cos(math.radians(30))), height, both=True
    )
    body = round_rims(body, rim_r)
    body = s3d.at(body, rz=angle)
    return bore(body, bore_d)


def round_rims(body, radius):
    body = s3d.fillet(body, radius, edges="top")
    return s3d.fillet(body, radius, edges="bottom")


def bore(body, diameter):
    return s3d.hole(body, diameter)
