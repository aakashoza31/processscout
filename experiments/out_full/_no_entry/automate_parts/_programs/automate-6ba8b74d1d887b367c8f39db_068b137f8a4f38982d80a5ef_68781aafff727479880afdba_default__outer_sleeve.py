import math

import sand3d as s3d


def outer_sleeve_alone():
    b0 = outer_sleeve_body()
    return s3d.assembly("outer_sleeve_alone", b0)


def outer_sleeve_body():
    return s3d.group(
        "outer_sleeve_body",
        s3d.transform(outer_sleeve("outer_sleeve"), x=0, y=0, z=63.5, rx=0, ry=0, rz=0),
    )


def outer_sleeve(name, size=127, opening=76.2):
    body = s3d.extrude(name, s3d.rect(size, size), size, both=True)
    bore = s3d.extrude("square_bore", s3d.rect(opening, opening), size, both=True)
    s3d.cut(body, bore)
    return body
