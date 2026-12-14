import math

import sand3d as s3d


def guide_plate_alone():
    b0 = guide_plate_body()
    return s3d.assembly("guide_plate_alone", b0)


def guide_plate_body():
    return s3d.group(
        "guide_plate_body",
        s3d.transform(guide_plate("guide_plate"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def guide_plate(
    name, w=150, d=100, t=20, bore_d=4.2, center_d=20, hole_r=70.75, shaft_d=10, shaft_r=83.22
):
    plate = s3d.extrude(name, s3d.rect(w, d, r=5), t, both=True)
    s3d.hole(plate, bore_d, depth=t, on=s3d.ring(4, hole_r, start=45, angle=170))
    s3d.hole(plate, shaft_d, depth=t, on=s3d.ring(4, shaft_r, start=45, angle=100))
    s3d.hole(plate, center_d, depth=16)
    s3d.chamfer(plate, 2, edges="top")
    return plate
