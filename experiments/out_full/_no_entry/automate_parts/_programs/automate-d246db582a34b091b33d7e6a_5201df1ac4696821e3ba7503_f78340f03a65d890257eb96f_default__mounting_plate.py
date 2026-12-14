import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, w=298, d=235, t=8, bore_d=30, mount_d=10, corner_d=10):
    plate = s3d.extrude(name, s3d.rect(w, d, r=10), t, both=True)
    s3d.hole(plate, bore_d)
    s3d.hole(plate, mount_d, on=s3d.grid(2, 1, 130, 0))
    corners = s3d.grid(2, 2, w - 20, d - 20)
    s3d.hole(plate, corner_d, on=corners, cbore=(14, 1.5))
    return plate
