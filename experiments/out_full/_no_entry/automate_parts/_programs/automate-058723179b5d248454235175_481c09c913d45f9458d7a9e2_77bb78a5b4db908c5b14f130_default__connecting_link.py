import math

import sand3d as s3d


def connecting_link_alone():
    b0 = connecting_link_body()
    return s3d.assembly("connecting_link_alone", b0)


def connecting_link_body():
    return s3d.group(
        "connecting_link_body",
        s3d.transform(connecting_link("connecting_link"), x=0, y=0, z=145, rx=0, ry=0, rz=0),
    )


def connecting_link(name, w=70, t=8, length=290, large_hole=20, small_hole=16, middle_offset=10):
    end_offset = (length - w) / 2
    plate = s3d.extrude(name, s3d.slot(length, w), t, both=True)
    plate = link_bores(plate, end_offset, middle_offset, large_hole, small_hole)
    plate = s3d.transform(plate, rz=90)
    return s3d.transform(plate, rx=90)


def link_bores(plate, end_offset, middle_offset, large_hole, small_hole):
    plate = s3d.hole(plate, large_hole, on=(end_offset, 0))
    plate = s3d.hole(plate, small_hole, on=(-end_offset, 0))
    return s3d.hole(plate, small_hole, on=(middle_offset, 0))
