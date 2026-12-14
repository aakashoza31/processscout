import math

import sand3d as s3d


def long_pivot_link_alone():
    b0 = long_pivot_link_body()
    return s3d.assembly("long_pivot_link_alone", b0)


def long_pivot_link_body():
    return s3d.group(
        "long_pivot_link_body",
        s3d.transform(long_pivot_link("long_pivot_link"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def long_pivot_link(
    name, length=609.6, width=38.1, thickness=19.05, end_x=285.52, bore_d=19.05, shaft_d=38.55
):
    link = s3d.extrude(name, s3d.slot(length, width), thickness, both=True)
    s3d.hole(link, bore_d, on=[(-282.57, 0), (0, 0)])
    return link
