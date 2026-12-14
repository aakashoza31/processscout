import math

import sand3d as s3d


def hex_nut_alone():
    b0 = hex_nut_body()
    return s3d.assembly("hex_nut_alone", b0)


def hex_nut_body():
    return s3d.group(
        "hex_nut_body",
        s3d.transform(hex_nut("hex_nut"), x=0, y=0, z=5.33, rx=0, ry=0, rz=0),
    )


def hex_nut(name, across=32.85, thickness=10.67, bore_d=17.33, rim_d=19.05):
    body = s3d.extrude(name, s3d.polygon(6, across), thickness, both=True)
    body = s3d.at(body, rz=90)
    s3d.hole(body, bore_d)
    return body
