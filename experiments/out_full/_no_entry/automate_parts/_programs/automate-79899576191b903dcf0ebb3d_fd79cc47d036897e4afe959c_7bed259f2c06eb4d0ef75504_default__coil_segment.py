import math

import sand3d as s3d


def coil_segment_alone():
    b0 = coil_segment_body()
    return s3d.assembly("coil_segment_alone", b0)


def coil_segment_body():
    return s3d.group(
        "coil_segment_body",
        s3d.transform(coil_segment("coil_segment"), x=0, y=0, z=48.64, rx=0, ry=0, rz=0),
    )


def coil_segment(name, width=49.98, depth=37.97, height=97.28):
    tube_d = depth / 2
    radius = (height - tube_d) / 2
    path = s3d.arc(center=(0, 0), r=radius, start=90, end=270)
    rod = s3d.sweep(name, s3d.circle(tube_d), path)
    return s3d.at(rod, rx=90, rz=180, x=-width / 2)
