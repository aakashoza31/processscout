import math

import sand3d as s3d


def link_bar_alone():
    b0 = link_bar_body()
    return s3d.assembly("link_bar_alone", b0)


def link_bar_body():
    return s3d.group(
        "link_bar_body",
        s3d.transform(link_bar("link_bar"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def link_bar(name, length=120, width=30, thickness=10, bore_d=10, spacing=30):
    bar = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(bar, bore_d, on=s3d.grid(2, 1, spacing).move(x=30))
    s3d.hole(bar, bore_d, on=s3d.grid(2, 1, spacing).move(x=-30))
    return bar
