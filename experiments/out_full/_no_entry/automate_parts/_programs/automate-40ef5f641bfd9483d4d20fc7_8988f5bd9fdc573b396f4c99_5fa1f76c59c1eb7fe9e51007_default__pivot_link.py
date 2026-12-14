import math

import sand3d as s3d


def pivot_link_alone():
    b0 = pivot_link_body()
    return s3d.assembly("pivot_link_alone", b0)


def pivot_link_body():
    return s3d.group(
        "pivot_link_body",
        s3d.transform(pivot_link("pivot_link"), x=0, y=0, z=11.12, rx=0, ry=0, rz=0),
    )


def pivot_link(name, length=156.55, thickness=4.76, height=22.23):
    half = length / 2
    top = height / 2
    profile = s3d.poly(
        [
            (-half, -top),
            (half, -top),
            (half, -4),
            (half - 5, 0),
            (half - 10, 5),
            (half - 15, top),
            (half - 21, 7),
            (half - 25, 3),
            (44, 3),
            (39, 5),
            (34, 9),
            (29, top),
            (23, 8),
            (18, 3),
            (-43, 3),
            (-49, 6),
            (-53, top),
            (-60, 8),
            (-66, 0),
            (-half, -4),
        ]
    )
    link = s3d.at(s3d.extrude(name, profile, thickness, both=True), rx=90)
    s3d.hole(link, 6.35, on=[s3d.local(link, x=-57.15, z=1.59), s3d.local(link, x=57.15, z=1.59)])
    return link
