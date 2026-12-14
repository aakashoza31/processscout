import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=7, rx=0, ry=0, rz=0),
    )


def mounting_plate(
    name, width=100, depth=100, thickness=14, bore_d=43, counterbore_d=50.1, counterbore_depth=2.05
):
    plate = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    s3d.hole(plate, bore_d, on=plate.face("top"))
    s3d.hole(plate, counterbore_d, depth=counterbore_depth, on=plate.face("bottom"))
    return plate
