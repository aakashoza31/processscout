import math

import sand3d as s3d


def mounting_flange_alone():
    b0 = mounting_flange_body()
    return s3d.assembly("mounting_flange_alone", b0)


def mounting_flange_body():
    return s3d.group(
        "mounting_flange_body",
        s3d.transform(mounting_flange("mounting_flange"), x=0, y=0, z=136, rx=0, ry=0, rz=0),
    )


def mounting_flange(
    name,
    diameter=272,
    thickness=10,
    bore=244,
    hole_d=5.5,
    hole_spacing=111.72,
    hole_z=-64.5,
    countersink=11.2,
):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(plate, bore, depth=thickness)
    lower = s3d.grid(2, 1, hole_spacing * 2).move(y=hole_z)
    s3d.hole(plate, hole_d, depth=7.15, on=lower, csk=(countersink, 90))
    upper = s3d.local(plate, 0, 129, 0)
    s3d.hole(plate, hole_d, depth=7.15, on=s3d.ring(1, 0, on=upper), csk=(countersink, 90))
    return s3d.at(plate, rx=90)
