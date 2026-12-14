import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=4.76, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, w=482.6, d=330.2, t=9.53):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    drill_mounts(plate, w, d)
    return plate


def drill_mounts(plate, w, d):
    # Five small holes lie in a compact pattern slightly to the right of centre.
    frames = s3d.grid(2, 2, 58.4, 53.8).move(x=69.8, y=0)
    s3d.hole(plate, 6.5, on=frames)
    s3d.hole(plate, 7.5, on=s3d.local(plate, x=-49.5, y=0))
