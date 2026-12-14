import math

import sand3d as s3d


def perforated_plate_alone():
    b0 = perforated_plate_body()
    return s3d.assembly("perforated_plate_alone", b0)


def perforated_plate_body():
    return s3d.group(
        "perforated_plate_body",
        s3d.transform(perforated_plate("perforated_plate"), x=0, y=0, z=22.5, rx=0, ry=0, rz=0),
    )


def perforated_plate(name, w=127.76, d=85.6, h=45, bore_d=11.7):
    wall = 4
    top = 5
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    cavity = s3d.at(s3d.extrude("cavity", s3d.rect(w - 2 * wall, d - 2 * wall), h - top), z=-h / 2)
    body = s3d.cut(body, cavity)
    deck = s3d.Frame((0, 0, h / 2))
    s3d.hole(body, bore_d, depth=top, on=s3d.grid(6, 4, 19.5, 19.5, on=deck))
    return body
