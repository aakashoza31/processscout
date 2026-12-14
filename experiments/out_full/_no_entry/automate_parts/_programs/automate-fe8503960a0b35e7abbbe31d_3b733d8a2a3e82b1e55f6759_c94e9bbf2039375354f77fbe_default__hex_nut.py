import math

import sand3d as s3d


def hex_nut_alone():
    b0 = hex_nut_body()
    return s3d.assembly("hex_nut_alone", b0)


def hex_nut_body():
    return s3d.group(
        "hex_nut_body",
        s3d.transform(hex_nut("hex_nut"), x=0, y=0, z=12, rx=0, ry=0, rz=0),
    )


def hex_nut(name, length=9, width=24, height=24, flat_width=13.2, bore_d=16):
    body = hexagonal_blank(name, length, width, height, flat_width)
    return bore(body, bore_d)


def hexagonal_blank(name, length, width, height, flat_width):
    outline = s3d.poly(
        [
            (width / 2, 0),
            (flat_width / 2, height / 2),
            (-flat_width / 2, height / 2),
            (-width / 2, 0),
            (-flat_width / 2, -height / 2),
            (flat_width / 2, -height / 2),
        ]
    )
    return s3d.extrude(name, outline, length, both=True, on=s3d.Frame(normal=(1, 0, 0)))


def bore(body, diameter):
    return s3d.hole(body, diameter, on=body.face("+X"))
