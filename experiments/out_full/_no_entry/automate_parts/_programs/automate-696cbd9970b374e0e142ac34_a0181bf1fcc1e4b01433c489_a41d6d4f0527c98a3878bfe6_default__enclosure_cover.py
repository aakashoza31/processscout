import math

import sand3d as s3d


def enclosure_cover_alone():
    b0 = enclosure_cover_body()
    return s3d.assembly("enclosure_cover_alone", b0)


def enclosure_cover_body():
    return s3d.group(
        "enclosure_cover_body",
        s3d.transform(enclosure_cover("enclosure_cover"), x=0, y=0, z=1, rx=0, ry=0, rz=0),
    )


def enclosure_cover(name, w=50, d=40, t=2, hole_d=3):
    plate = s3d.extrude(name, s3d.rect(w, d, r=1.5), t, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 2, w - 7, d - 7), csk=(5, 90))
    return plate
