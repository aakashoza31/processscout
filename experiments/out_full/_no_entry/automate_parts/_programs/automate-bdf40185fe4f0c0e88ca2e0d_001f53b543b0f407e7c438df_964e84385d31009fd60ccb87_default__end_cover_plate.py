import math

import sand3d as s3d


def end_cover_plate_alone():
    b0 = end_cover_plate_body()
    return s3d.assembly("end_cover_plate_alone", b0)


def end_cover_plate_body():
    return s3d.group(
        "end_cover_plate_body",
        s3d.transform(end_cover_plate("end_cover_plate"), x=0, y=0, z=22.23, rx=0, ry=0, rz=0),
    )


def end_cover_plate(name, width=44.45, thickness=3.18, hole_d=14.29, bore_offset=3.18):
    plate = s3d.extrude(name, s3d.rect(width, width), thickness, both=True)
    s3d.hole(plate, hole_d, on=(0, -bore_offset))
    return s3d.at(plate, rx=90)
