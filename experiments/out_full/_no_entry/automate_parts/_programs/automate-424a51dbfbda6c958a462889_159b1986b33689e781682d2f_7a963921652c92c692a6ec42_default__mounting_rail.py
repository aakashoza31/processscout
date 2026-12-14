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


def mounting_rail(
    name, thickness=2.5, width=45, length=206.41, hole_d=4.5, hole_x=30, hole_z=140, row_offset=-17
):
    plate = s3d.extrude(name, s3d.rect(thickness, width), length, both=True)
    frames = s3d.grid(2, 2, hole_z, hole_x).turn(ry=90).move(z=row_offset)
    s3d.hole(plate, hole_d, on=frames)
    return plate
