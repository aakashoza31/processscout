import math

import sand3d as s3d


def enclosure_lid_alone():
    b0 = enclosure_lid_body()
    return s3d.assembly("enclosure_lid_alone", b0)


def enclosure_lid_body():
    return s3d.group(
        "enclosure_lid_body",
        s3d.transform(enclosure_lid("enclosure_lid"), x=0, y=0, z=1, rx=0, ry=0, rz=0),
    )


def enclosure_lid(name, w=50, d=40, t=2, hole_d=3, inset_x=3.5, inset_y=3.5):
    plate = s3d.extrude(name, s3d.rect(w, d, r=2), t, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 2, w - 2 * inset_x, d - 2 * inset_y))
    return plate
