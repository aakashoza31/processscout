import math

import sand3d as s3d


def mounting_rail_alone():
    b0 = mounting_rail_body()
    return s3d.assembly("mounting_rail_alone", b0)


def mounting_rail_body():
    return s3d.group(
        "mounting_rail_body",
        s3d.transform(mounting_rail("mounting_rail"), x=0, y=0, z=103.2, rx=0, ry=0, rz=0),
    )


def mounting_rail(name, thickness=2.5, width=45, length=206.41, hole_d=5):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 2, length - 32, width - 16))
    return s3d.at(plate, ry=90)
