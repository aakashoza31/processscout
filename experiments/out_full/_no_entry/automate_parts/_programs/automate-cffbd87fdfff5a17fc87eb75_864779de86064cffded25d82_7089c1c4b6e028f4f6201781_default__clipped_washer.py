import math

import sand3d as s3d


def clipped_washer_alone():
    b0 = clipped_washer_body()
    return s3d.assembly("clipped_washer_alone", b0)


def clipped_washer_body():
    return s3d.group(
        "clipped_washer_body",
        s3d.transform(clipped_washer("clipped_washer"), x=0, y=0, z=1.59, rx=0, ry=0, rz=0),
    )


def clipped_washer(name, width=31.75, diameter=44.45, thickness=3.175, bore_d=17.46):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    clip = s3d.extrude("clip", s3d.rect(width, diameter), thickness + 2, both=True)
    s3d.intersect(plate, clip)
    s3d.hole(plate, bore_d)
    return plate
