import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, w=245, d=120, t=25):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, 9, depth=16, on=s3d.grid(4, 1, 41.67).move(y=0))
    s3d.hole(plate, 9, depth=16, on=s3d.grid(4, 1, 41.67).move(y=45))
    s3d.hole(plate, 9, depth=16, on=s3d.grid(4, 1, 41.67).move(y=-45))
    s3d.hole(plate, 5, on=s3d.grid(4, 1, 41.67).move(y=0))
    s3d.hole(plate, 9, on=s3d.grid(2, 1, 211))
    s3d.hole(plate, 6.8, depth=23.75, on=s3d.local(plate, -83.5, -48.12, 0, rx=90))
    s3d.hole(plate, 6.8, depth=23.75, on=s3d.local(plate, -41.5, -48.12, 0, rx=90))
    s3d.hole(plate, 14.5, depth=9, on=s3d.grid(4, 1, 41.67).move(y=45))
    s3d.hole(plate, 14.5, depth=9, on=s3d.grid(2, 1, 39).move(y=45, z=-8))
    s3d.hole(plate, 14.5, depth=9, on=s3d.grid(1, 1).move(x=-62.5, y=45, z=-8))
    s3d.hole(plate, 14.5, depth=9, on=s3d.grid(1, 1).move(x=62.5, y=45, z=-8))
    return plate
