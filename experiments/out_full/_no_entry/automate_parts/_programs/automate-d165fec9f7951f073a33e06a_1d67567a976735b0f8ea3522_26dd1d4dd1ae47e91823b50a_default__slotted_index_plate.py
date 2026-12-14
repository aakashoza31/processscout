import math

import sand3d as s3d


def slotted_index_plate_alone():
    b0 = slotted_index_plate_body()
    return s3d.assembly("slotted_index_plate_alone", b0)


def slotted_index_plate_body():
    return s3d.group(
        "slotted_index_plate_body",
        s3d.transform(
            slotted_index_plate("slotted_index_plate"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0
        ),
    )


def slotted_index_plate(name, d=228.52, t=12.7, hole_d=12.7, bore_d=76.2, cluster_r=28.575):
    r = d / 2
    inner = bore_d / 2
    pitch = bore_d
    outline = s3d.poly(
        [
            (0, -r),
            s3d.arc(center=(0, 0), r=r, start=270, end=540),
            s3d.arc(center=(-pitch, 0), r=inner, start=180, end=360),
            s3d.arc(center=(0, 0), r=inner, start=180, end=-90),
            s3d.arc(center=(0, -pitch), r=inner, start=90, end=270),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    cluster_holes(plate, hole_d, pitch, cluster_r)
    return plate


def cluster_holes(plate, diameter, pitch, radius):
    for frame in s3d.ring(5, pitch, start=-90, angle=270):
        s3d.hole(plate, diameter, on=s3d.ring(10, radius, on=frame))
        s3d.hole(plate, diameter, on=s3d.ring(4, diameter, on=frame))
    s3d.hole(plate, diameter, on=s3d.ring(4, pitch + diameter, start=-67.5, angle=202.5))
