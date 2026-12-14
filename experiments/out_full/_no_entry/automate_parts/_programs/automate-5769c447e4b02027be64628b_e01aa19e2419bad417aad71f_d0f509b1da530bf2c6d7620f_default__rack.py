import math

import sand3d as s3d


def rack_alone():
    b0 = rack_body()
    return s3d.assembly("rack_alone", b0)


def rack_body():
    return s3d.group(
        "rack_body",
        s3d.transform(rack("rack"), x=0, y=0, z=98.42, rx=0, ry=0, rz=0),
    )


def rack(name, w=25.4, d=19.05, h=196.85):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    teeth = s3d.at(
        s3d.extrude("tooth", s3d.rect(w, 1.0), 1.2, both=True), on=s3d.grid(1, 33, 5.0).turn(rx=90)
    )
    s3d.join(body, teeth)
    return body
