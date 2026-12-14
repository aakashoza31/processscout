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


def link_bar(name, length=100, width=10, height=10, feature_d=5, feature_length=5, offset=40):
    half = height / 2
    bar = s3d.extrude(name, s3d.rect(length, width), half, both=False)
    s3d.hole(bar, feature_d, on=s3d.local(bar, x=offset, z=half))
    shaft = s3d.at(s3d.cylinder("shaft", feature_d, feature_length), x=-offset, z=-feature_length)
    s3d.join(bar, shaft)
    return bar
