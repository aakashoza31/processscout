import math

import sand3d as s3d


def indexing_plate_alone():
    b0 = indexing_plate_body()
    return s3d.assembly("indexing_plate_alone", b0)


def indexing_plate_body():
    return s3d.group(
        "indexing_plate_body",
        s3d.transform(indexing_plate("indexing_plate"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def indexing_plate(name, width=250, depth=250, thickness=15, bore_d=10, pitch=80):
    plate = s3d.extrude(name, s3d.rect(width, depth, r=6), thickness, both=True)
    recess_d = pitch * 0.52
    recess_depth = thickness / 5
    frames = s3d.grid(3, 3, pitch, pitch)
    plate = s3d.pocket(
        plate, s3d.rect(recess_d, recess_d), depth=recess_depth, on=frames.move(z=thickness / 2)
    )
    s3d.hole(plate, bore_d, depth=thickness * 0.8, on=frames.move(z=thickness / 2))
    return plate
