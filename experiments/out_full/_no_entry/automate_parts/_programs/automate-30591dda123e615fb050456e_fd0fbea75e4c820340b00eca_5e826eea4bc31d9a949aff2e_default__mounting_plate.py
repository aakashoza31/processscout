import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=90, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, w=160, t=8, h=180):
    plate = s3d.extrude(name, s3d.rect(w, h, chamfer=10), t, both=True)
    s3d.hole(plate, 8.5, depth=t, on=s3d.ring(4, 72.95, start=0, angle=320).move(y=-7.5))
    s3d.hole(plate, 8.5, depth=t, on=[(12, 20), (12, 64.5)])
    s3d.hole(plate, 10, depth=t, on=[(-18.25, -72), (18.25, -72)])
    return s3d.at(plate, rx=90)
