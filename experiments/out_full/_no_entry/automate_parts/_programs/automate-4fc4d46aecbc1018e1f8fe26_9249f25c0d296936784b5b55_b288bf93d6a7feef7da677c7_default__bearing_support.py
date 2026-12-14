import math

import sand3d as s3d


def bearing_support_alone():
    b0 = bearing_support_body()
    return s3d.assembly("bearing_support_alone", b0)


def bearing_support_body():
    return s3d.group(
        "bearing_support_body",
        s3d.transform(bearing_support("bearing_support"), x=0, y=0, z=100, rx=0, ry=0, rz=0),
    )


def bearing_support(name, width=30, depth=50, height=200):
    head_height = height / 4
    web_width = width / 3
    web_height = height - head_height
    head = s3d.at(
        s3d.extrude("head", s3d.rect(width, depth), head_height, both=True),
        z=height / 2 - head_height / 2,
    )
    web = s3d.at(
        s3d.extrude("web", s3d.rect(web_width, depth), web_height, both=True),
        x=-width / 2 + web_width / 2,
        z=-height / 2 + web_height / 2,
    )
    support = s3d.join(head, web)
    s3d.hole(support, 25, on=s3d.Frame((0, 0, height * 0.375), normal=(1, 0, 0)))
    return support
